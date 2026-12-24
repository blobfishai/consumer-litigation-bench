"""Provider-neutral function calls over stdlib HTTP. No implicit credential discovery.

Hardened with River Pilot patterns (Apache-2.0):
  - `backoff.rs`: shared cross-worker 429/5xx backoff
  - `dialect.rs` + `responses.rs`: declarative provider dialects, GPT-6.2+ leading
    developer prompt, `prompt_cache_key`, terminal quota/usage refusal fail-fast
  - `messages.rs`: Anthropic 1h prompt-cache breakpoints on last 2 settled user turns
    + whitespace-only text stripping
  - `interactions.rs`: Gemini `skip_thought_signature_validator` fallback + empty text strip
  - `chat.rs`: automatic dropping of server-refused optional parameters
  - `images.rs` + `http_body.rs`: 30,000-patch image fitting + byte-capped HTTP reads
"""
import json
import os
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

from ..backoff import (
    BusyScope,
    GatePaused,
    GateProceed,
    GateWait,
    RecordPaused,
    RecordWait,
    SHARED_BACKOFFS,
    SharedBackoff,
)
from ..dialect import (
    DUMMY_THOUGHT_SIGNATURE,
    Dialect,
    caches_instructions,
    detect_refused_optional_param,
    dialect_for,
    fit_payload_images,
    is_terminal_quota_refusal,
    read_capped_response,
)
from .base import Action, ModelAdapter, OfflineOracleAdapter

TRANSIENT_HTTP_STATUSES = frozenset({429, 502, 503, 504, 529})

ENDPOINTS = {
    "openai": ("OPENAI_API_KEY", "https://api.openai.com/v1/chat/completions"),
    "anthropic": ("ANTHROPIC_API_KEY", "https://api.anthropic.com/v1/messages"),
    "google": ("GEMINI_API_KEY", "https://generativelanguage.googleapis.com/v1beta/models/"),
    "xai": ("XAI_API_KEY", "https://api.x.ai/v1/chat/completions"),
}


def schema(name, description, required="", optional=""):
    props = {key: {"type": "integer" if key in {"offset", "limit"} else "string"}
             for key in (required+" "+optional).split()}
    return dict(name=name, description=description, parameters={
        "type": "object", "properties": props, "required": required.split(),
        "additionalProperties": False})


TOOL_SCHEMAS = [
    schema("glob", "List paths with an optional wildcard pattern.", optional="pattern"),
    schema("read", "Read a page of indexed spans or one exact locator.", "path", "offset limit locator"),
    schema("grep", "Search indexed spans for a literal substring.", "query", "pattern limit offset"),
    schema("query_csv", "Query the selected CSV as data, or join active tables by quoted filename stem.",
           "file sql", "limit"),
    schema("write", "Write an output file. For Word use # headings and pipe-delimited table rows.",
           "path content"),
    schema("edit", "Replace exact text in the specified output.", "path old new"),
    schema("finish", "Submit both files."),
]


def transport(url, headers, payload):
    request = Request(url, data=json.dumps(payload).encode(), headers=headers, method="POST")
    with urlopen(request, timeout=120) as response:
        return json.loads(read_capped_response(response).decode("utf-8"))


def _mark_anthropic_breakpoints(messages):
    """Mark the last two settled user messages with 1h ephemeral prompt-cache breakpoints."""
    marked = 0
    for msg in reversed(messages):
        if marked >= 2:
            break
        if msg.get("role") != "user":
            continue
        content = msg.get("content")
        if isinstance(content, str) and content.strip():
            msg["content"] = [
                {"type": "text", "text": content, "cache_control": {"type": "ephemeral", "ttl": "1h"}}
            ]
            marked += 1
        elif isinstance(content, list) and content:
            last = content[-1]
            if isinstance(last, dict):
                last["cache_control"] = {"type": "ephemeral", "ttl": "1h"}
                marked += 1


class Client:
    def __init__(
        self,
        provider,
        model,
        transport=None,
        *,
        backoff: SharedBackoff | None = None,
        dialect: Dialect | None = None,
        thread_id: str | None = None,
        max_rate_limit_retries: int = 4,
        sleep_fn=None,
    ):
        if provider not in ENDPOINTS or not model:
            raise ValueError("Expected provider/model")
        self.provider, self.model = provider, model
        key, self.url = ENDPOINTS[provider]
        secret = os.getenv(key) or (os.getenv("GOOGLE_API_KEY") if provider == "google" else None)
        if not secret:
            raise RuntimeError(f"{key} is not set for {provider}/{model}")
        self.headers = {"Content-Type": "application/json"}
        if provider == "anthropic":
            self.headers.update({"x-api-key": secret, "anthropic-version": "2023-06-01"})
        elif provider == "google":
            self.url += quote(model, safe="-._") + ":generateContent"
            self.headers["x-goog-api-key"] = secret
        else:
            self.headers["Authorization"] = "Bearer " + secret
        self.send = transport or http_transport
        self.backoff = backoff if backoff is not None else SHARED_BACKOFFS.get(f"{provider}:{model}")
        self.dialect = dialect if dialect is not None else dialect_for(provider)
        self.thread_id = thread_id
        self.max_rate_limit_retries = max(0, int(max_rate_limit_retries))
        self._sleep = sleep_fn
        self._refused_params: set[str] = set()

    def _strip_refused_params(self, payload: dict) -> dict:
        for param in self._refused_params:
            payload.pop(param, None)
        return payload

    def _dispatch(self, payload):
        attempts = 0
        waits = 0
        max_waits = max(8, (self.max_rate_limit_retries + 1) * 4)
        payload = self._strip_refused_params(fit_payload_images(payload))
        while attempts <= self.max_rate_limit_retries:
            gate = self.backoff.before_attempt()
            if isinstance(gate, GatePaused):
                raise RuntimeError(f"Provider paused: {gate.message or self.provider}")
            if isinstance(gate, GateWait):
                waits += 1
                if waits > max_waits:
                    raise RuntimeError(f"Backoff wait limit exceeded for {self.provider}/{self.model}")
                if self._sleep is not None:
                    self._sleep(gate.delay)
                else:
                    self.backoff.sleep_or_paused(gate.delay)
                continue
            assert isinstance(gate, GateProceed)
            try:
                response = self.send(self.url, self.headers, payload)
                self.backoff.record_success(gate.generation)
                return response
            except HTTPError as exc:
                body_text = ""
                try:
                    body_text = read_capped_response(exc, max_bytes=64 * 1024).decode("utf-8", errors="ignore")
                except Exception:
                    body_text = ""
                hdrs = getattr(exc, "headers", None)
                # Chat Completions auto-drop of server-refused optional fields (`chat.rs`).
                if exc.code == 400 and self.provider in ("openai", "xai"):
                    refused = detect_refused_optional_param(body_text)
                    if refused and refused in payload and refused not in self._refused_params:
                        self._refused_params.add(refused)
                        payload.pop(refused, None)
                        continue
                # Terminal quota/usage refusal fails fast without burning retry backoff (`responses.rs`).
                term = is_terminal_quota_refusal(hdrs, body_text, self.dialect)
                if term is not None:
                    self.backoff.record_refusal()
                    raise RuntimeError(f"Terminal quota refusal for {self.provider}/{self.model}: {term}") from exc
                if exc.code not in TRANSIENT_HTTP_STATUSES or attempts >= self.max_rate_limit_retries:
                    raise
                attempts += 1
                retry_after = None
                if hdrs is not None:
                    raw_after = hdrs.get("Retry-After")
                    if raw_after is not None:
                        try:
                            retry_after = float(raw_after)
                        except ValueError:
                            retry_after = None
                scope = BusyScope.ACCOUNT if exc.code == 429 else BusyScope.SERVICE
                rec = self.backoff.record_rate_limit(
                    gate.generation,
                    after=retry_after,
                    base_delay=0.5,
                    scope=scope,
                    reason=f"HTTP {exc.code}",
                )
                if isinstance(rec, RecordPaused):
                    raise RuntimeError(f"Provider paused: {rec.message or self.provider}") from exc
                assert isinstance(rec, RecordWait)
                if self._sleep is not None:
                    self._sleep(rec.delay)
                else:
                    self.backoff.sleep_or_paused(rec.delay)
        raise RuntimeError(f"Rate-limit retries exhausted for {self.provider}/{self.model}")

    def request(self, prompt, history=(), tools=False, *, system_prompt: str | None = None):
        # A malformed reply has no corresponding native tool call or call ID.
        if history and "provider_error" in history[-1]:
            prompt += "\n" + history[-1]["result"]["message"]
        messages = [{"role": "user", "content": prompt}]
        for i, event in enumerate(history):
            if "provider_error" in event or "loop_detected" in event:
                continue
            name = event["tool"]
            call_id = event.get("call_id") or f"call_{i}"
            args = event["arguments"]
            result = json.dumps(event["result"], ensure_ascii=False, default=str)
            if self.provider == "anthropic":
                messages.extend([
                    {"role": "assistant", "content": [{"type": "tool_use", "id": call_id,
                                                       "name": name, "input": args}]},
                    {"role": "user", "content": [{"type": "tool_result", "tool_use_id": call_id,
                                                  "content": result}]}])
            elif self.provider == "google":
                native = event.get("native_part")
                if isinstance(native, dict):
                    part = dict(native)
                else:
                    part = {"functionCall": {"name": name, "args": args}}
                # Gemini 3/4 Interactions/GenerateContent requires thoughtSignature on replayed functionCalls.
                if "thoughtSignature" not in part:
                    part["thoughtSignature"] = DUMMY_THOUGHT_SIGNATURE
                response = {"name": name, "response": {"result": result}}
                if "id" in part.get("functionCall", {}):
                    response["id"] = part["functionCall"]["id"]
                messages.extend([{"role": "model", "parts": [part]},
                                 {"role": "user", "parts": [{"functionResponse": response}]}])
            else:
                messages.extend([
                    {"role": "assistant", "tool_calls": [{"id": call_id, "type": "function",
                     "function": {"name": name, "arguments": json.dumps(args)}}]},
                    {"role": "tool", "tool_call_id": call_id, "content": result}])
        if self.provider == "anthropic":
            if isinstance(messages[0].get("content"), str):
                messages[0]["content"] = [{"type": "text", "text": messages[0]["content"]}]
            if self.dialect.cache_breakpoints:
                _mark_anthropic_breakpoints(messages)
            payload = dict(model=self.model, messages=messages, max_tokens=16384)
            if system_prompt and system_prompt.strip():
                sys_block = {"type": "text", "text": system_prompt}
                if self.dialect.cache_breakpoints:
                    sys_block["cache_control"] = {"type": "ephemeral", "ttl": "1h"}
                payload["system"] = [sys_block]
            if tools:
                payload.update(tools=[dict(name=s["name"], description=s["description"],
                                           input_schema=s["parameters"]) for s in TOOL_SCHEMAS],
                               tool_choice={"type": "any", "disable_parallel_tool_use": True})
            content = self._dispatch(payload)["content"]
            if not tools:
                return "".join(p["text"] for p in content if p["type"] == "text")
            part = next((p for p in content if p["type"] == "tool_use"), None)
            if part:
                return Action(part["name"], part["input"], part["id"])
        elif self.provider == "google":
            text_parts = [{"text": prompt}] if str(prompt) else [{"text": "Continue."}]
            messages[0] = {"role": "user", "parts": text_parts}
            payload = {"contents": messages}
            if system_prompt and system_prompt.strip():
                payload["systemInstruction"] = {"parts": [{"text": system_prompt}]}
            if tools:
                declarations = [{**s, "parameters": {k: v for k, v in s["parameters"].items()
                                 if k != "additionalProperties"}} for s in TOOL_SCHEMAS]
                payload.update(tools=[{"functionDeclarations": declarations}],
                               toolConfig={"functionCallingConfig": {"mode": "ANY"}})
            parts = self._dispatch(payload)["candidates"][0]["content"]["parts"]
            if not tools:
                return "".join(p.get("text", "") for p in parts)
            for part in parts:
                if "functionCall" in part:
                    call = part["functionCall"]
                    return Action(call["name"], call.get("args", {}), call.get("id"), part)
        else:
            if system_prompt and system_prompt.strip():
                # GPT-6.2+ caches leading `developer` message instead of uncached top-level instructions.
                lead_role = "developer" if not caches_instructions(self.model) else "system"
                messages.insert(0, {"role": lead_role, "content": system_prompt})
            payload = dict(model=self.model, messages=messages)
            if self.dialect.cache_key:
                payload["prompt_cache_key"] = self.dialect.cache_key
            elif self.dialect.chat_cache_key and self.thread_id:
                payload["prompt_cache_key"] = self.thread_id
            if tools:
                payload.update(tools=[{"type": "function", "function": s} for s in TOOL_SCHEMAS],
                               tool_choice="required", parallel_tool_calls=False)
            message = self._dispatch(payload)["choices"][0]["message"]
            if not tools:
                return message["content"]
            for item in message.get("tool_calls", []):
                fn = item["function"]
                return Action(fn["name"], json.loads(fn["arguments"]), item["id"])
        raise ValueError("Provider returned no tool call")


http_transport = transport


class ProviderAdapter(ModelAdapter):
    def __init__(self, provider, model, transport=None, *, thread_id: str | None = None, system_prompt: str | None = None):
        self.client = Client(provider, model, transport, thread_id=thread_id)
        self.system_prompt = system_prompt

    def turn(self, prompt, history):
        return self.client.request(prompt, history, tools=True, system_prompt=self.system_prompt)


def create(model, task=None, view="view_a_base", filename=None, transport=None, *, thread_id: str | None = None, system_prompt: str | None = None):
    if model == "offline-oracle":
        from lab_core.evaluation.deterministic import oracle_dir
        return OfflineOracleAdapter(oracle_dir(task, view), filename)
    provider, _, version = model.partition("/")
    return ProviderAdapter(provider, version, transport, thread_id=thread_id, system_prompt=system_prompt)

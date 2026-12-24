"""Local metadata only. Audio content is paired with a source-time transcript."""
import hashlib
import json
import subprocess


def inspect(data):
    meta = {"bytes": str(len(data)), "sha256": hashlib.sha256(data).hexdigest()}
    try:
        raw = subprocess.check_output(["ffprobe", "-v", "error", "-print_format", "json",
                                       "-show_streams", "-show_format", "-i", "pipe:0"],
                                      input=data, timeout=15)
    except FileNotFoundError as exc:
        raise ValueError("missing_ffprobe_for_audio") from exc
    meta["audio"] = json.dumps(json.loads(raw), ensure_ascii=False)
    return meta

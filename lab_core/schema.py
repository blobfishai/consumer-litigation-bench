"""Versioned evidence contracts. Only public_contract() is sent to a solver."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, JsonValue, model_validator

Status = Literal["PROVEN", "CONTRADICTED", "INSUFFICIENT_EVIDENCE", "MIXED"]
View = Literal["view_a_base", "view_b"]
VERSION = "2.0.0"

# Public schedule labels only. Values and tolerances come from the submission
# and the active check, respectively. Exclude fields missing from this packet.
MEMO_MEASURES = {
    "sought_min", "sought_max", "written_min", "written_max", "fee_over_50k_pct",
    "oral_sales_target", "verification_max_set", "unsecured_cards_disclosed_june_19_call",
    "explicit_not_a_loan_stated_june_19", "app_underwriting_fee", "conditions_handling_fee",
    "core_booked_gross_income", "workbook_supported_net_cash_core_ceiling",
    "core_less_full_dec_bad_debt_lower_bound", "balance_tieout_verified",
    "total_rows", "pre_0800_pt_screened_attempts.total", "pre_0800_called_party_local_attempts",
    "pa_gross_billed_usd", "pa_gross_paid_usd", "pa_unpaid_balance_due_usd",
    "precludes_future_pa_enforcement", "included_in_pa_totals", "netted_against_pa_paid",
    "true_price_per_unit", "controlling_signed_conversion_price", "pro_forma_recomputed_price",
    "receivership_holder_exhibit_a_units", "repricing_unit_delta", "net_unit_discrepancy",
    "aggregate_limit_usd", "defense_costs_erode_limit", "retention_usd",
    "claims_for_relief_count", "disputed_invoices_usd", "jury_waived",
}


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, allow_inf_nan=False)


class Criterion(Strict):
    id: str
    description: str = Field(min_length=12)


class OptionDef(Strict):
    id: str = Field(min_length=1)
    label: str = Field(min_length=1)


class DeterministicCheck(Strict):
    key: str
    kind: Literal["number", "integer", "boolean", "date", "enum", "id_set", "string", "object"]
    description: str | None = None
    tolerance: float = Field(default=0, ge=0)
    weight: float = Field(default=1, gt=0)
    fields: dict[str, "DeterministicCheck"] = Field(default_factory=dict)
    options: list[OptionDef] = Field(default_factory=list)
    item_kind: Literal["integer", "string"] | None = None
    allowed_extra_ids: list[str] = Field(default_factory=list)
    critical_ids: list[str] = Field(default_factory=list)
    min_f1: float | None = Field(default=None, gt=0, le=1)

    @model_validator(mode="after")
    def validate_check(self):
        ids = {item.id for item in self.options}
        if len(ids) != len(self.options) or not set(self.critical_ids + self.allowed_extra_ids) <= ids:
            raise ValueError("Invalid option references")
        if self.kind == "enum" or (self.kind == "id_set" and not self.item_kind):
            if len(ids) < 2:
                raise ValueError("Missing choices")
        if bool(self.fields) != (self.kind == "object") or any(
            k != v.key for k, v in self.fields.items()
        ):
            raise ValueError("Invalid object contract")
        return self

    def public(self):
        value = {"key": self.key, "kind": self.kind}
        if self.description:
            value["description"] = self.description
        if self.fields:
            value["fields"] = {k: v.public() for k, v in self.fields.items()}
        if self.item_kind:
            value["item_kind"] = self.item_kind
        if self.tolerance:
            value["tolerance"] = self.tolerance
        if self.min_f1:
            value["min_f1"] = self.min_f1
        if self.allowed_extra_ids:
            value["allowed_extra_ids"] = list(self.allowed_extra_ids)
        if self.critical_ids:
            value["critical_ids"] = list(self.critical_ids)
        return value


class CitationRule(Strict):
    min_grounded_citations: int = Field(ge=1)
    required_claim_keys: list[str] = Field(min_length=1)


class ViewContract(Strict):
    deterministic_checks: list[DeterministicCheck] = Field(min_length=1)
    citation_rule: CitationRule
    options: dict[str, list[OptionDef]]
    required_sections: list[str]
    table_required: bool

    def memo_fields(self):
        """Expose key figures, decisions and every categorical disposition by path."""
        def selected(check, path):
            if check.kind == "enum" or check.key in MEMO_MEASURES or path in MEMO_MEASURES:
                yield path, check
            for key, child in check.fields.items():
                yield from selected(child, f"{path}.{key}")

        return dict(item for check in self.deterministic_checks for item in selected(check, check.key))

    @model_validator(mode="after")
    def validate_keys(self):
        keys = {c.key for c in self.deterministic_checks}
        if len(keys) != len(self.deterministic_checks) or not set(self.citation_rule.required_claim_keys) <= keys:
            raise ValueError("Inconsistent finding keys")
        pending = self.deterministic_checks.copy()
        while pending:
            check = pending.pop()
            pending.extend(check.fields.values())
            if check.options and self.options.get(check.key) != check.options:
                raise ValueError("Unpublished choices")
        return self


class CounterfactualView(Strict):
    view_id: Literal["view_b"]
    withhold: list[str] = Field(default_factory=list)
    add: list[str] = Field(default_factory=list)
    flip_keys: list[str] = Field(min_length=1)


class TaskSpec(Strict):
    task_id: str = Field(pattern=r"^L-\d{2}-\d{2}$")
    schema_version: Literal["2.0.0"]
    canary: Literal["BLOBFISH-LEGAL-ESTATE-CANARY-V2-9K4M-7Q2X-8R5N-3P6W"]
    split: Literal["PUBLIC", "PRIVATE"] = "PUBLIC"
    wing: str
    category: str
    task_slug: str
    instructions: str = Field(min_length=150, max_length=4500)
    deliverable: str = Field(pattern=r"^[a-z0-9_-]+\.docx$")
    documents: list[str] = Field(min_length=1)
    criteria: list[Criterion] = Field(min_length=6)
    view_contracts: dict[View, ViewContract]
    counterfactual: CounterfactualView | None = None
    provenance: str
    as_of_date: str | None = None
    overall_status_question: str | None = None
    document_kinds: dict[str, str] = Field(default_factory=dict)
    document_dates: dict[str, str] = Field(default_factory=dict)
    required_memo_concepts: list[list[str]] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_contract(self):
        expected = {"view_a_base"}
        if self.counterfactual:
            expected.add("view_b")
            if not set(self.counterfactual.withhold) <= set(self.documents):
                raise ValueError("Unknown withheld evidence")
        if self.view_contracts.keys() != expected or len(set(self.documents)) != len(self.documents):
            raise ValueError("Inconsistent view inventory")
        if len({c.id for c in self.criteria}) != len(self.criteria):
            raise ValueError("Duplicate criterion")
        if not all(name in self.instructions for name in [self.deliverable, "verdict.json"]):
            raise ValueError("Missing output instruction")
        return self

    def public_contract(self, view):
        contract = self.view_contracts[view]
        out = dict(task_id=self.task_id, schema_version=self.schema_version,
                   checks=[c.public() for c in contract.deterministic_checks],
                   memo_fields=list(contract.memo_fields()),
                   **contract.model_dump(exclude={"deterministic_checks"}))
        if self.overall_status_question:
            out["overall_status_question"] = self.overall_status_question
        if self.as_of_date:
            out["as_of_date"] = self.as_of_date
        return out


class Citation(Strict):
    claim_key: str
    file: str
    locator: str
    quote: str = Field(max_length=5000)


class Verdict(Strict):
    task_id: str = Field(pattern=r"^L-\d{2}-\d{2}$")
    schema_version: Literal["2.0.0"]
    overall_status: Status
    findings: dict[str, JsonValue]
    citations: list[Citation]


def spec(task):
    from lab_core.paths import task_spec_path
    return TaskSpec.model_validate_json(task_spec_path(task).read_bytes())

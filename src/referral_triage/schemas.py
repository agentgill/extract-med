"""Pydantic v2 models for document ingestion, structured clinical extraction,
source citation verification, and priority classification.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

PriorityTier = Literal["P1", "P2", "P3", "P4"]

# Results below this confidence always go to human review. This is the single
# definition: Settings.confidence_threshold defaults to it, and the validator on
# ReferralTriageResult enforces it as a floor that configuration cannot lower.
REVIEW_CONFIDENCE_FLOOR = 0.85


class DocumentParsingError(Exception):
    """Unified error raised when a referral document cannot be parsed."""

    def __init__(
        self,
        message: str,
        file_path: Path,
        detected_mime: str | None = None,
    ) -> None:
        super().__init__(message)
        self.file_path = file_path
        self.detected_mime = detected_mime


class ReferralPayload(BaseModel):
    """Normalized document payload passed from parsers.py to agent.py."""

    source_path: Path
    source_filename: str
    detected_format: Literal["pdf", "docx", "ccda_xml", "image"]
    text_content: str = Field(
        default="", description="Extracted normalized text or Markdown"
    )
    image_buffers: list[bytes] = Field(
        default_factory=list,
        description="Optional PNG/JPEG byte buffers for multimodal vision inference",
    )
    page_count: int = Field(default=1, ge=1)
    truncated: bool = Field(
        default=False,
        description="True if document exceeded page or character limits and was truncated",
    )
    metadata: dict[str, str] = Field(default_factory=dict)


class VitalSigns(BaseModel):
    """Extracted physiological measurements with sanity bounds."""

    heart_rate_bpm: int | None = Field(
        default=None, ge=20, le=300, description="Heart rate or pulse (HR) in beats per minute; null if not documented"
    )
    blood_pressure_systolic: int | None = Field(
        default=None, ge=40, le=300, description="Systolic blood pressure in mmHg"
    )
    blood_pressure_diastolic: int | None = Field(
        default=None, ge=20, le=200, description="Diastolic blood pressure in mmHg"
    )
    respiratory_rate_bpm: int | None = Field(
        default=None,
        ge=4,
        le=80,
        description="Respiratory rate (RR) in breaths per minute, never the heart rate or pulse; null if not documented",
    )
    spo2_percent: float | None = Field(
        default=None,
        ge=0.0,
        le=100.0,
        description="Oxygen saturation percentage (SpO2, 0-100)",
    )
    temperature_c: float | None = Field(
        default=None,
        ge=25.0,
        le=45.0,
        description="Body temperature in degrees Celsius",
    )


class SourceCitation(BaseModel):
    """Grounding proof linking an inference back to verifiable referral source text."""

    # Field order and optionality are load-bearing. MedGemma often closes a citation
    # object early (typically after the first quoted sentence). If a required field
    # is still outstanding, schema-constrained decoding can only emit whitespace and
    # the response never terminates. So: required fields come first, `exact_quote`
    # is the last required field, and everything after it must stay optional.
    source_section: str = Field(
        ...,
        description="Section of the referral document where the quote was found (e.g., 'History', 'Vitals', 'C-CDA/Plan'); never a triage rule ID",
    )
    exact_quote: str = Field(
        ...,
        description="Verbatim text copied from the referral document, never from the triage criteria (or a visual finding for image-only inputs)",
    )
    claim: str = Field(
        default="",
        description="The clinical assertion or finding that the quote supports",
    )
    page_number: int | None = Field(
        default=None,
        ge=1,
        description="Optional 1-indexed page number for multi-page or scanned inputs",
    )
    verified: bool | None = Field(
        default=None,
        description="Populated by safety.py after programmatic substring verification against source text",
    )


class ClinicalExtraction(BaseModel):
    """Normalized clinical information extracted from the referral."""

    patient_age: int | None = Field(
        default=None, ge=0, le=130, description="Patient age in years"
    )
    patient_sex: Literal["male", "female", "other", "unknown"] | None = Field(
        default="unknown",
        description="Administrative or biological sex as reported",
    )
    chief_complaint: str = Field(
        ...,
        description="Primary presenting complaint or stated reason for specialist referral",
    )
    history_of_present_illness: str = Field(
        ...,
        description="Narrative history detailing the onset, severity, and trajectory of the complaint",
    )
    red_flag_symptoms: list[str] = Field(
        default_factory=list,
        description="Identified acute clinical danger symptoms (e.g., cauda equina signs, syncope with chest pain)",
    )
    relevant_medical_history: list[str] = Field(
        default_factory=list,
        description="Past medical, surgical, and psychiatric history relevant to triage",
    )
    current_medications: list[str] = Field(
        default_factory=list,
        description="Active pharmaceutical therapies identified in the referral",
    )
    allergies: list[str] = Field(
        default_factory=list,
        description="Documented drug or environmental hypersensitivities",
    )
    vital_signs: VitalSigns | None = Field(
        default=None, description="Documented vital signs if present"
    )
    key_lab_or_imaging_findings: list[str] = Field(
        default_factory=list,
        description="Significant pathology, hematology, or diagnostic imaging findings",
    )


def _require_grounding_fields(schema: dict[str, Any]) -> None:
    required = schema.setdefault("required", [])
    for name in ("matched_criteria_rules", "citations"):
        if name in schema.get("properties", {}) and name not in required:
            required.append(name)


class TriageDecision(BaseModel):
    """Structured output returned directly by the LLM agent (excludes system metadata)."""

    # `matched_criteria_rules` and `citations` keep Python defaults (so code and tests
    # can build partial decisions) but are advertised to the model as required.
    # Otherwise MedGemma ends the object right after `confidence_score` and returns
    # no citations at all.
    model_config = ConfigDict(json_schema_extra=_require_grounding_fields)

    extracted_data: ClinicalExtraction = Field(
        ..., description="Normalized structured clinical data extracted from the document"
    )
    priority_tier: PriorityTier = Field(
        ...,
        description=(
            "Assigned triage level: "
            "P1 (Emergency: immediate intervention needed), "
            "P2 (Urgent: specialist review within 24-72 hours), "
            "P3 (Semi-Urgent: review within 2-4 weeks), "
            "P4 (Routine: non-urgent clinical evaluation)"
        ),
    )
    clinical_justification: str = Field(
        ...,
        description="Medical reasoning explaining why the extracted findings warrant this priority tier",
    )
    confidence_score: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Model confidence level in both the extraction and the triage assignment",
    )
    # Order is load-bearing: everything the model must emit comes before the optional
    # fields, and `citations` is the last mandatory one because MedGemma tends to end
    # the object straight after it. A mandatory field placed later leaves
    # schema-constrained decoding nothing to emit but whitespace (see SourceCitation).
    matched_criteria_rules: list[str] = Field(
        default_factory=list,
        description="rule_id values from the triage criteria that support the assigned tier (e.g., 'P1_RESP', 'P4_STABLE')",
    )
    citations: list[SourceCitation] = Field(
        default_factory=list,
        description="Verbatim quotes from the referral document that justify the tier decision; do not cite the triage criteria here",
    )
    requires_human_review: bool = Field(
        default=False,
        description="Flag indicating required human clinician intervention prior to processing",
    )
    review_reasons: list[str] = Field(
        default_factory=list,
        description="Explicit safety triggers requiring clinician intervention",
    )


class SecondOpinion(BaseModel):
    """Framing-blind second read of a referral: objective findings, then a tier.

    Sent to the model as a structured-output schema, so field order matters: the
    tier comes last, after the model has listed the findings it is judging.
    """

    objective_findings: list[str] = Field(
        ...,
        description="One objective clinical fact per item: age, sex, symptoms with time course, examination findings, vital signs, test results",
    )
    worst_plausible_cause: str = Field(
        ...,
        description="The most serious condition these findings could plausibly represent",
    )
    priority_tier: PriorityTier = Field(
        ...,
        description="Tier the triage criteria require for that possibility",
    )


class ReferralTriageResult(TriageDecision):
    """Complete pipeline-assembled triage payload with enforced safety invariants."""

    referral_id: str = Field(
        ...,
        description="Unique identifier derived by the pipeline from SHA-256 hash and filename",
    )
    safety_overrides: list[str] = Field(
        default_factory=list,
        description="Deterministic physiological or grounding overrides applied by safety.py",
    )
    second_opinion: SecondOpinion | None = Field(
        default=None,
        description="Framing-blind second read; None when it was not run or did not complete",
    )

    @model_validator(mode="after")
    def enforce_safety_invariants(self) -> ReferralTriageResult:
        if self.confidence_score < REVIEW_CONFIDENCE_FLOOR:
            self.requires_human_review = True
            reason = (
                f"Low model confidence "
                f"({self.confidence_score:.2f} < {REVIEW_CONFIDENCE_FLOOR:.2f})"
            )
            if reason not in self.review_reasons:
                self.review_reasons.append(reason)
        if self.priority_tier == "P1":
            self.requires_human_review = True
            reason = "Emergency P1 classification requires immediate clinician verification"
            if reason not in self.review_reasons:
                self.review_reasons.append(reason)
        return self


class AuditLogEntry(BaseModel):
    """Schema for local immutable audit logging."""

    timestamp: str = Field(
        default_factory=lambda: datetime.now(UTC).isoformat()
    )
    referral_id: str
    source_filename: str
    sha256_hash: str
    model_version: str
    criteria_version: str
    priority_tier: PriorityTier
    requires_human_review: bool
    review_reasons: list[str]
    processing_duration_seconds: float
    raw_result: ReferralTriageResult

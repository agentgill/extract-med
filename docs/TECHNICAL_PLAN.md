# Technical Plan: Local Medical Referral Prioritization System

> **This is the original design specification, kept for reference. The implementation has moved on.**
> For the current behaviour see the [README](../README.md), the [pipeline diagram](diagram/pipeline.md) and [`AGENTS.md`](../AGENTS.md).

## Changes since this plan

- **Second opinion added.** Every text referral gets a second model call that lists only the objective findings and assigns a tier while ignoring the referrer's framing. A more urgent second opinion, or a failed one, forces human review. This is now the main defence against tiers that are too low. The plan does not describe it.
- **Model confidence is not a usable signal.** The plan relies on a 0.85 confidence threshold for escalation. In testing the model reported 0.85 to 1.00 even on wrong answers, so the threshold never fires. It remains in the code as a floor.
- **Red-flag phrase rules added, with limited value.** `config/red_flags.yaml` holds phrase rules that force review. They did not generalise to letters they were not written against.
- **Default model is the 26B variant** (`medgemma2:26b`), not the smaller model, because it gives fewer tiers that are too low.
- **Structured output needed workarounds.** Field order in the model-facing schemas is deliberate, the output cap is sent as `max_tokens`, and model "thinking" is disabled. See `AGENTS.md`.
- **Prompt-delimiter defence.** Document text and filenames are stripped of anything imitating the prompt's fence markup, and such referrals are forced to review.
- **Retries.** Model calls retry when the local runtime is unreachable, for example while it restarts.
- **The LiteRT-LM runtime described below was never tested.** Only Ollama has been used.
- **Document folders moved under `io/`.** `inbound_referrals/`, `processing/`, `output/` and `review_queue/` now sit in `io/`, and the audit log is `data/audit.jsonl`; the plan shows the folders at the top level and the log in `logs/`.
- **Benchmarks.** Three synthetic case sets and a stability run exist; see [`docs/results/`](results/README.md).

---

The original plan follows unchanged.

Target Architecture & Workflow Specification for Offline Apple Silicon Deployment Using MedGemma 2 and Pydantic AI.

## 1. Objective & Scope

### 1.1 System Objective

The purpose of this specification is to define the implementation architecture for an offline, local-first Python service on macOS. The system automatically monitors an inbound directory for incoming medical referral documents (PDF, DOCX, C-CDA XML, and raster medical images), extracts normalized clinical entities, and assigns a clinical priority tier (P1 through P4) grounded directly in the source text and enforced by deterministic physiological safety guardrails.

The system operates zero-egress: all document processing, OCR/vision analysis, schema parsing, state tracking, and multimodal large language model inference run strictly within the local macOS environment via Apple Silicon unified memory.

### 1.2 Clinical Safety & Governance Notice

MedGemma 2 is an open developer foundation model intended for research and engineering prototypes. It is not an FDA-cleared, CE-marked, or MHRA-approved medical device.

Outputs produced by this pipeline—including extracted clinical entities, severity classifications, and priority recommendations—are decision-support heuristics only. All outputs require clinical validation and human-in-the-loop (HITL) clinician verification before initiating any administrative scheduling, clinical escalation, or patient-care decisions. The system is designed to route borderline, low-confidence, ungrounded, or emergency classifications directly to dedicated human review queues.

## 2. System Architecture & Technology Stack

The prototype architecture isolates file observation, document transformation, structured AI inference, deterministic safety verification, and output audit logging into clean modular boundaries.

| Architectural Layer | Selected Technology | Operational Parameters & Configuration |
| --- | --- | --- |
| Compute Platform | macOS (Apple Silicon: M-Series) | 24 GB+ unified RAM recommended for 16-bit E4B or quantized 26B MoE; 12 GB+ minimum for 4-bit LiteRT-LM |
| Model Runtime (Primary) | Ollama (`v0.40.20+`) | Serving MedGemma 2 E4B (`medgemma2`) / 26B MoE (`medgemma2:26b`) at `http://localhost:11434/v1` via OpenAI-compatible endpoints (configure explicit `num_ctx`) |
| Model Runtime (Edge Alternative) | LiteRT-LM (`litert-lm serve`) | Serving `litert-community/medgemma-2-e4b-it-litert-lm` (INT4/INT8 mixed PTQ, 16k+ context recommended; cap pages if using 8k) |
| Orchestration & Schemas | Pydantic AI (`pydantic-ai>=0.1.0`) | `OpenAIChatModel` + `OpenAIProvider(base_url=...)` at `temperature=0.0`, enforcing typed Pydantic v2 schemas |
| Deterministic Safety Layer | Pure Python (`safety.py`) | Physiological guardrail overrides (e.g., SpO2 < 90% -> P1), programmatic verbatim citation checks, confidence escalation |
| File Ingestion & Queueing | `watchdog` + `asyncio.Queue` | Thread-safe bridge (`loop.call_soon_threadsafe`), bounded concurrency (`max_workers=1` for local GPU inference), write-settling debounce |
| State & Deduplication | SQLite (WAL mode) + JSONL | O(1) SHA-256 deduplication and job state in `./data/state.db`; append-only `./logs/audit.jsonl` with `0600` permissions |
| Text Document Parsers | `pymupdf` (`fitz`), `python-docx`, `filetype` | Magic-byte detection; native PDF text extraction with 150 DPI PNG fallback and page caps; DOCX tables to Markdown |
| Clinical Data Parser | `lxml` (`etree`) hardened XMLParser | Deterministic XPath extraction of demographics, problems, vitals, and medications from C-CDA XML with `resolve_entities=False, no_network=True` |
| Multimodal Handling | Native MedGemma 2 Vision | Passing rendered scanned PDF pages, ultrasound snapshots, or clinical photos via Pydantic AI `BinaryContent` |

### 2.1 Model Runtime Deployment Modes

#### Option A: Ollama OpenAI-Compatible Service (Recommended)

Ollama exposes a standardized local endpoint compatible with standard OpenAI client libraries:

```bash
# Pull MedGemma 2 local weights (E4B default; use medgemma2:26b for 26B MoE)
ollama pull medgemma2
# Start the server only if Ollama is not already running in the background
ollama serve

# Confirm endpoint availability
curl http://localhost:11434/v1/models
```

#### Option B: Google LiteRT-LM Local Server

For optimized execution on quantized model artifacts:

```bash
# Launch LiteRT-LM runtime exposing OpenAI-compatible endpoint
litert-lm serve \
  --model_path=litert-community/medgemma-2-e4b-it-litert-lm \
  --port=11434 \
  --max_context_tokens=16384 \
  --thinking_budget=4096
```

*Context Budget Note:* If running with an 8,192-token window and a 4,096-token thinking budget, only ~4,096 tokens remain for system instructions, `triage_criteria.yaml`, JSON schema definitions, and referral text/images. The parser enforces configurable page and character caps and automatically flags truncated referrals with `requires_human_review = True`.

## 3. End-to-End Workflow Specification

```text
[Inbound Folder] --> (Watchdog + Startup Sweep -> asyncio.Queue) --> [Processing Folder]
                                                                            |
                                                                            v
                                                                     (Format Parser)
                                                                            |
                                           +--------------------------------+
                                           | (Parse/Inference Error)        | (ReferralPayload)
                                           v                                v
                                [review_queue/failed/]          (Pydantic AI + MedGemma 2)
                                                                            |
                                                                            v
                                                             (Deterministic Safety Engine)
                                                                            |
[SQLite WAL + Audit Log (JSONL)] <-- [Router] <-----------------------------+
                                        |
                       +----------------+----------------+
                       |                                 |
                       v                                 v
               [Priority Queues]                 [Review Queue]
            (./output/P1 ... P4/)        (Low Confidence / Ungrounded / P1)
```

### 3.1 Step 1: Folder Ingestion, Startup Recovery, and Stabilization

- **Startup Recovery Sweep:** On boot, the service scans `./processing/` for orphaned files left by a prior crash and re-enqueues them, then scans `./inbound_referrals/` for any files dropped while the service was offline.
- **Event-Driven Watchdog:** `watchdog.observers.Observer` monitors `./inbound_referrals/` for `FileCreatedEvent` and `FileMovedEvent`. Because `watchdog` callbacks execute on a background thread, events are bridged into the `asyncio` event loop via `loop.call_soon_threadsafe(queue.put_nowait, path)`.
- **Bounded Concurrency:** A worker pool pulls from `asyncio.Queue` with `max_workers=1` by default to prevent Apple Silicon unified memory thrashing and Ollama request timeouts during batch drops.
- **Write Stabilization Debounce:** To prevent reading half-written or locked files, the worker polls file size at 500ms intervals until the byte count remains unchanged across three consecutive checks.
- **O(1) Deduplication:** A SHA-256 digest is computed and checked against `./data/state.db` (SQLite in WAL mode). If already processed, the file is moved to `./review_queue/duplicates/`.
- **Atomic Relocation:** Validated source files are atomically relocated into `./processing/` before parsing begins.

### 3.2 Step 2: Format Detection and Pre-Processing

The pipeline inspects both file extension and magic-byte signatures (`filetype`):

- **PDF (`.pdf`):** Extracted using `pymupdf` (`fitz`). If selectable text yields fewer than 30 words per page, the document triggers automatic vision fallback: pages are rendered to PNG at 150 DPI (balancing readability and VLM token cost) up to `max_vision_pages` (default 10). If the document exceeds the page cap, `truncated=True` is recorded on `ReferralPayload` to force human review.
- **Word (`.docx`):** Parsed via `python-docx`. Paragraphs and table structures are translated into Markdown grid tables to preserve relational tabular data.
- **C-CDA (`.xml`):** Parsed via `lxml.etree` using a hardened `XMLParser(resolve_entities=False, no_network=True, huge_tree=False)` to prevent XXE and entity expansion attacks. Structured Continuity of Care Document sections (Problems, Allergies, Medications, Vitals, Results) are extracted via XPath into normalized text.
- **Images (`.png`, `.jpg`, `.jpeg`):** Loaded into binary payloads for MedGemma 2 vision ingestion.
- **Unified Output & Errors:** Parsing returns a typed `ReferralPayload` containing normalized text, extracted metadata, image buffers, and truncation flags. Malformed or unreadable inputs raise a unified `DocumentParsingError` with file metadata, routing the file to `./review_queue/failed/` with an error sidecar JSON.

### 3.3 Step 3: Extraction, Grounding, and Priority Classification

- Pydantic AI passes the unified `ReferralPayload` (with untrusted document content wrapped in explicit `<REFERRAL_DOCUMENT>` delimiters to mitigate prompt injection) alongside `./config/triage_criteria.yaml` to MedGemma 2 via the local OpenAI-compatible server.
- The agent runs at `temperature=0.0` with structured output targeting `TriageDecision` (separate from system-owned metadata like `referral_id` so the model cannot hallucinate or mangle identifiers) and up to 3 validation retries.
- **Source Grounding:** For each clinical deduction and priority justification, the model extracts an `exact_quote` from the source text within `SourceCitation`. For vision-only inputs without extracted text, citations include `page_number` and a concise visual finding description.

### 3.4 Step 4: Deterministic Safety Verification (`safety.py`)

Because LLM self-reported confidence scores are poorly calibrated, every `TriageDecision` passes through deterministic Python safety checks before routing:

1. **Physiological Red-Flag Guardrails:** Objective extracted vitals (e.g., `spo2_percent < 90.0`, `blood_pressure_systolic < 90`, `heart_rate_bpm > 140` or `< 40`, `respiratory_rate_bpm > 30`) automatically escalate `priority_tier` to `"P1"` and record a deterministic rule override so critical physiology can never be under-triaged.
2. **Programmatic Citation Verification:** For text-backed referrals, each `SourceCitation.exact_quote` is verified against the whitespace-normalized source text. Any unverified/hallucinated citation sets `citation.verified = False`, triggers `requires_human_review = True`, and logs the ungrounded claim in `review_reasons`.
3. **Mandatory Escalation Triggers:** `requires_human_review = True` is enforced via Pydantic `@model_validator(mode="after")` and `safety.py` whenever:
   - `priority_tier == "P1"`
   - `confidence_score < 0.85`
   - Any citation fails verbatim verification (on text documents)
   - The source document was truncated (`payload.truncated == True`)
   - Vision-only inference was used without selectable text

### 3.5 Step 5: Routing, Audit Logging, and PHI Hygiene

- **Serialization:**
  - Machine output: `./output/<priority_tier>/<referral_id>.triage.json`
  - Clinician Markdown summary: `./output/<priority_tier>/<referral_id>.summary.md`
  - Source file copy (if escalated): `./review_queue/<referral_id>_<filename>`
  - Unrecoverable errors: `./review_queue/failed/<filename>` + `<filename>.error.json`
- **Audit Trail & State:** Processing state and SHA-256 hash are committed to `./data/state.db` (SQLite WAL), and an append-only `AuditLogEntry` is written to `./logs/audit.jsonl`.
- **PHI Hygiene:** All output, state, and log files are created with restrictive permissions (`0600`). Local macOS notifications emitted on P1 or human-review escalations MUST NEVER contain PHI (patient age/sex, clinical text, or quotes)—only `referral_id`, `priority_tier`, and `requires_human_review`. Production deployments should run on FileVault-encrypted volumes with defined retention/rotation policies.

## 4. Data Models & Pydantic Schemas

Below are the production-grade Pydantic v2 schemas required for structured validation (`src/referral_triage/schemas.py`).

```python
"""src/referral_triage/schemas.py
Pydantic v2 models for document ingestion, structured clinical extraction,
source citation verification, and priority classification.
"""
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal, Optional
from pydantic import BaseModel, Field, model_validator

PriorityTier = Literal["P1", "P2", "P3", "P4"]


class DocumentParsingError(Exception):
    """Unified error raised when a referral document cannot be parsed."""

    def __init__(self, message: str, file_path: Path, detected_mime: Optional[str] = None):
        super().__init__(message)
        self.file_path = file_path
        self.detected_mime = detected_mime


class ReferralPayload(BaseModel):
    """Normalized document payload passed from parsers.py to agent.py."""

    source_path: Path
    source_filename: str
    detected_format: Literal["pdf", "docx", "ccda_xml", "image"]
    text_content: str = Field(default="", description="Extracted normalized text or Markdown")
    image_buffers: list[bytes] = Field(
        default_factory=list,
        description="Optional PNG/JPEG byte buffers for multimodal vision inference",
    )
    page_count: int = Field(default=1, ge=1)
    truncated: bool = Field(
        default=False,
        description="True if document exceeded page or token limits and was truncated",
    )
    metadata: dict[str, str] = Field(default_factory=dict)


class VitalSigns(BaseModel):
    """Extracted physiological measurements with sanity bounds."""

    heart_rate_bpm: Optional[int] = Field(
        default=None, ge=20, le=300, description="Heart rate in beats per minute"
    )
    blood_pressure_systolic: Optional[int] = Field(
        default=None, ge=40, le=300, description="Systolic blood pressure in mmHg"
    )
    blood_pressure_diastolic: Optional[int] = Field(
        default=None, ge=20, le=200, description="Diastolic blood pressure in mmHg"
    )
    respiratory_rate_bpm: Optional[int] = Field(
        default=None, ge=4, le=80, description="Respiratory rate in breaths per minute"
    )
    spo2_percent: Optional[float] = Field(
        default=None, ge=0.0, le=100.0, description="Oxygen saturation percentage (SpO2, 0-100)"
    )
    temperature_c: Optional[float] = Field(
        default=None, ge=25.0, le=45.0, description="Body temperature in degrees Celsius"
    )


class SourceCitation(BaseModel):
    """Grounding proof linking an inference back to verifiable referral source text."""

    claim: str = Field(
        ..., description="The clinical assertion or finding made by the extraction engine"
    )
    exact_quote: str = Field(
        ...,
        description="Verbatim text snippet from the source referral (or visual finding for image-only inputs)",
    )
    source_section: str = Field(
        ...,
        description="Document section where the text was located (e.g., 'History', 'Vitals', 'C-CDA/Plan')",
    )
    page_number: Optional[int] = Field(
        default=None, ge=1, description="Optional 1-indexed page number for multi-page or scanned inputs"
    )
    verified: Optional[bool] = Field(
        default=None,
        description="Populated by safety.py after programmatic substring verification against source text",
    )


class ClinicalExtraction(BaseModel):
    """Normalized clinical information extracted from the referral."""

    patient_age: Optional[int] = Field(default=None, ge=0, le=130, description="Patient age in years")
    patient_sex: Optional[Literal["male", "female", "other", "unknown"]] = Field(
        default="unknown", description="Administrative or biological sex as reported"
    )
    chief_complaint: str = Field(
        ..., description="Primary presenting complaint or stated reason for specialist referral"
    )
    history_of_present_illness: str = Field(
        ..., description="Narrative history detailing onset, severity, and trajectory"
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
    vital_signs: Optional[VitalSigns] = Field(
        default=None, description="Documented vital signs if present"
    )
    key_lab_or_imaging_findings: list[str] = Field(
        default_factory=list,
        description="Significant pathology, hematology, or diagnostic imaging findings",
    )


class TriageDecision(BaseModel):
    """Structured output returned directly by the LLM agent (excludes system metadata)."""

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
        ..., description="Medical reasoning explaining why the extracted findings warrant this tier"
    )
    matched_criteria_rules: list[str] = Field(
        default_factory=list,
        description="Identifiers of explicit clinical criteria matches from triage_criteria.yaml",
    )
    citations: list[SourceCitation] = Field(
        default_factory=list,
        description="Citations extracted directly from source text justifying the tier decision",
    )
    confidence_score: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Model confidence level in both the extraction and the triage assignment",
    )
    requires_human_review: bool = Field(
        default=False,
        description="Flag indicating required human clinician intervention prior to processing",
    )
    review_reasons: list[str] = Field(
        default_factory=list,
        description="Explicit safety triggers requiring clinician intervention",
    )


class ReferralTriageResult(TriageDecision):
    """Complete pipeline-assembled triage payload with enforced safety invariants."""

    referral_id: str = Field(
        ..., description="Unique identifier derived by the pipeline from SHA-256 hash and filename"
    )
    safety_overrides: list[str] = Field(
        default_factory=list,
        description="Deterministic physiological or grounding overrides applied by safety.py",
    )

    @model_validator(mode="after")
    def enforce_safety_invariants(self) -> "ReferralTriageResult":
        if self.confidence_score < 0.85:
            self.requires_human_review = True
            reason = f"Low model confidence ({self.confidence_score:.2f} < 0.85)"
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
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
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
```

## 5. Recommended Repository Structure

```text
extract-med/
├── pyproject.toml
├── README.md
├── docs/
│   └── TECHNICAL_PLAN.md
├── config/
│   └── triage_criteria.yaml
├── data/
│   └── state.db
├── inbound_referrals/
├── processing/
├── review_queue/
│   ├── duplicates/
│   └── failed/
├── output/
│   ├── P1/
│   ├── P2/
│   ├── P3/
│   └── P4/
├── logs/
│   └── audit.jsonl
├── src/
│   └── referral_triage/
│       ├── __init__.py
│       ├── config.py
│       ├── schemas.py
│       ├── parsers.py
│       ├── safety.py
│       ├── agent.py
│       ├── store.py
│       ├── watcher.py
│       ├── pipeline.py
│       └── main.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_schemas.py
    ├── test_parsers.py
    ├── test_safety.py
    ├── test_pipeline.py
    ├── run_evaluation.py
    └── fixtures/
        ├── sample_ccda.xml
        ├── sample_referral.docx
        ├── synthetic_referral_p1.pdf
        └── synthetic_referral_p4.pdf
```

### 5.1 Dependency Specification (`pyproject.toml`)

```toml
[build-system]
requires = ["hatchling>=1.24.0"]
build-backend = "hatchling.build"

[project]
name = "medical-referral-triage"
version = "0.1.0"
description = "Local Apple Silicon medical referral prioritization pipeline using MedGemma 2"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "pydantic>=2.7.0",
    "pydantic-ai>=0.1.0",
    "watchdog>=4.0.0",
    "pymupdf>=1.24.0",
    "python-docx>=1.1.0",
    "lxml>=5.2.0",
    "filetype>=1.2.0",
    "pillow>=10.3.0",
    "pyyaml>=6.0.1",
    "openai>=1.40.0",
    "rich>=13.7.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
]

[project.scripts]
referral-triage = "referral_triage.main:cli"

[tool.hatch.build.targets.wheel]
packages = ["src/referral_triage"]

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
```

### 5.2 Criteria Configuration File (`config/triage_criteria.yaml`)

```yaml
version: "2025.1.0"
specialty: "General Outpatient Referral & Acute Intake"
rules:
  P1:
    description: "Emergency / Immediate Intervention Required"
    target_timeframe: "Immediate / Same Day"
    triggers:
      - rule_id: "P1_CARDIO"
        condition: "Chest pain with unstable vitals, diaphoresis, or suspected acute coronary syndrome"
      - rule_id: "P1_NEURO"
        condition: "Sudden focal neurological deficit within 24h, thunderclap headache, or acute cauda equina signs"
      - rule_id: "P1_RESP"
        condition: "Severe respiratory distress, stridor, or SpO2 < 90% on room air"
      - rule_id: "P1_SEPSIS"
        condition: "Suspected severe infection with hemodynamic compromise or altered mental state"
  P2:
    description: "Urgent Outpatient Review"
    target_timeframe: "Within 24 to 72 hours"
    triggers:
      - rule_id: "P2_ONCO"
        condition: "Suspected malignancy meeting high-risk fast-track 2-week-wait criteria without acute collapse"
      - rule_id: "P2_INTRACTABLE"
        condition: "Severe unmanaged pain unresponsive to primary care intervention"
      - rule_id: "P2_RAPID_DECLINE"
        condition: "Subacute neurological or functional deterioration over days to weeks"
  P3:
    description: "Semi-Urgent Outpatient Review"
    target_timeframe: "Within 2 to 4 weeks"
    triggers:
      - rule_id: "P3_MODERATE"
        condition: "Moderate symptoms causing functional impairment without red flags"
      - rule_id: "P3_CHRONIC_UNSTABLE"
        condition: "Exacerbation of chronic condition not responding to first-line optimization"
  P4:
    description: "Routine Outpatient Scheduling"
    target_timeframe: "Standard queue"
    triggers:
      - rule_id: "P4_STABLE"
        condition: "Stable long-standing symptoms, non-urgent second opinions, or routine reviews"
```

## 6. Implementation Milestones & AI Coding Assistant Guide

Execute the following milestones sequentially. Do not advance until the current milestone's unit tests pass.

### Phase 1: Environment Setup & Core Data Contracts

- **Task:** Scaffold the directory tree, create the Python 3.11+ virtual environment, install dependencies from `pyproject.toml`, and implement `config.py`, `schemas.py`, and `config/triage_criteria.yaml`.
- **Verification:** Run `pytest tests/test_schemas.py` to verify field bounds, `@model_validator` escalation enforcement (confidence < 0.85 and P1), and UTC timestamp serialization.

### Phase 2: Multi-Format Document Ingestion Engine (`parsers.py`)

- **Task:** Implement `src/referral_triage/parsers.py` exposing `async def parse_document(file_path: Path) -> ReferralPayload`:
  - Magic-byte detection via `filetype` with extension fallback.
  - PDF parser using `fitz` with text-density checks; fallback rendering to 150 DPI PNG `list[bytes]` with `max_vision_pages` cap.
  - Word parser using `python-docx` converting body paragraphs and tables into Markdown tables.
  - Hardened C-CDA XML parser using `lxml.etree.XMLParser(resolve_entities=False, no_network=True)` with XPath mappings for `//hl7:observation`, `//hl7:substanceAdministration`, and `//hl7:section`.
  - Unified `DocumentParsingError` for malformed/corrupt inputs.
- **Verification:** Run `pytest tests/test_parsers.py` against fixtures in `tests/fixtures/`.

### Phase 3: Pydantic AI Agent & Deterministic Safety Layer (`agent.py`, `safety.py`)

- **Task:** Initialize `pydantic-ai` targeting the local OpenAI-compatible endpoint (`http://localhost:11434/v1`) via `OpenAIChatModel` + `OpenAIProvider(base_url=...)` at `temperature=0.0`, enforcing `TriageDecision` with up to 3 retries and prompt-injection delimiters. Implement `safety.py` for physiological red-flag overrides and programmatic verbatim citation verification.
- **Verification:** Run `pytest tests/test_safety.py` and end-to-end agent tests (offline with `TestModel` and optionally live against Ollama) asserting verified citations and P1 guardrail overrides.

### Phase 4: SQLite Store, Async Watcher & Processing Pipeline (`store.py`, `watcher.py`, `pipeline.py`, `main.py`)

- **Task:** Implement:
  - SQLite WAL deduplication/state store + `0600` append-only `audit.jsonl`.
  - `watchdog` folder observer bridged to `asyncio.Queue` via `loop.call_soon_threadsafe` with `max_workers=1`, file-size debounce, and startup recovery sweep.
  - Routing to `./output/<tier>/`, `./review_queue/`, `./review_queue/duplicates/`, and `./review_queue/failed/`.
  - PHI-free local notification hook.
- **Verification:** Run `pytest tests/test_pipeline.py` covering normal routing, duplicate blocking, crash/error routing to `failed/`, and audit log integrity.

### Phase 5: Local Clinical Evaluation Harness

- **Task:** Build `tests/run_evaluation.py` executing the pipeline against a synthetic benchmark set of 20 clinician-annotated referrals.
- **Deliverable:** Terminal confusion matrix and classification report comparing MedGemma 2 triage tiers against gold-standard targets, logging accuracy, under-triage rate (P1/P2 categorized as P3/P4), and programmatic citation hallucination rate.

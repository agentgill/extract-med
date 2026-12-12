# Local Medical Referral Prioritization System (Pilot)

Offline, zero-egress Apple Silicon Python service for medical referral ingestion, structured clinical extraction, programmatic citation verification, and priority tiering (P1–P4) using **MedGemma 2** and **Pydantic AI**.

> **Clinical Safety Notice:** MedGemma 2 is an open developer foundation model, not a cleared medical device. Outputs are decision-support heuristics only and require human-in-the-loop (HITL) clinician verification before any clinical or scheduling action.

## Architecture

See [docs/TECHNICAL_PLAN.md](docs/TECHNICAL_PLAN.md) for the full architecture specification.

Key components:
- `src/referral_triage/parsers.py`: Magic-byte sniffing, PDF (`pymupdf`) with 150 DPI vision fallback & page caps, DOCX (`python-docx`) with Markdown tables, hardened C-CDA XML (`lxml` with `resolve_entities=False, no_network=True`), and raster images.
- `src/referral_triage/agent.py`: Pydantic AI `Agent` configured with `OpenAIChatModel` + `OpenAIProvider` at `temperature=0.0`, prompt-injection delimiters, and `TriageDecision` schema enforcement.
- `src/referral_triage/safety.py`: Deterministic physiological guardrails (e.g., `SpO2 < 90% -> P1`), programmatic verbatim citation verification, and low-confidence / P1 human-review escalation.
- `src/referral_triage/store.py`: SQLite WAL deduplication & job state store (`data/state.db`) plus `0600` append-only `logs/audit.jsonl`.
- `src/referral_triage/watcher.py` & `pipeline.py`: Thread-safe `watchdog` + `asyncio.Queue` with `max_workers=1`, write-stabilization debounce, startup crash recovery, and dead-letter routing (`review_queue/failed/`).

## Quick Start (macOS Apple Silicon)

### 1. Create Python 3.12 Virtual Environment & Install

```bash
/opt/homebrew/bin/python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### 2. Run Offline Test Suite & Evaluation Harness

```bash
pytest
python tests/run_evaluation.py --mode mock
```

### 3. Run Against Local Ollama + MedGemma 2

```bash
# Requires Ollama v0.40.20+ (start `ollama serve` only if Ollama is not already running)
ollama pull medgemma2:26b   # default; about 19 GB on disk, 18-26 GB of memory while loaded
# Smaller and lighter, but under-triages more hard cases: ollama pull medgemma2 && export REFERRAL_MODEL=medgemma2

# Verify endpoint
referral-triage health

# Process a single referral
referral-triage process tests/fixtures/synthetic_referral_p1.pdf --keep-source

# Start the continuous folder watcher
referral-triage watch

# Run the opt-in live smoke tests (real pipeline on four fixtures)
REFERRAL_LIVE_TESTS=1 pytest tests/test_live_smoke.py

# Run the 20-case clinical evaluation benchmark against live Ollama
python tests/run_evaluation.py --mode live

# Run the harder 21-case live benchmark (long, ambiguous, conflicting, injection, scanned)
python tests/run_hard_evaluation.py
python tests/run_hard_evaluation.py --set held-out   # 30 cases written without sight of the safety rules
```

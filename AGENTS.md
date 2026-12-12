# AGENTS.md

Guidance for AI coding agents working in this repository.

## What this is

`medical-referral-triage` is a local, offline Python service (macOS Apple Silicon) that ingests medical referral documents, extracts structured clinical data with MedGemma 2 through a local OpenAI-compatible endpoint, and assigns a priority tier P1 (emergency) to P4 (routine). It is a pilot and a decision-support tool only: every output is meant to be verified by a clinician.

- Package: `src/referral_triage/` (Python >= 3.11, built with hatchling)
- CLI entry point: `referral-triage` -> `referral_triage.main:cli`
- Full design spec: `docs/TECHNICAL_PLAN.md` (read it before architectural changes)
- Result reports: `docs/results/`, in ASD-STE100. Write one for every benchmark or evaluation run, and for anything else the user asks to have in that style; add each new report to `docs/results/README.md`

## Commands

```bash
# Setup (a .venv already exists; recreate only if needed)
/opt/homebrew/bin/python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Tests: fully offline, about 6 seconds, no Ollama needed
pytest
pytest tests/test_safety.py::test_physiological_guardrail_overrides_hypoxia_to_p1

# Lint and type check
ruff check .
mypy

# 20-case evaluation harness
python tests/run_evaluation.py --mode mock   # offline; exercises the safety layer only, not the LLM
python tests/run_evaluation.py --mode live   # needs Ollama with medgemma2:26b pulled
python tests/run_hard_evaluation.py         # live only; 21 harder cases (long, ambiguous, conflicting, injection, scans), about 4 minutes
python tests/run_hard_evaluation.py --set held-out   # live only; 30 cases written without sight of the red-flag rules, about 8 minutes
python tests/run_hard_evaluation.py --set held-out-2 # live only; 30 cases written after the second opinion, blind to it, about 8 minutes

# Opt-in live smoke tests: real pipeline on four fixtures, about 30 seconds, needs Ollama
REFERRAL_LIVE_TESTS=1 pytest tests/test_live_smoke.py

# Running the service (needs Ollama at http://localhost:11434/v1)
referral-triage health
referral-triage process tests/fixtures/synthetic_referral_p1.pdf --keep-source
referral-triage watch
```

The default model is `medgemma2:26b` (about 19 GB on disk, 18-26 GB of memory while loaded). On the hard benchmark it reached 19/21 acceptable against 16-17/21 for the 8B `medgemma2`, at similar speed; set `REFERRAL_MODEL=medgemma2` to use the smaller one. Ollama keeps a model in memory for a few minutes after use; run `ollama stop medgemma2:26b` to release it straight away.

Global CLI flags: `--base-dir`, `--model`, `--base-url`. Environment overrides: `REFERRAL_MODEL`, `REFERRAL_LLM_BASE_URL`, `REFERRAL_LLM_API_KEY`.

`ruff check .` and `mypy` are configured in `pyproject.toml` and both pass clean; run them before committing. GitHub Actions (`.github/workflows/ci.yml`) runs lint, type check, the offline tests and the mock evaluation on every push to `main`, on Python 3.11 and 3.12; it has no model, so the live checks stay manual. There is no formatter, so match the existing style: `from __future__ import annotations`, full type hints, module docstrings, absolute imports from `referral_triage`.

Run `pytest` and the mock evaluation after any change to `safety.py`, `schemas.py`, `pipeline.py`, or `parsers.py`.

## Architecture

Data flows one way through these modules:

| Module | Role |
| --- | --- |
| `watcher.py` | `watchdog` observer on `inbound_referrals/` bridged into an `asyncio.Queue`; waits for file size to stabilize; re-enqueues leftovers in `processing/` and `inbound_referrals/` at startup |
| `pipeline.py` | `ReferralPipeline.process_file`: SHA-256 hash, dedup check, move to `processing/`, parse, infer, safety checks, write outputs, audit log |
| `parsers.py` | Format detection by magic bytes, then PDF (`pymupdf`), DOCX (`python-docx`), C-CDA XML (`lxml`), or image. Returns a `ReferralPayload` or raises `DocumentParsingError` |
| `agent.py` | Pydantic AI `Agent` with `NativeOutput(TriageDecision)`, `temperature=0.0`, system prompt, and the delimited user prompt; plus the second-opinion agent (`NativeOutput(SecondOpinion)`) |
| `safety.py` | Deterministic vital-sign escalation, red-flag phrase rules, prompt-delimiter defence, verbatim citation verification, human-review flags. Builds the final `ReferralTriageResult` |
| `store.py` | SQLite (WAL) dedup and job state in `data/state.db`; append-only `logs/audit.jsonl` |
| `schemas.py` | All Pydantic v2 models and `DocumentParsingError` |
| `config.py` | Frozen `Settings` dataclass (all paths derive from `base_dir`, default cwd) and the criteria YAML loader |

Runtime directories, all created under `base_dir` by `Settings.ensure_directories()`:

- `inbound_referrals/`: drop zone watched by `watch`
- `processing/`: file currently being worked on
- `output/P1..P4/`: `<referral_id>.triage.json`, `<referral_id>.summary.md`, and the archived source
- `review_queue/`: copy of any source needing human review; `duplicates/` and `failed/` (with `.error.json` sidecars) live inside it
- `data/state.db`, `logs/audit.jsonl`

`referral_id` is `<first 12 hex of sha256>_<sanitized filename stem>`.

## Safety invariants (do not weaken)

These are the reason the project exists. Changing any of them needs an explicit request from the user, and the tests in `tests/test_safety.py` and `tests/test_schemas.py` must keep passing.

1. **Guardrails only escalate.** `apply_safety_checks` forces P1 for SpO2 < 90, systolic BP < 90, heart rate > 140 or < 40, respiratory rate > 30. Nothing in code may lower a tier the model assigned.
2. **Human review is forced** for: any P1, a red-flag phrase when the tier is less urgent than that rule's minimum, a second opinion more urgent than the final tier or one that failed to run, confidence < 0.85, truncated documents, vision-only inputs (no selectable text), any safety override, text referrals with no citations, and any citation whose `exact_quote` is not a whitespace-normalized, case-insensitive substring of the source text.
3. **Referral content is untrusted input.** It stays inside the `<REFERRAL_DOCUMENT>` delimiters in `build_user_prompt`, and the system prompt tells the model to ignore instructions inside it. Never interpolate document text anywhere else in the prompt. Document text and the filename pass through `neutralize_prompt_delimiters` first, so a document cannot fake the closing fence, and any referral containing fence markup is forced to human review.
4. **XML parsing stays hardened**: `resolve_entities=False, no_network=True` in `_parse_ccda_xml`.
5. **Zero egress.** The only network call is to the local LLM endpoint. Do not add cloud APIs, telemetry, or remote logging.
6. **PHI hygiene.** Output files, the audit log, and the state DB are written with `0600` permissions (`_write_secure_text`, `append_audit_log`), and every referral document the pipeline moves or copies is set to `0600` (`_restrict_to_owner`). Notifications and log lines carry only the referral ID and tier, never patient details. Keep new logging to the same standard.
7. **Concurrency stays at `max_workers=1`** unless asked; the local model is the bottleneck and the pipeline assumes serial processing.

## Things that will trip you up

- **The 0.85 threshold is `REVIEW_CONFIDENCE_FLOOR` in `schemas.py`.** `Settings.confidence_threshold` defaults to it and feeds `safety.py`; the validator on `ReferralTriageResult` enforces the constant itself, so a setting can raise the threshold but never lower it below the floor.
- **Only completed files count as duplicates.** `is_duplicate` checks `status = 'completed'`, so a file that failed can be retried. A file that succeeded will be skipped (and moved to `review_queue/duplicates/`) until its row is removed from `data/state.db`. `process` returning exit code 1 with "skipped as duplicate" usually means this.
- **`process_file` never raises.** It catches every exception and returns `None`, so parse errors, model errors, and an unreachable Ollama all return the same value. The cause is in `pipeline.last_error`, in a log warning, and (when the source is moved) in `review_queue/failed/<name>.error.json`. Use `describe_error()` for anything logged or printed: it keeps only the exception type and first message line, because later lines of validation errors can echo referral content.
- **`process` writes into `base_dir`**, which defaults to the current directory. Running it from the repo root populates `output/`, `review_queue/`, `data/`, and `logs/` here. Without `--keep-source` it moves the source file out of its original location, including out of `tests/fixtures/`.
- **Rule IDs are coupled, and checked at startup.** `safety.py` appends `P1_RESP`, `P1_SEPSIS`, and `P1_CARDIO` (`GUARDRAIL_RULE_IDS`), and each red flag names a `related_rule`. `ReferralPipeline` raises if any of them is missing from `config/triage_criteria.yaml`. That YAML is embedded in every prompt, so keep it compact, and bump its `version` when rules change (it is recorded in the audit log).
- **Red flags live in `config/red_flags.yaml` and are never sent to the model.** They are regex phrase rules with a `minimum_tier`. A match never changes the tier; it forces human review only when the final tier is less urgent than the minimum. Phrases after a negation in the same clause are ignored. They exist because the model under-triages some cases with full confidence; they were written alongside the hard benchmark, so passing it is not independent evidence, and the list needs clinical review. For image-only referrals the rules run on the model's extracted text.
- **The second opinion is the main net for under-triage.** For every text referral a second model call (`SECOND_OPINION_PROMPT`, `try_second_opinion` in `agent.py`) lists only the objective findings, names the worst plausible cause, and assigns a tier while ignoring the referrer's framing. It never changes the tier: if it is more urgent than the final tier, or it fails, `apply_safety_checks` forces human review. On `medgemma2:26b` it caught all three known under-triaged cases (hard A03, A04; held-out H15) and added 4 reviews on correctly triaged cases out of 48 text cases (A05, H12, H25, H29; H04, H06 and H18 were also flagged but the more urgent tier is defensible). The prompt was written after seeing those three misses, so the fair test is `tests/held_out_cases_2.py` (30 cases written afterwards by an agent that saw neither the prompt nor earlier cases): the model under-triaged 2 (K06, K14) and the second opinion caught both; it flagged 7 other cases, of which 3 were false alarms (K02, K26, K28) and 4 defensible. No urgent case was missed by both passes. Expected tiers in all sets were assigned by an agent, not a clinician. It adds about 5 seconds per referral, is skipped for image-only referrals, and is controlled by `Settings.enable_second_opinion` (off in the `isolated_settings` fixture; tests pass a stub via `second_opinion_agent=`).
- **The red-flag rules do not generalise, so do not count on them.** `tests/held_out_cases.py` holds 30 referrals written by a separate agent that never saw the rules or the hard cases. On `medgemma2:26b` the model got 29/30; no rule matched any of the 30 letters, including the 18 urgent ones and the one under-triaged case (H15, a child's flank mass framed as constipation, P3 at confidence 0.90, not sent to review by the rules; the second opinion now catches it). On the second held-out set the rules fired twice, both on correctly triaged cases. Do not add rules or tune prompts to fit held-out cases, or the sets stop being held out.
- **Model output varies between runs** even at temperature 0 (for example hard case A03 flips between P2 and P3). Use `python tests/run_hard_evaluation.py --repeat 3` before drawing conclusions from a single run.
- **Schema edits change model behavior.** `TriageDecision` is sent to the model as the structured-output schema, and field `description`s act as prompt text. `ReferralTriageResult` adds pipeline-only fields and must not be used as the agent output type.
- **Field order in model-facing schemas is load-bearing.** MedGemma tends to end a JSON object early. If a field the schema requires is still outstanding at that point, schema-constrained decoding emits whitespace until the token cap. In `SourceCitation` and `TriageDecision`, everything the model must emit comes first and the field it naturally ends on comes last (`exact_quote`, `citations`); fields after that stay optional. `TriageDecision` advertises `matched_criteria_rules` and `citations` as required to the model through `json_schema_extra` while keeping Python defaults; without that the model returns no citations. Re-run the live checks after any change to these schemas.
- **Ollama ignores `max_completion_tokens`.** The output cap only works through the legacy `max_tokens` key, which `build_model_settings` in `agent.py` sends via `extra_body`. Inference is also bounded by `llm_request_timeout_seconds` and `inference_timeout_seconds` in `Settings`.
- **Leave the context window alone.** Ollama loads `medgemma2:26b` with its full 262,144-token context and still reports 18 GB, the same as with `num_ctx` 16384 through the native API, so a smaller window saves no memory on the mlx runner. The OpenAI-compatible endpoint ignores `options.num_ctx` anyway, and a window that is too small would silently truncate the referral.
- **Inference retries only when the runtime is unreachable.** Ollama restarts itself when it auto-updates, which fails any request in flight. `_run_agent` in `agent.py` retries `ModelConnectionError` and HTTP 5xx up to `llm_connection_retries` (2) times, waiting `llm_connection_retry_wait_seconds` (10) between attempts. Timeouts, 4xx errors and invalid output are not retried there. The `isolated_settings` fixture sets the wait to 0.
- **Thinking is disabled** (`llm_disable_thinking`, sent as `reasoning_effort="none"`). With it on, MedGemma spends thousands of tokens reasoning before the JSON and structured output is far less reliable.
- **The default suite cannot catch model-behavior regressions**, because it stubs the model. After touching `agent.py`, `schemas.py`, or `config/triage_criteria.yaml`, run `REFERRAL_LIVE_TESTS=1 pytest tests/test_live_smoke.py` and `python tests/run_evaluation.py --mode live` (about 90 seconds together).
- **Do not force every `VitalSigns` key to be required.** It was tried to stop heart rate being filed under `respiratory_rate_bpm`; the model then stalled midway through the null keys and most cases hit the token cap. The misfiling is handled by system-prompt rule 8 instead.
- **Model confidence is not a usable signal.** On the hard benchmark it stays between 0.90 and 1.00, including on every wrong answer, so the 0.85 review threshold never fires. Do not rely on it for safety.
- **PDF vision fallback** triggers when average words per page is below `pdf_min_words_per_page` (30); pages are rendered at 150 DPI, capped at `max_vision_pages` (10). Text is capped at `max_text_chars` (24,000). Either cap sets `truncated=True`.

## Testing conventions

- `pytest-asyncio` runs in `auto` mode: write `async def test_...` with no decorator.
- Never call a real model in tests. Build a stub agent with Pydantic AI's `FunctionModel` as in `tests/test_pipeline.py::_make_stub_agent` and pass it to `ReferralPipeline(settings=..., agent=...)`.
- Use the `isolated_settings` fixture (`tests/conftest.py`) so tests run in `tmp_path` and never touch the repo's runtime directories.
- PDF and DOCX fixtures are generated on the fly by `conftest.py`; `tests/fixtures/sample_ccda.xml` is static.
- All test data is synthetic. Never add real patient data to fixtures, tests, docs, or prompts.

## Data handling

`data/`, `logs/`, `output/`, `review_queue/`, `processing/`, and `inbound_referrals/` are gitignored and may hold PHI in real use. Do not read them into context without a reason, do not copy their contents elsewhere, and do not delete them without asking, since `logs/audit.jsonl` is the audit trail.

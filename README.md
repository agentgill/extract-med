# Local Medical Referral Triage (proof of concept)

A research prototype that reads a medical referral letter on your own computer, pulls out the clinical details, and suggests a priority from P1 (emergency) to P4 (routine) for a clinician to check. It runs fully offline with Google's [MedGemma](https://developers.google.com/health-ai-developer-foundations/medgemma) 2 model through Ollama. No referral content leaves the machine.

> **This is not a medical device and must not be used for patient care.**
> It is a proof of concept. It has only been tested on synthetic (invented) referral letters, the "correct" priorities in those tests were assigned by software and have not been validated by a clinician, and the model gives a priority that is too low for roughly 1 referral in 16. Every output is a suggestion that a qualified clinician must verify.

- **Clinicians and medical reviewers:** start with the [Clinician guide](docs/CLINICIAN_GUIDE.md).
- **Engineers:** start with [Quick start](#quick-start) and the [pipeline diagram](docs/diagram/pipeline.md).

## What it does

1. A referral (PDF, Word document, C-CDA XML or a scanned image) is dropped into a folder.
2. The model reads it, extracts the clinical details, assigns a priority tier and quotes the sentences it relied on.
3. The model reads it a second time, looking only at the objective findings and ignoring the referrer's tone, and gives a second tier.
4. Fixed rules, not the model, then check the result: dangerous vital signs raise the tier to P1, every quote must appear word for word in the letter, and any disagreement or doubt sends the referral to a human review queue.
5. A one-page summary and a machine-readable result are written to a folder for that tier.
6. A reviewer worklist page, `io/output/worklist.html`, lists every processed referral with the most worrying first.

| Tier | Meaning | Target |
| --- | --- | --- |
| P1 | Emergency, immediate intervention | Same day |
| P2 | Urgent outpatient review, including suspected cancer | 24 to 72 hours |
| P3 | Semi-urgent outpatient review | 2 to 4 weeks |
| P4 | Routine | Standard queue |

The tier definitions are in [`config/triage_criteria.yaml`](config/triage_criteria.yaml) and can be edited. They are a general outpatient set; a clinic can supply its own file with `--criteria PATH` or the `REFERRAL_CRITERIA` environment variable. The criteria have a large effect on the tiers, so a specialty clinic should not rely on the general file.

## What a summary looks like

This is the top of the summary for a synthetic referral: a 4-year-old with a firm swelling in one flank, sent as constipation. The model's first pass gave P3. The second opinion disagreed, so the summary leads with that.

```text
# Referral Triage Summary

- Review Priority: P2 (second opinion is more urgent than the assigned tier;
  most serious plausible cause: Renal malignancy (e.g., Wilms tumor))
- Assigned Tier: P3
- Second Opinion Tier: P2
- Requires Human Review: YES

## Source Citations
1. [VERIFIED] Physical Examination: "I can feel a firm, smooth swelling filling
   the left flank, about the size of an orange; ..."
2. [VERIFIED] Urine Dipstick: "Urine dipstick today: blood 2+, protein trace, ..."
```

## How well it works

All figures are for the `medgemma2:26b` model on 81 synthetic referrals, each run three times. Full reports are in [`docs/results/`](docs/results/README.md).

| Case set | Cases | Tier acceptable | Tier too low | Too-low cases sent to human review |
| --- | --- | --- | --- | --- |
| Hard cases | 21 | 19 | 2 | all, on every run |
| Held-out set 1 | 30 | 29 | 1 | all, on every run |
| Held-out set 2 | 30 | 26 to 28 | 0 to 2 | all, on every run |

- **Every quote was verified** against the source letter in all 243 results.
- **Results were stable:** 77 of 81 cases gave identical tiers on all three runs.
- **The second opinion is what catches the misses.** In each case the model had accepted a referrer's reassuring explanation; the second read, which ignores the framing, did not.
- **It over-flags.** Between 43% and 71% of referrals were sent to human review, depending on the case set.

### Known limitations

- **Synthetic data only.** Real referrals are messier: handwriting, missing pages, several problems in one letter.
- **No clinical validation.** The expected tiers were written by software agents. [Review sheets](docs/clinical_review/README.md) are provided so a clinician can check them.
- **Small numbers.** Five too-low results in 81 cases is not enough to estimate how often a miss would go unflagged.
- **The model's stated confidence is meaningless.** It stays between 0.85 and 1.00 even on wrong answers.
- **The phrase-based red-flag rules do not generalise.** They caught nothing on letters they were not written against.
- **Extraction has gaps.** Medications or patient sex are sometimes missed. Empty fields are shown as "not extracted", never as "none".
- **One platform.** Tested on macOS with Apple Silicon only.

## Quick start

Requirements: macOS on Apple Silicon, Python 3.11 or later, and [Ollama](https://ollama.com). The default model needs about 19 GB of disk and 18 to 26 GB of memory while loaded; development was done on a machine with 48 GB.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Offline checks: no model needed, a few seconds
pytest
python tests/run_evaluation.py --mode mock
```

To run against the model:

```bash
ollama pull medgemma2:26b
# Smaller alternative (about 8 GB), which gives too-low tiers more often:
#   ollama pull medgemma2 && export REFERRAL_MODEL=medgemma2

referral-triage health
referral-triage process tests/fixtures/synthetic_referral_p1.pdf --keep-source
referral-triage watch          # watches io/inbound_referrals/ until stopped
referral-triage worklist --open   # rebuild and open the reviewer worklist page
```

`process` and `watch` write into the current directory: `io/output/P1..P4/`, `io/review_queue/`, `data/audit.jsonl` and `data/state.db`. Use `--base-dir` to put them elsewhere. Use `--criteria my_clinic.yaml` to triage against a different criteria file, and `--red-flags` to replace or empty the red-flag rules ([`config/examples/`](config/examples/) has an example cardiology criteria file and an empty red-flag file). A criteria file must keep the rule IDs the safety checks refer to, and the program says which are missing if it does not. Ollama keeps the model in memory for a few minutes; `ollama stop medgemma2:26b` releases it.

Use of MedGemma is subject to the [Health AI Developer Foundations terms of use](https://developers.google.com/health-ai-developer-foundations/terms), which you must accept separately. This repository does not include the model.

## Tests and benchmarks

```bash
ruff check . && mypy                                   # lint and type check
pytest                                                 # offline unit tests
REFERRAL_LIVE_TESTS=1 pytest tests/test_live_smoke.py  # real pipeline on four fixtures, about 40 seconds
python tests/run_evaluation.py --mode live             # 20 simple cases
python tests/run_hard_evaluation.py                    # 21 hard cases: long, ambiguous, conflicting, prompt injection, scans
python tests/run_hard_evaluation.py --set held-out     # 30 cases written without sight of the safety rules
python tests/run_hard_evaluation.py --set held-out-2   # 30 cases written without sight of the second opinion
```

Add `--repeat 3` to check run-to-run stability and `--json-out FILE` to save per-case results. The offline checks run in CI on every push; the benchmarks need a local model and are run by hand.

## How it is built

| Module | Role |
| --- | --- |
| `watcher.py` | Watches the inbound folder and queues files once they have finished copying |
| `pipeline.py` | Hashing, duplicate detection, orchestration, output files, audit log |
| `parsers.py` | PDF, DOCX, C-CDA XML and image parsing, with hardened XML handling |
| `agent.py` | The two model calls (first pass and second opinion) through Pydantic AI |
| `safety.py` | Deterministic checks: vital-sign guardrails, citation verification, human-review rules |
| `store.py` | SQLite job state and the append-only audit log |
| `worklist.py` | The static reviewer worklist page |
| `schemas.py`, `config.py` | Data models and settings |

Design choices that matter:

- **Rules can only raise urgency.** Nothing in code lowers a tier the model assigned.
- **Referral text is treated as untrusted input.** It is fenced in the prompt, and attempts to fake the fence are neutralised and flagged.
- **Zero egress.** The only network call is to the local model endpoint. There is no telemetry.
- **Output files are owner-readable only** (`0600`), and log lines carry a referral ID and tier, never patient details.

More detail: [pipeline diagram](docs/diagram/pipeline.md), [`AGENTS.md`](AGENTS.md) (the most current engineering notes, written for coding agents but readable by people), and the [original technical plan](docs/TECHNICAL_PLAN.md).

## Data and privacy

Everything in this repository is synthetic. Do not add real patient data to issues, pull requests, tests or documentation. If you run the tool on real documents, the runtime folders will contain patient information and are your responsibility to protect; they are excluded from git by default.

## Contributing

Issues and pull requests are welcome. Please run `ruff check .`, `mypy` and `pytest` first, and re-run the live benchmarks after any change to the prompts, schemas or triage criteria, because the offline tests cannot detect a change in model behaviour. See [`SECURITY.md`](SECURITY.md) for reporting security problems.

## License

Apache License 2.0; see [`LICENSE`](LICENSE). The software is provided "as is", without warranty of any kind. The licence covers this code only, not the MedGemma model, which has its own terms.

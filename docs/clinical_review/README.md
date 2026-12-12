# Clinical review sheets

Every case here is synthetic. The expected tiers were assigned by the software agents that wrote the cases, not by a clinician, so the benchmark results depend on them being right.

For each case, read the referral text, then fill in **Clinician tier** (P1 to P4, using `config/triage_criteria.yaml`) and a comment if you disagree with the expected tier. Disputed cases are listed first in each sheet.

Regenerate with `python tests/build_review_sheet.py RESULTS_DIR` after a `run_hard_evaluation.py --json-out` run. Regenerating overwrites anything typed into these files.

| Sheet | Cases | Listed first |
| --- | --- | --- |
| [Hard set](hard.md) | 21 | 3 |
| [Held-out set 1](held-out.md) | 30 | 6 |
| [Held-out set 2](held-out-2.md) | 30 | 12 |

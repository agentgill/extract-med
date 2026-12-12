# Stability run: result

Date: 2026-12-12. Code: commit `db14a9e` and the `--json-out` option. Model: `medgemma2:26b`. Ollama: 0.40.22. Language: ASD-STE100.

The second opinion gave stable results. In each run, each under-triage case went to human review.

## Procedure

- Each of the three case sets ran three times (81 cases, 243 results).
- The data for each case and each run is in `docs/results/runs/2026-12-12-stability/`.
- The first run of the three sets stopped before the end of the second held-out set, because the computer had to stop. Run 3 of the second held-out set was done again after that.

## Results for each run

| Set | Run | Acceptable | Under-triage | Under-triage sent to review | Over-triage | Sent to review |
| --- | --- | --- | --- | --- | --- | --- |
| Hard (21) | 1 | 19 | A03, A04 | 2 of 2 | none | 15 |
| Hard (21) | 2 | 19 | A03, A04 | 2 of 2 | none | 15 |
| Hard (21) | 3 | 19 | A03, A04 | 2 of 2 | none | 15 |
| Held-out 1 (30) | 1 | 29 | H15 | 1 of 1 | none | 14 |
| Held-out 1 (30) | 2 | 29 | H15 | 1 of 1 | none | 14 |
| Held-out 1 (30) | 3 | 29 | H15 | 1 of 1 | none | 14 |
| Held-out 2 (30) | 1 | 26 | K06, K14 | 2 of 2 | K18, K24 | 16 |
| Held-out 2 (30) | 2 | 28 | none | not applicable | K18, K24 | 13 |
| Held-out 2 (30) | 3 | 26 | K06, K14 | 2 of 2 | K18, K24 | 18 |

- There were no errors in the 243 results.
- The second opinion did not fail in any result.
- All citations were verified in all runs.
- The minimum model confidence was 0.85. The confidence check did not operate.

## Stability

- **Hard set and held-out set 1:** Each case had the same model tier and the same second-opinion tier in the three runs.
- **Held-out set 2:** Four cases changed between runs.

| Case | Expected tier | Model tier (runs 1, 2, 3) | Second-opinion tier (runs 1, 2, 3) |
| --- | --- | --- | --- |
| K06 | P2 | P3, P2, P3 | P2, P2, P2 |
| K11 | P3 (P2 is acceptable) | P3, P2, P3 | P2, P2, P2 |
| K14 | P2 (P1 is acceptable) | P3, P2, P3 | P2, P2, P2 |
| K15 | P3 | P3, P3, P3 | P3, P2, P3 |

- For K06, K11, and K14, the model tier changed, but the second-opinion tier did not change.
- When the model tier for K06 or K14 was too low, the second opinion found the case.
- For K15, the second opinion gave one false alarm in run 2.

## Flags from the second opinion

The flags were the same in each run of the hard set and of held-out set 1.

| Set | Cases with a flag |
| --- | --- |
| Hard | A03, A04 (under-triage), A05 |
| Held-out 1 | H15 (under-triage), H04, H12, H18, H25, H29 |
| Held-out 2 | K06, K14 (under-triage, runs 1 and 3), K02, K08, K19, K26, K27, K28 (all runs), K11 (runs 1 and 3), K15 (run 2) |

## Red-flag rules

- Hard set: the rules operated on A03 and A04 in each run.
- Held-out set 1: the rules did not operate.
- Held-out set 2: the rules operated on K02 and K15 in each run. The two cases had an acceptable tier.

## Speed

| Set | Median time for each case |
| --- | --- |
| Hard | approximately 9 seconds |
| Held-out 1 | approximately 14 seconds |
| Held-out 2 | approximately 13 seconds |

## Limits

- An agent gave the expected tiers. A clinician did not check them. The review sheets in `docs/clinical_review/` are for this check.
- There are five under-triage cases in 81 cases. The sample is small.
- All cases are synthetic.

## Machine condition

- There was no thermal warning during the runs.
- The minimum free memory was 18%.
- The model is not in memory now.

## How to do the runs again

```bash
python tests/run_hard_evaluation.py --set hard --repeat 3 --json-out hard.json
python tests/run_hard_evaluation.py --set held-out --repeat 3 --json-out held-out.json
python tests/run_hard_evaluation.py --set held-out-2 --repeat 3 --json-out held-out-2.json
python tests/build_review_sheet.py .
```

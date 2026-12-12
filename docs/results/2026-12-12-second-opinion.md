# Second opinion: result

Date: 2026-12-12. Commit: `925dd24`. Model: `medgemma2:26b`. Language: ASD-STE100.

The second opinion is complete. It sends the three known under-triage cases to human review.

## Function

- The model reads each text referral a second time.
- It makes a list of the objective findings only.
- It gives the most serious possible cause.
- It gives a tier. It ignores the tone of the referrer and the requested urgency.
- It does not change the tier.
- If the second tier is more urgent than the final tier, the referral goes to human review.
- If the second opinion fails, the referral goes to human review.

## Results

| Item | Hard set (21) | Held-out set (30) |
| --- | --- | --- |
| Model tier acceptable | 19 | 29 |
| Under-triage cases | 2 (A03, A04) | 1 (H15) |
| Under-triage cases sent to review | 2 of 2 | 1 of 1 |
| Correct cases with a flag from the second opinion | 1 | 6 |

- **Review load:** The second opinion put a flag on 7 correct cases out of 48 text cases.
  - For 3 of these cases, a clinician can defend the more urgent tier.
  - The other 4 cases are false alarms. The worst is H29: benign chest-wall pain got a P1 flag.
- **Speed:** The median time for each referral increased from approximately 10 seconds to approximately 17 seconds.
- **Checks:**
  - Offline tests: 30 passed, 4 live tests skipped.
  - `ruff` and `mypy`: no errors.
  - Live smoke tests: 4 of 4 passed.
  - Mock evaluation: 20 of 20.

## Limits

- **The evidence is not independent.** The second-opinion prompt was written after the three misses were known. The prompt is general and does not name the cases. Only a new case set is a fair test.
- **One case had an error during the run.** Ollama did an automatic update from 0.40.21 to 0.40.22 and started again. This caused a connection error on H20. The 10 long cases were done again on the new version. All 10 were correct, H20 included. The other 20 held-out cases ran before the update.
- **The red-flag rules stay in the code.** They found nothing in the held-out set. They were not changed.
- **All cases are synthetic.** An agent gave the expected tiers. A clinician did not check them.

## Machine condition

- There was no thermal warning during the runs.
- The minimum free memory was 21%. The memory became free again after each unload.

## How to do the runs again

```bash
python tests/run_hard_evaluation.py
python tests/run_hard_evaluation.py --set held-out
```

The setting is `enable_second_opinion` in `src/referral_triage/config.py`. Set it to `False` to stop the second opinion.

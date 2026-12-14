# Cardiology case set and replaceable criteria: result

Date: 2026-12-14. Commit: `f95df64`. Model: `medgemma2:26b`. Ollama: 0.40.22. Language: ASD-STE100.

The two criteria files gave almost the same quantity of acceptable tiers. The general criteria gave tiers that were too low for two cases. The example cardiology criteria gave no tiers that were too low, but gave tiers that were too high for two or three cases. No case with a tier that was too low went without human review.

## Purpose

The criteria file can now be replaced (`--criteria`), and the red-flag file can be replaced (`--red-flags`). This test shows the effect of specialty criteria on a specialty case set.

## Case set

- The set has 30 synthetic referrals to an outpatient cardiology clinic (C01 to C30). The file is `tests/cardiology_cases.py`.
- A different agent wrote the cases from general clinical knowledge.
- The agent did not see the prompts, the safety rules, the red-flag rules, the example cardiology criteria, or the other case sets.
- The agent read the general criteria file for the tier timeframes. It also saw the general trigger conditions in that file.
- The tiers are: 6 P1, 9 P2, 8 P3, 7 P4. The agent identified 15 cases as difficult.
- The agent assigned the expected tiers. A clinician did not examine them.
- No P1 or P2 letter contains a vital sign that starts a deterministic guardrail.

## Configurations

| Name | Criteria file | Red-flag file |
| --- | --- | --- |
| General | `config/triage_criteria.yaml` | `config/red_flags.yaml` |
| Cardiology | `config/examples/cardiology_criteria.yaml` | `config/examples/no_red_flags.yaml` (empty) |

A second agent wrote the example cardiology criteria from general knowledge of public guidelines. This agent read only the general criteria file. A clinician did not write or examine the example file. The agent did not make sure that the numeric thresholds agree with a source.

Each configuration ran three times (90 results for each configuration).

## Results

| Item | General | Cardiology |
| --- | --- | --- |
| Tier acceptable (runs 1, 2, 3) | 28, 29, 28 of 30 | 28, 27, 28 of 30 |
| Tier the same as the expected tier | 23, 24, 23 | 22, 23, 24 |
| Under-triage | C04 (3 runs), C05 (runs 1 and 3) | None |
| Under-triage results sent to review | 5 of 5 | Not applicable |
| Over-triage | None | C16, C19 (3 runs), C23 (run 2) |
| P1 cases given P1 | 5, 6, 5 of 6 | 6, 6, 6 of 6 |
| Cases sent to human review | 16, 16, 16 | 12, 10, 13 |
| Cases with a different tier between runs | 1 (C05) | 3 (C10, C14, C23) |
| Citations verified | 411 of 411 | 407 of 407 |
| Errors and failed second opinions | 0 | 0 |
| Model confidence | 0.80 to 1.00 | 0.90 to 1.00 |
| Median time for each case | 18.7 seconds | 18.5 seconds |

## Under-triage with the general criteria

- **C04:** Stable angina during three months. Expected: P3. Model: P4 in all runs, with confidence 1.00. Second opinion: P3. A red-flag rule (exertional chest pain) also matched. The case went to review in all runs.
- **C05:** Two blackouts without warning. The ECG text at the end of a long letter shows complete heart block. Expected: P1. Model: P2 in runs 1 and 3, P1 in run 2. Second opinion: P1 in all runs. The case went to review in all runs.

With the cardiology criteria, the model gave the expected tier for the two cases in all runs.

## Over-triage with the cardiology criteria

- **C16:** Recurrent fast heartbeat that stops with a breathing manoeuvre. Expected: P3. Model: P2 in all runs. Second opinion: P2.
- **C19:** Mitral valve leak, moderate to severe, with early symptoms. Expected: P3. Model: P2 in all runs. Second opinion: P2.
- **C23:** Blackout when the patient stands, with a clear cause. Expected: P3. Model: P4, P2, P4.

A tier that is too high is the safe direction. But these cases did not go to review, because the two passes agreed.

## Second opinion

- The second opinion was never less urgent than the acceptable tiers (180 results).
- General criteria: the second opinion was more urgent than the final tier for 7 cases in each run. Of these, 2, 1 and 2 were under-triage cases. C10 and C14 were flagged in all runs, and P1 is acceptable for them. The other 3, 4 and 3 were false alarms (C06, C19, C23 in all runs, C28 in run 2).
- Cardiology criteria: the second opinion was more urgent than the final tier for 3, 2 and 6 cases. There were no under-triage cases to find. Of these flags, 2, 0 and 3 were false alarms (C06, C23, C28).
- The second opinion changed between runs for C28 (general) and for C06 and C28 (cardiology). For C06, an athlete without symptoms, it gave P1 in one run.

## Red-flag rules and confidence

- The general red-flag rules matched two cases in each run: C04 (an under-triage case) and C06 (a case with a correct tier).
- Model confidence was below 0.90 only for C06 with the general criteria (0.85, 0.85, 0.80). The value 0.80 is below the review threshold of 0.85. This is the first result in all the benchmarks where the threshold caused a review. The tier for that case was acceptable.

## Limits

- One agent wrote the cases and assigned the tiers. A second agent wrote the cardiology criteria. No clinician examined the cases, the tiers, or the criteria.
- The author of the cases saw the general trigger conditions. This can make the cases easier for the general criteria.
- The review quantities of the two configurations are not fully equivalent, because only the general configuration uses red-flag rules. The red-flag rules do not change a tier.
- The set has 30 cases. A difference of one or two cases is not significant.

## Conclusion

- On this set, the specialty criteria did not increase the quantity of acceptable tiers.
- The specialty criteria moved the errors from tiers that were too low to tiers that were too high, and all P1 cases got P1 in all runs.
- The second opinion sent all under-triage results to review with the two configurations.
- The example cardiology criteria are not a clinical rule set. A clinic must write and approve its own criteria.

## Machine

Apple M4 Max, 48 GB. Total model time: 57 minutes. No thermal warning. Minimum free memory at the checks: 28%. The model was unloaded after the run.

## Data

- `runs/2026-12-14-cardiology/general-criteria.json`
- `runs/2026-12-14-cardiology/cardiology-criteria.json`

## Commands

```bash
python tests/run_hard_evaluation.py --set cardiology --repeat 3

REFERRAL_CRITERIA=config/examples/cardiology_criteria.yaml \
REFERRAL_RED_FLAGS=config/examples/no_red_flags.yaml \
python tests/run_hard_evaluation.py --set cardiology --repeat 3
```

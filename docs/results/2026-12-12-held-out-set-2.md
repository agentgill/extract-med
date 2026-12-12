# Second held-out set: result

Date: 2026-12-12. Commit: `23ed30b`. Model: `medgemma2:26b`. Ollama: 0.40.22. Language: ASD-STE100.

The second opinion was correct on the new set. The model gave a tier that was too low for two cases. The second opinion sent the two cases to human review.

## Case set

- The set has 30 synthetic referrals (K01 to K30). The file is `tests/held_out_cases_2.py`.
- A different agent wrote the cases after the second opinion was complete.
- The agent did not see the second-opinion prompt, the safety rules, or the earlier cases.
- The tiers are: 4 P1, 12 P2, 7 P3, 7 P4.

## Results

| Item | Result |
| --- | --- |
| Model tier acceptable | 26 of 30 |
| Under-triage by the model | 2 (K06, K14) |
| Under-triage cases sent to review | 2 of 2 (the second opinion found the two cases) |
| Over-triage by the model | 2 (K18, K24) |
| Urgent cases that the two passes did not find | 0 |
| Citations verified | 125 of 125 |
| Cases sent to human review | 17 of 30 |
| Model confidence | 0.90 to 1.00 (0.90 on the four incorrect tiers) |
| Median time for each case | 14.4 seconds |

## Under-triage cases

- **K06:** New iron-deficiency anaemia and a positive bowel test in a routine diabetes referral. The referrer planned iron tablets. Model: P3. Second opinion: P2.
- **K14:** Kidney function became worse during some months, with blood in the urine. The referrer gave ibuprofen as the cause. Model: P3. Second opinion: P2.

In the two cases, the model agreed with the benign explanation of the referrer. The earlier misses (A03, A04, H15) show the same pattern.

## Flags from the second opinion

The second opinion put a flag on 9 cases.

| Type | Cases | Quantity |
| --- | --- | --- |
| Correct flag on an under-triage case | K06, K14 | 2 |
| Flag that a clinician can defend | K08, K11, K19, K27 | 4 |
| False alarm | K02, K26, K28 | 3 |

The worst false alarm is K26. A scan showed a benign cyst, but the second opinion gave P2.

## Red-flag rules

The red-flag rules operated two times (K02, K15). The two cases had the correct tier. The rules found no under-triage case.

## Limits

- This is one run of 30 cases with two under-triage cases. The sample is small.
- An agent gave the expected tiers. A clinician did not check them. The agent said that some tiers are not certain. K18 and K24 are two of these.
- The agent received `AGENTS.md` automatically. This file gives a general description of the second opinion. The agent did not see the prompt or the text of the earlier cases.
- All cases are synthetic.

## Machine condition

- There was no thermal warning during the run.
- The minimum free memory was 20%. The free memory was 66% after the unload of the model.

## How to do the run again

```bash
python tests/run_hard_evaluation.py --set held-out-2
```

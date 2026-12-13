# Clinician guide

This guide is for physicians and other clinical reviewers. It explains what the tool does, how to read its output, where it goes wrong, and how you can help check it. No programming knowledge is needed.

> **Status:** proof of concept. It is not a medical device and has not been tested on real referrals. Treat every output as a suggestion to verify, never as a decision.

## What the tool does

It reads a referral letter and produces a one-page summary with a suggested priority, so that a clinician triaging a pile of referrals can see the likely urgent ones first and check the reasoning quickly. It does not book, reject or redirect anything.

It runs entirely on one computer. The letter is not sent to any outside service.

## The four priority tiers

| Tier | Meaning | Target | Examples from the criteria |
| --- | --- | --- | --- |
| P1 | Emergency | Same day | Suspected acute coronary syndrome, sudden focal neurological deficit, severe respiratory distress, sepsis with compromise |
| P2 | Urgent | 24 to 72 hours | Suspected cancer meeting fast-track criteria, severe uncontrolled pain, deterioration over days to weeks |
| P3 | Semi-urgent | 2 to 4 weeks | Moderate symptoms with functional impairment, a chronic condition not responding to first-line treatment |
| P4 | Routine | Standard queue | Stable long-standing symptoms, second opinions, routine reviews |

These are deliberately simple, general criteria written for the prototype. They are not a clinical guideline and would need replacing with your service's own criteria.

## How a referral is processed

1. **First read.** The model extracts the history, examination findings, vital signs and results, assigns a tier, and quotes the sentences it relied on.
2. **Second opinion.** The model reads the letter again with different instructions: list only the objective findings, name the most serious condition they could represent, and assign a tier, ignoring what the referrer thinks is going on or how urgently they asked for it.
3. **Fixed safety rules.** These are ordinary program rules, not the model:
   - Oxygen saturation below 90%, systolic blood pressure below 90, heart rate above 140 or below 40, or respiratory rate above 30 always gives P1.
   - Every quote is checked word for word against the letter. A quote that does not appear in the letter is marked unverified.
   - The rules can make a referral more urgent or send it for review. They can never make it less urgent.
4. **Review flag.** The referral is marked "requires human review" if any of the following is true: it is P1; the second opinion is more urgent than the first read; a quote could not be verified; the letter was a scan or was cut short; a safety rule changed the tier.

In the intended use a clinician looks at every referral. The review flag marks the ones to look at more carefully.

## Where to look: the worklist

Open `io/output/worklist.html` in a web browser. It lists every processed referral, most worrying first, and is rebuilt each time a referral is processed.

- **Order.** Referrals are sorted by review priority: the more urgent of the first read's tier and the second opinion's tier. A referral the first read called P3 but the second opinion called P2 is listed with the P2s.
- **Each row** shows the review priority, whether it is flagged for review, the presenting complaint, age and sex, and the second opinion's concern when the two reads disagree.
- **Click a row** to see why it was flagged, the model's reasoning, the second opinion's findings, the quotes from the letter, and links to the full summary and the referral document.
- **It does not record your decision.** There is no sign-off yet; the page is for reading only.

The page is a plain file on the same computer. It loads nothing from the internet.

## How to read a summary

| Section | What it tells you | How much to trust it |
| --- | --- | --- |
| Review Priority | The more urgent of the two tiers. If the two reads disagree, it says so and names the concern. | Start here. A disagreement means the model may have been swayed by the letter's tone. |
| Assigned Tier | The first read's tier, after the safety rules. | Too low in roughly 1 referral in 16 during testing. |
| Second Opinion Tier | The tier from the findings-only read. | More cautious. It caught every too-low result in testing but raises false alarms. |
| Clinical Justification | The model's reasoning in prose. | Read it critically. It can argue well for a wrong tier. |
| Human Review Triggers | Why the referral was flagged. | Reliable: these come from fixed rules. |
| Second Opinion | The worst plausible cause and the findings it relied on. | Useful as a prompt for what to rule out. |
| Extracted Clinical Summary | Age, complaint, history, medications, results. | Incomplete at times. "Not extracted" means the model did not record it, not that the letter says there is none. |
| Vital Signs | Values the model found. | Check against the letter. Values are not interpreted for age. |
| Source Citations | Exact quotes from the letter, each marked VERIFIED or UNVERIFIED. | The most trustworthy part: a verified quote is definitely in the letter. |
| Model Self-Report | The model's stated confidence. | Ignore it. It is high even when the tier is wrong. |

The quickest check is usually: read the Review Priority line, then the verified quotes, then decide whether the quotes support the tier.

## Where it goes wrong

Every too-low result seen in testing had the same shape: the letter described a serious finding, but the referrer gave a benign explanation or asked for a routine appointment, and the model went along with it. Examples from the synthetic test letters:

- A child with a fixed flank mass, blood on urine dipstick and raised blood pressure, referred as constipation.
- New iron-deficiency anaemia with a positive bowel screening test, mentioned inside a routine diabetes referral.
- Kidney function worsening over months with haematuria, attributed to ibuprofen.
- New exertional chest pain in a patient who was pain free with a normal ECG at the time of referral.
- Sciatica with new urinary urgency but no retention.

In each case the second opinion gave the more urgent tier, and the referral was flagged for review.

Other weaknesses:

- **False alarms.** The second opinion sometimes flags benign conditions, for example a scan-confirmed cyst flagged as urgent, or chest-wall pain flagged as an emergency.
- **Missed details.** A medication or the patient's sex is sometimes not extracted.
- **No clinical context beyond the letter.** It knows nothing about the patient's record, local pathways or capacity.
- **Scanned letters.** These work, but quotes cannot be checked against text, so they are always flagged for review.

## How it was tested, and what that does not show

The tool was run on 81 invented referral letters, three times each. The first read gave an acceptable tier for 74 to 76 of them, and every too-low result was flagged for human review on every run. Details are in the [results reports](results/README.md).

What this does not show:

- **The expected tiers have not been checked by a clinician.** They were written by software, and several were noted as arguable.
- **The letters are invented.** They are cleaner than real referrals.
- **The numbers are small.** Five too-low results cannot tell you how often one would slip through unflagged.

## How you can help: the review sheets

The most useful contribution a clinician can make is to check the expected tiers. The [review sheets](clinical_review/README.md) list every test case with:

- the tier the case author expected, and any other tier they considered defensible;
- what the tool said on each of three runs;
- the author's reasoning;
- the full referral text;
- two empty fields: **Clinician tier** and **Clinician comment**.

Cases where the tool and the expected tier disagree, or where results changed between runs, are listed first in each sheet. Reviewing just those (about 20 cases) would already be valuable.

When filling them in, use the tier table above, and say so if you think the criteria themselves are the problem.

## What not to do

- Do not use the output to make or delay a clinical decision.
- Do not treat "not flagged" as "safe".
- Do not rely on the stated confidence.
- Do not put real patient information into this repository, its issues or its test files.

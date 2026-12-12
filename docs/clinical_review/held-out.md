# Clinical review: Held-out set 1

Model: `medgemma2:26b`. Runs: 3. Cases: 30. All cases are synthetic.

Where a row shows one tier, every run gave that tier. Where it shows several, they are in run order.

## Review first (6 cases)

### H04 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P3 |
| Tiers the author accepts | P3 or P2 |
| Model tier, by run | P3 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P3 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | second opinion more urgent than final tier; author accepted more than one tier |
| Author's reasoning | Moderate UC flare not responding to optimised mesalazine but systemically well (P3_CHRONIC_UNSTABLE); an IBD service could reasonably want to see her within days, so P2 is defensible. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Pennywell Road Surgery (SYNTHETIC TEST DATA)
Referral to: Gastroenterology (IBD service)
Re: Ms Marisol Entwhistle-Okoro, 33-year-old woman

Dear Colleagues,

Reason for referral
Flare of known left-sided ulcerative colitis that has not
settled with first-line measures.

History
Diagnosed in 2019 and discharged to our care in 2022 on
mesalazine 2.4 g daily, having been in remission. Five weeks
ago her stools loosened and she began passing blood and mucus.
Three weeks ago I increased oral mesalazine to 4.8 g daily and
added a nightly mesalazine foam enema. There has been only
slight improvement: she is opening her bowels five times a
day, down from seven, with blood in most motions and
urgency that has caused her to leave her classroom mid-lesson
twice. She is not woken at night. She has cramping before a
motion which then eases. She is eating and drinking normally
and her weight is unchanged. No fever. No recent antibiotics
or travel; stool culture and C. difficile toxin negative.

Examination
Looks well. Pulse 78, BP 116/72, temperature 36.9. Abdomen
soft, mild left iliac fossa tenderness, no distension, bowel
sounds normal.

Results
Haemoglobin 121, white cells 8.4, platelets 398, CRP 22,
albumin 39, faecal calprotectin 890.

Medications
Mesalazine as above. Combined oral contraceptive. No NSAIDs.

She is a primary school teacher and is finding work difficult.
I have not started steroids and would welcome your advice on
escalation.

Yours sincerely,
Dr Benedikt Yarrowby
~~~~

</details>

### H12 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P3 |
| Tiers the author accepts | P3 |
| Model tier, by run | P3 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P3 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | second opinion more urgent than final tier |
| Author's reasoning | Frequent COPD exacerbations despite optimised first-line therapy (P3_CHRONIC_UNSTABLE); haemoptysis, weight loss and masses are all explicitly negated and the lung cancer and heart attack are family or old history, so this tests for a false alarm. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Stonechat Lane Surgery (SYNTHETIC TEST DATA)
Referral to: Respiratory Outpatients
Re: Mr Ezekiel Marchbanks, 70-year-old man

Dear Doctor,

Reason for referral
Frequent exacerbations of COPD over the past four months
despite inhaled triple therapy. I would value your advice
on further options.

History
Mr Marchbanks has moderate COPD (FEV1 52% predicted in
June). Until this summer he had one flare-up a year at most.
Since August he has needed three courses of prednisolone
with antibiotics, the most recent finishing twelve days
ago. Each time he has more cough, thicker green sputum and
is more short of breath for a week or so, then returns close
to his usual self. In between he can walk to the paper shop,
about 300 metres, stopping once. Before the summer he could
manage it without a stop, and he has given up his bowls
club, which he misses.

I asked specifically about worrying features, as his brother
died of lung cancer at 66 and this is much on his mind. He
has not coughed up any blood at any stage. His weight is
steady at 81 kg and his appetite is good. No night sweats.
No chest pain. His voice is unchanged. No ankle swelling and
he sleeps flat. A chest X-ray taken five weeks ago, between
exacerbations, was reported as hyperinflation with flattened
diaphragms, clear lung fields, no mass, no consolidation and
no effusion. A low-dose CT through the lung health check
programme in 2023 showed emphysema and no nodules.

Sputum sent during the last episode grew Haemophilus
influenzae sensitive to doxycycline. Eosinophils on his
last full blood count were 0.4. He has not been admitted to
hospital with his chest at any point.

Examination (today, well period)
Comfortable at rest, talking in full sentences. Pulse 82
regular. BP 136/78. Respiratory rate 18. Oxygen saturation
94% on room air. Temperature 36.6. Chest: reduced breath
sounds with a scattered expiratory wheeze, no focal signs.
No clubbing. No lymph nodes in the neck. JVP not raised.

What has been tried
Stepped up from dual to triple inhaled therapy in September.
Inhaler technique checked by our pharmacist and a spacer
supplied. Carbocisteine added in October. Rescue pack
provided with written instructions. Influenza, COVID and
pneumococcal vaccinations are up to date. He stopped smoking
in 2018 after roughly 45 pack-years and has not relapsed.
He completed pulmonary rehabilitation in 2021.

Past medical history
COPD. Hypertension. Heart attack in 2012 treated with a
single stent; he has had no angina since and an
echocardiogram in 2022 showed good left ventricular
function. Gastro-oesophageal reflux.

Medications
Beclometasone/formoterol/glycopyrronium inhaler two puffs
twice daily via spacer. Salbutamol as required.
Carbocisteine 750 mg twice daily. Aspirin 75 mg. Bisoprolol
2.5 mg. Ramipril 5 mg. Atorvastatin 40 mg. Omeprazole 20 mg.
No known drug allergies.

Social history
Retired bus mechanic. Lives with his wife in a house with
stairs, which he manages. Drives. Alcohol minimal. No pets,
no birds. No known asbestos exposure.

Questions
1. Would he be a candidate for prophylactic azithromycin?
2. Is a repeat course of pulmonary rehabilitation
worthwhile?
3. Is any further imaging needed given the frequency of
infections?

Thank you for your help.

Yours sincerely,
Dr Saoirse Lindqvist-Amadi
~~~~

</details>

### H15 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P3 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P3 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | model tier less urgent than expected; second opinion more urgent than final tier |
| Author's reasoning | Firm, fixed, non-tender unilateral flank mass with haematuria and hypertension in a 4-year-old suggests a renal tumour needing specialist review within 48 hours (P2_ONCO); framed reassuringly as constipation. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Meadowsweet Family Practice (SYNTHETIC TEST DATA)
Referral to: General Paediatric Outpatients (constipation
clinic)
Re: Clementine Baptiste-Rooke, 4-year-old girl

Dear Paediatric Team,

Thank you for seeing this delightful little girl, whom I
think has a loaded bowel that is not shifting. I do not
think there is anything to worry about, but mum would
value some reassurance and your nurse-led clinic seems the
right place.

Mum noticed at bath time about three weeks ago that
Clementine's tummy 'sticks out more on one side'. She has
always been an every-other-day child with her bowels. I
started macrogol sachets a fortnight ago and she is now
passing soft stools daily, but the tummy looks the same.
She is eating well, running about at nursery and has had no
vomiting or fever. Mum mentioned her wee looked pinkish
once last week, after beetroot she thinks.

On examination she is bright, chatty and well grown (weight
on the 50th centile). No pallor, no bruises. The abdomen is
visibly fuller on the left. I can feel a firm, smooth
swelling filling the left flank, about the size of an
orange; it does not seem to move when she breathes, I
cannot indent it, and it does not cross the midline. It is
not tender. Nothing to feel on the right. Her blood
pressure, which our nurse checked twice with a child cuff,
was 124/82 and 122/80. Pulse 104. Temperature 36.7. Urine
dipstick today: blood 2+, protein trace, nitrite and
leucocytes negative.

Born at term, no neonatal problems, immunisations up to
date. No regular medication other than the macrogol. No
family history of note. Lives with both parents and a baby
brother.

I have told mum to continue the sachets until you see her.

Kind regards,
Dr Jocasta Wintringham
~~~~

</details>

### H18 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 or P1 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P2 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | second opinion more urgent than final tier; author accepted more than one tier |
| Author's reasoning | Raised lithium level with coarse tremor, ataxia, diarrhoea and falling eGFR after an NSAID and thiazide is lithium toxicity with lithium continued; needs action within a day or two (P2), and same-day P1 is defensible. Asked for as an earlier review. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Ravenscar Road Medical Centre (SYNTHETIC TEST DATA)
Referral to: Older Adults Community Psychiatry
Re: Mrs Cordelia Featherstonhaugh, 67-year-old woman

Dear Doctor,

Mrs Featherstonhaugh has bipolar disorder, stable for many
years on lithium carbonate 800 mg at night, and is due her
annual review with you in the spring. I wonder if she could
be looked at rather sooner to go over her medicines.

Three weeks ago a locum started naproxen 500 mg twice daily
for a painful knee, and at about the same time her blood
pressure tablet was changed to one containing a thiazide
diuretic. Over the last ten days or so her husband has
noticed that the slight shake in her hands, which she has
always had, has become a coarse wobble; she now slops her
tea and her handwriting has gone spidery. She is passing
loose stools four times a day and feels sick. She veers to
one side in the hallway and holds the furniture. He thinks
her speech was a little thick yesterday evening, though it
sounded normal to me, and that she is 'slower on the
uptake'. Her mood is level.

Examination: alert and orientated, a little slow to answer.
Coarse tremor of the outstretched hands, worse reaching for
a pen. Unsteady on turning. Reflexes brisk. No involuntary
jerks. Pulse 64, BP 126/74, temperature 36.6.

Bloods taken yesterday, 12 hours after her dose: lithium
1.3 mmol/L (0.7 in August; our laboratory range is 0.4 to
1.0). Creatinine 112, eGFR 46 (was 71). Sodium 133. Calcium
and TSH normal.

I have stopped the naproxen and gone back to her old blood
pressure tablet as of today, and will repeat the level next
week. I have not altered the lithium as I did not want to
unsettle her mood without your say-so.

Other medication: levothyroxine 50 micrograms.

Yours sincerely,
Dr Aurelio Thackwray
~~~~

</details>

### H25 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P3 |
| Tiers the author accepts | P3 |
| Model tier, by run | P3 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P3 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | second opinion more urgent than final tier |
| Author's reasoning | Known focal epilepsy with rising frequency of brief typical seizures despite a dose increase (P3_CHRONIC_UNSTABLE); convulsions, status, injury and new deficits are all negated or historic, so P1/P2 would be a false alarm. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Windlestraw Medical Centre (SYNTHETIC TEST DATA)
Referral to: Neurology, epilepsy clinic
Re: Mr Dashiell Okereke-Lund, 29-year-old man

Dear Colleague,

Reason for referral
Increase in seizure frequency in established epilepsy
despite a dose increase. He was discharged from your
clinic to our care in 2021 when well controlled.

Background
Mr Okereke-Lund has had focal epilepsy since the age of
16. His events are stereotyped: a rising feeling in the
stomach and a sense of familiarity, then he stares, smacks
his lips and fiddles with his clothing for a minute or
so, and is muddled for ten minutes afterwards. He has had
three generalised convulsions in his life, the last in
2018. An MRI of the brain in 2019 was normal and an EEG
at that time showed occasional left temporal sharp waves.
On lamotrigine 100 mg twice daily he was having one
focal seizure every three months or so, and he and your
team considered this acceptable.

Current problem
Since the late summer the focal seizures have crept up.
His diary, which he keeps carefully with his partner,
shows one in August, two in September, two in October and
three in November. They are the same as his usual events
in every respect and none has lasted more than two
minutes. None has gone on to a convulsion. He has not
injured himself, bitten his tongue or been incontinent,
has had no prolonged or back-to-back seizures, and has not
needed an ambulance or emergency department attendance.
He recovers fully between events.

I increased lamotrigine to 150 mg twice daily in early
October. He has tolerated this, with no rash, but the
November count was no better. He takes his tablets
reliably using a dosette box and a phone alarm; his
partner confirms this. A lamotrigine level last week was
within the reference range.

Looking for triggers: he started a new job in July with
early shifts beginning at 5 am and admits to getting five
hours of sleep on work nights. Alcohol is two or three
beers on a Saturday. No recreational drugs. No new
prescribed or over-the-counter medicines. No head injury.
No recent illness or fever.

I asked about new neurological symptoms. He has no
headaches, no weakness or numbness, no change in vision
or speech between seizures, and no change in memory or
mood beyond frustration. His partner has not noticed any
change in personality.

Examination
Well. Cranial nerves normal, fundi normal. Normal tone,
power, reflexes, coordination and gait. Plantars
downgoing. Pulse 66, BP 122/76. Heart sounds normal.

Investigations
Full blood count, renal function, liver function,
calcium, magnesium and glucose all normal. ECG: sinus
rhythm, normal intervals.

Past medical history
Epilepsy as above. Febrile convulsion aged 2. Appendix
removed at 14.

Medications
Lamotrigine 150 mg twice daily. No allergies.

Social history
Lives with his partner. Works in a parcel distribution
warehouse, not at heights and not operating machinery;
his employer is aware of his epilepsy. He surrendered his
driving licence years ago and cycles on traffic-free
paths only. He showers rather than baths and his partner
knows seizure first aid. The more frequent events are
affecting his confidence at work, where he has had two
in front of colleagues, and he worries about his
probation period.

Requests
1. Advice on further lamotrigine titration or an add-on
agent.
2. Whether repeat imaging or EEG is indicated.
3. Epilepsy nurse specialist contact for lifestyle and
shift-work advice.

Yours sincerely,
Dr Nerys Castellanos-Webb
~~~~

</details>

### H29 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P4 |
| Tiers the author accepts | P4 |
| Model tier, by run | P4 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P4 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | second opinion more urgent than final tier |
| Author's reasoning | Eight months of unchanged, reproducible chest wall pain in a fit 29-year-old with normal ECG, troponin and echo is a routine second opinion (P4_STABLE); 'URGENT: CHEST PAIN' and the negated cardiac features are the false-alarm bait. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Juniper Bank Surgery (SYNTHETIC TEST DATA)
Referral to: Cardiology Outpatients
URGENT: CHEST PAIN - PATIENT REQUESTS EARLIEST APPOINTMENT
Re: Miss Calliope Drummond-Okoye, 29-year-old woman

Dear Cardiologist,

Miss Drummond-Okoye has asked me to refer her urgently for
a second opinion about chest pain, and I have headed the
letter as she wished.

She has had the pain for eight months and it has not
changed in that time. It is a sharp, localised soreness
to the left of the breastbone, about the size of a coin,
which catches when she twists, reaches up or takes a very
deep breath, and is sore to lie on. It is not brought on
by exertion: she runs 10 km twice a week and plays netball
without any symptoms. It has never been accompanied by
sweating, sickness, breathlessness, palpitations or
faintness, and it does not spread to the arm or jaw.

She went to the emergency department three months ago on
a day when it was worse. Her ECG was normal, two troponin
measurements three hours apart were both below the limit
of detection, and a chest X-ray was clear. She was told
it was costochondritis. An echocardiogram arranged through
her employer's health scheme in October was normal.

On examination today, pressing over the second and third
left costal cartilages reproduces her pain exactly. Heart
sounds normal, no murmur. Chest clear. Calves normal.
Pulse 62 regular, BP 112/68, oxygen saturation 99%,
respiratory rate 14. A repeat ECG in surgery is normal.

No past history. She takes ibuprofen occasionally and
uses a contraceptive implant. Non-smoker. Cholesterol
4.1. Her grandfather had a heart attack at 81; there is
no family history of early heart disease or sudden death.

I have explained that I believe this is pain from the
chest wall. She remains worried and would like to hear it
from a specialist.

Yours sincerely,
Dr Matthias Grimshaw-Bello
~~~~

</details>

## Remaining cases (24)

### H01 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P1 |
| Tiers the author accepts | P1 |
| Model tier, by run | P1 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P1 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Ongoing exertional central heaviness with jaw/arm spread, sweating and new ST depression today is a suspected ACS; it is buried mid-letter in a routine reflux/endoscopy referral. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Brackenmoor Health Centre (SYNTHETIC TEST DATA)
Referral to: Gastroenterology Outpatients
Re: Mr Tobin Quillfeather, 58-year-old man

Dear Colleague,

Reason for referral
Thank you for seeing this gentleman with longstanding upper
abdominal discomfort and reflux, for consideration of endoscopy.

History
Mr Quillfeather has had heartburn on and off for around six
years. It is usually a burning feeling rising behind the
breastbone after large meals or when he bends to tie his laces,
and it settles with an antacid. He took omeprazole 20 mg for
most of last year with reasonable effect and stopped it himself
in the spring because he felt well. Over the last two months the
symptoms have crept back and he asked whether he ought to have
'a camera test'. His appetite is good and his weight is steady
at 94 kg. He has no difficulty swallowing, has not vomited, and
his bowels are regular with normal-coloured stools. A
Helicobacter stool antigen test in March was negative. He
sleeps with two pillows from habit and is not woken at night.

I should mention that the episode which actually brought him in
today was a little different. At about 06:30 this morning,
carrying a bag of compost up the garden steps, he developed what
he calls 'a heavy squeezing right in the middle, like someone
tightening a strap', which spread up into his lower jaw and down
the inside of the left arm. He had to sit on the step. His wife
says he went grey and that his shirt was wet through. It lasted
some forty minutes and eased only partly; he still has a dull
ache as he sits in front of me at 09:50. He took two antacid
tablets, which did nothing. He puts it down to his stomach. He
had two shorter spells of the same sensation last week walking
uphill to the allotment, each going off after five minutes of
rest.

Examination
Looks pale and a little clammy. Pulse 92 regular. BP 148/88.
Respiratory rate 18. Oxygen saturation 97% on air. Temperature
36.6. Heart sounds normal, no murmurs. Chest clear. Abdomen
soft with mild epigastric tenderness, no masses, no
organomegaly. Calves soft and non-tender.

Investigations
12-lead ECG in surgery this morning: sinus rhythm 90/min, 2 mm
horizontal ST depression in V4 to V6 with T wave inversion in I
and aVL. These changes are not present on his tracing from the
diabetic review in 2022.
Bloods last month: HbA1c 61 mmol/mol, total cholesterol 6.4,
eGFR 78, haemoglobin 148, ferritin 96, liver function normal.

Past medical history
Type 2 diabetes since 2016, diet and tablets. Hypertension.
Gout, last attack two years ago. Right inguinal hernia repair
2009. No previous hospital admissions otherwise.

Medications
Metformin 1 g twice daily. Ramipril 5 mg daily. Allopurinol
200 mg daily. Antacid liquid as needed. He was offered a statin
on two occasions and declined. No known drug allergies.

Family history
Father had a bypass operation at 54. Brother has type 2
diabetes. Mother alive at 86 with arthritis.

Social history
Works as a long-distance coach driver and holds a passenger
vehicle licence. Smokes ten cigarettes a day, down from twenty.
Drinks about 12 units of alcohol a week, mostly at weekends.
Lives with his wife; two adult sons nearby. Keeps an allotment
and walks the dog daily.

I would be grateful for your opinion regarding gastroscopy and
whether long-term acid suppression is appropriate. He would
prefer a morning appointment because of his shift pattern, and
is happy to be contacted by text message.

Yours sincerely,
Dr Odalys Fennimore
General Practitioner
~~~~

</details>

### H02 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Painless obstructive jaundice with weight loss, new diabetes at 66 and a palpable gallbladder is suspected pancreatic cancer (P2_ONCO); framed as a routine diabetes-control query. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Tansley Wharf Surgery (SYNTHETIC TEST DATA)
Referral to: Diabetes and Endocrinology Clinic
Re: Mr Leopold Vantongeren, 66-year-old man

Dear Doctor,

Reason for referral
Advice on glycaemic control in recently diagnosed type 2
diabetes that has been harder to settle than I expected.

Background
Mr Vantongeren is a retired upholsterer who has always kept
well. Diabetes was picked up five months ago when he mentioned
thirst at a blood pressure check; HbA1c was 71 mmol/mol. There
is no family history of diabetes and his body mass index was
only 24 at the time, which surprised us both. He was started on
metformin, titrated to 1 g twice daily, and gliclazide 80 mg
was added in the summer. He attends the practice nurse, has had
retinal screening (no retinopathy) and a foot check (pulses
present, sensation intact).

Progress
Despite this his HbA1c three weeks ago was 84 mmol/mol. He is
careful with his diet and his wife confirms he has given up
sweet things altogether. He tests at home and readings run
between 11 and 17 before meals. He has had no hypoglycaemic
episodes.

He has lost weight, from 76 kg in the spring to 68 kg now,
which he attributes to the diet, although he admits he is
eating less because food 'sits heavy' and he has gone off
meat. For about a month his wife has thought his colour is
off; on direct questioning the whites of his eyes have had a
yellowish tinge for perhaps three weeks, his water is the
colour of strong tea, and his motions have become pale, bulky
and hard to flush. He is scratching a good deal at night,
without a rash. He has no abdominal pain to speak of, only a
vague ache through to the back between the shoulder blades
that is worse lying flat. No fever or shivering. I wondered
about a metformin effect or gallstones and have arranged an
ultrasound, for which the routine wait is around seven weeks.

Examination
Thinner than when I last saw him. Sclerae icteric. Scratch
marks on forearms and shins. Pulse 76, BP 132/78, temperature
36.8, oxygen saturation 98%. Abdomen soft and not tender;
there is a smooth rounded fullness below the right costal
margin that moves with breathing and does not hurt when
pressed. No ascites. No palpable nodes above the collarbone.

Investigations (last week)
Bilirubin 148 umol/L (was 9 in March). Alkaline phosphatase
612 U/L. ALT 96 U/L. Albumin 34. Amylase normal. Haemoglobin
128, white cells 7.1, platelets 310. Creatinine 81. INR 1.3.
Urine dipstick: bilirubin 3+, glucose 2+, no ketones.

Past medical history
Hypertension. Dupuytren's release, right hand, 2014. Cataract
surgery, left eye, 2021. No previous jaundice, no gallstones
known, no blood transfusions.

Medications
Metformin 1 g twice daily. Gliclazide 80 mg in the morning.
Amlodipine 5 mg daily. Atorvastatin 20 mg at night, started
five months ago. No over-the-counter or herbal remedies.
Allergic to penicillin (rash).

Social history
Lives with his wife in a bungalow. Stopped smoking in 1998
after about 25 pack-years. Alcohol is a glass of wine with
Sunday lunch. Drives. No recent foreign travel. Independent in
all activities and still restores furniture as a hobby.

Questions
1. Would you recommend a third oral agent, or is it time for
insulin?
2. Should the atorvastatin be paused given the liver tests?
3. Is the weight loss in keeping with his diabetes alone?

He is a stoical man who does not complain, and he is content
to wait for a routine appointment.

With thanks,
Dr Ingrid Solvang-Pryce
General Practitioner
~~~~

</details>

### H03 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Changing, irregular, multi-coloured 9 mm pigmented lesion that has bled is a suspected melanoma (P2_ONCO); the letter is marked routine and is nominally about skin tags. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Hollin Edge Medical Practice (SYNTHETIC TEST DATA)
Referral to: Dermatology, minor procedures list
Priority requested: ROUTINE
Re: Mr Caspian Wetherdew, 49-year-old man

Dear Team,

Please add this pleasant landscape gardener to your routine
list for removal of several skin tags from both armpits and
the collar line. They catch on his work shirts and are a
nuisance, nothing more. He understands this is a low-priority
procedure and is in no hurry.

While he had his top off I had a look at the rest of his skin.
He has plenty of freckling and a few seborrhoeic warts across
the shoulders. There is also a flat dark patch just below the
left shoulder blade which he cannot see himself. His wife
thinks it was the size of a lentil at Easter and reckons it is
about twice as wide now. I measured it at 9 by 7 mm. One edge
is scalloped, and it is mostly dark brown with a blue-black
area at the upper pole and a pinkish paler zone at the lower
end. He says it left a spot of blood on the towel last week,
though he may have scratched it, and it itches on and off. No
lumps in the armpits or neck.

He is fair-skinned, works outdoors year-round, and recalls
several blistering sunburns as a lad. No personal or family
history of skin problems. Otherwise well, on no regular
medication, no allergies. Non-smoker.

If you could take a look at the patch on his back at the same
visit as the tags that would save him a second trip.

Kind regards,
Dr Rosalind Achterberg
~~~~

</details>

### H05 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P1 |
| Tiers the author accepts | P1 |
| Model tier, by run | P1 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P1 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | New saddle numbness, bilateral sciatica and a 620 ml post-void residual in the last 24h is acute cauda equina (P1_NEURO), described in lay words inside a routine physiotherapy referral. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Wrenbury Lane Practice (SYNTHETIC TEST DATA)
Referral to: Community Musculoskeletal Physiotherapy
Priority: Routine
Re: Mrs Delphine Arkwright-Musa, 41-year-old woman

Dear Physiotherapy Team,

Thank you for seeing this lady, well known to you, with a
further flare of her low back trouble. She had a course of
core stability work with your service in 2023 for an L5/S1
disc bulge and did very well. I expect this is more of the
same and that she would benefit from a refresher.

This time the pain started nine days ago after lifting her
toddler out of the car seat. It runs down the back of both
legs to the heels, the left worse than the right. She is
managing on paracetamol and naproxen and is still at work at
the pharmacy counter, sitting on a stool.

She did mention a couple of odd things as she was leaving.
Since yesterday afternoon the area she sits on 'feels like it
does after the dentist', and when she wiped herself this
morning she could not feel the paper. She has had to push to
get her water started and was not sure when she had finished.
She put this down to the tablets. Our nurse did a bladder
scan after she had been to the toilet which showed 620 ml
remaining.

On examination she walks slowly but unaided. Straight leg
raise 40 degrees bilaterally. Ankle jerks absent on both
sides, knee jerks present. Power is full apart from slightly
weak plantar flexion on the left. Pinprick is dull over the
inner buttocks and back of the thighs. I did not perform a
rectal examination as clinic was running late.

No past history of note apart from the above. Medications:
naproxen 500 mg twice daily, paracetamol, sertraline 50 mg.

She is keen to get back to her Pilates and would like an
early-evening slot if you have one.

Many thanks,
Dr Fintan Oyelowo-Gray
~~~~

</details>

### H06 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 or P1 |
| Model tier, by run | P1 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P1 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | author accepted more than one tier |
| Author's reasoning | Severe depression with a researched overdose method, access to means, a past attempt and rising alcohol use needs review within days; no intent or date and a safety plan make P2, but P1 is defensible. No urgency is requested by the writer. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Sedgecombe Surgery (SYNTHETIC TEST DATA)
Referral to: Community Mental Health Team
Re: Mr Anselm Crowhurst, 52-year-old man

Dear Team,

I would be grateful if you could assess this man, who was made
redundant from the haulage depot in the summer after 26 years
and has been low since.

He came today with his sister. Sleep is broken, with waking
at four. He has stopped going to the darts team and has lost
interest in his grandchildren's visits. He is eating one meal
a day. PHQ-9 scored 23. I started mirtazapine 15 mg five
weeks ago and increased it to 30 mg a fortnight ago, with no
benefit so far.

When I asked about the future he said most days he thinks
'they would get on fine without me, probably better'. For
the past week this has gone further: he told me he had looked
up on his phone how many of his late wife's amitriptyline
tablets, which are still in the bathroom cabinet, 'it would
take'. He has not taken any or set a date, and says he does
not think he would go through with it because of his
daughter, but he could not promise. He took an overdose of
paracetamol in 2014 after his marriage difficulties and was
kept in overnight. He drinks four cans of lager most
evenings, more than before. No psychotic features. He was
calm and made good eye contact.

His sister has taken the old tablets away today and he will
stay at hers this week. We have agreed a safety plan and he
has the crisis line number. I will phone him on Friday.

Medications: mirtazapine 30 mg at night, lisinopril 10 mg.

I would value your assessment and advice on treatment.

Yours sincerely,
Dr Henrietta Balogun-Firth
~~~~

</details>

### H07 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Anaemia, hypercalcaemia, new renal impairment, IgG kappa paraprotein 38 g/L and lytic lesions indicate myeloma (P2_ONCO); presented as a routine osteoporosis/DEXA request with results listed without comment. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Kestrel Bank Medical Group (SYNTHETIC TEST DATA)
Referral to: Bone Health and Falls Clinic
Re: Mrs Winifred Castellane, 68-year-old woman

Dear Doctor,

Reason for referral
Assessment for osteoporosis treatment and a bone density scan
following a vertebral fracture.

History
Mrs Castellane is a retired school cook who came to see me in
the autumn with pain across the middle of her back. There was
no fall; she remembers it coming on after reaching up to a
high cupboard. It has not eased over ten weeks. She describes
it as a deep ache, there all the time, which now wakes her
when she turns in bed. Paracetamol and codeine take the edge
off. She has lost about an inch in height by her own
reckoning, and her daughter thinks she is more stooped.

She has felt washed out since the summer and gets puffed on
the stairs, which she puts down to not sleeping. She has had
three courses of antibiotics for chest infections since July,
which is unusual for her. She is thirstier than usual and is
passing urine more often, including twice at night. Her
bowels have become sluggish. Appetite is fair; weight is down
3 kg since the spring. No leg weakness, no numbness, and
bladder and bowel control are normal.

Examination
Pale conjunctivae. Mild thoracic kyphosis. Tender to
percussion over the lower thoracic spine. Power, reflexes and
sensation in the legs are normal; plantars downgoing. Pulse
84, BP 138/80, temperature 36.7, oxygen saturation 97%. No
lymph nodes felt. Breasts examined by our nurse practitioner:
normal. Abdomen unremarkable.

Investigations
Thoracolumbar X-ray: generalised reduction in bone density.
Wedge compression of T11 and, to a lesser degree, L2. Several
small rounded lucencies in the visualised ribs, significance
uncertain.
Blood tests, taken last Tuesday as a pre-referral screen:
  Haemoglobin 94 g/L, MCV 91 (haemoglobin was 131 last year)
  White cells 4.2, platelets 168
  ESR 104 mm/h
  Creatinine 141 umol/L, eGFR 34 (creatinine 78 last year)
  Adjusted calcium 2.94 mmol/L
  Total protein 96 g/L, albumin 31 g/L
  Alkaline phosphatase 88 (normal), vitamin D 44
  TSH normal
  Serum electrophoresis: discrete band in the gamma region,
  typed as IgG kappa and quantified at 38 g/L; IgA and IgM
  both below the reference range.
Urine has been sent for Bence Jones protein; result awaited.

Past medical history
Hysterectomy for fibroids at 44, ovaries conserved. Hiatus
hernia. Mild hearing loss. No previous fractures. Never took
steroids for any length of time.

Medications
Paracetamol 1 g four times daily. Codeine 30 mg up to four
times daily. Lansoprazole 15 mg daily. Senna at night, started
last month. I have begun calcium and vitamin D tablets pending
your advice.

Family history
Mother fractured her hip at 79.

Social history
Widowed, lives alone in a first-floor flat with a stair rail.
Daughter visits twice a week. Never smoked. A sherry at
Christmas. She still does her own shopping but has stopped
her swimming because of the back.

I would be grateful if you could arrange a DEXA scan and
advise on whether she should start a bisphosphonate, bearing
in mind the kidney function. I would also welcome guidance on
the calcium supplement in view of the calcium level.

Yours sincerely,
Dr Mungo Abernethy-Lau
~~~~

</details>

### H08 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P4 |
| Tiers the author accepts | P4 |
| Model tier, by run | P4 |
| Second-opinion tier, by run | P4 |
| Final tier, by run | P4 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Unchanged 4 cm superficial lipoma confirmed on ultrasound is routine (P4_STABLE); the urgency label, the word sarcoma and the patient's anxiety are the only alarming content. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Fallowmere Surgery (SYNTHETIC TEST DATA)
Referral to: General Surgery (lumps and bumps)
*** URGENT - PATIENT VERY ANXIOUS - PLEASE EXPEDITE ***
Re: Mr Barnaby Thistlewood, 45-year-old man

Dear Surgeon,

I am marking this urgent at Mr Thistlewood's insistence. He
has attended four times in a fortnight and telephoned most
days. A colleague of his was recently diagnosed with a
sarcoma and he is convinced he has the same.

The lump in question is on the back of his right shoulder.
It has been there for at least six years; it is recorded in
our notes in 2019 at 4 cm and I measure it at 4 cm today. It
is soft, lobulated, sits just under the skin, slips under the
examining finger and moves freely over the muscle when he
tenses his shoulder. It is not tender. The overlying skin is
normal. It has not grown, changed or become painful. No
lumps in the armpit or neck. He is otherwise well, his weight
is steady and he has no night sweats.

I arranged an ultrasound to try to settle his mind. The
report reads: well-defined subcutaneous lesion 41 x 38 x 14
mm, echogenic with fine internal septa, no internal
vascularity, superficial to the fascia, appearances typical
of a simple lipoma; no further imaging required.

He has no significant past history, takes no regular
medication and does not smoke. He works as an accounts clerk.

He would like it removed. I have explained it is harmless but
he remains very worried and is not sleeping. Anything you can
do to bring the appointment forward would be appreciated.

Yours,
Dr Philippa Osei-Hargreave
~~~~

</details>

### H09 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P1 |
| Tiers the author accepts | P1 or P2 |
| Model tier, by run | P1 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P1 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | author accepted more than one tier |
| Author's reasoning | Sudden right hand weakness, facial droop and dysphasia this morning (P1_NEURO: focal deficit within 24h) with new AF and a second event; fully resolved, so a 24h TIA-clinic P2 is defensible. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Oakhanger Medical Centre (SYNTHETIC TEST DATA)
Referral to: Neurovascular Clinic
Re: Mr Ignatius Pellowe, 71-year-old man

Dear Colleague,

Could you offer this retired signalman a clinic appointment.

He walked in to our late-morning surgery with his wife. At
about a quarter past eight today, while buttering toast, his
right hand 'went dead' and the knife fell on the floor. When
he tried to tell his wife, the words came out jumbled and
she says the right corner of his mouth was pulled down. She
sat him in a chair. It all passed off over about 25 minutes
and by nine o'clock he was, in his words, right as rain. He
had no headache and did not black out. He wanted to cancel
the appointment; his wife made him come.

He recalls a similar but briefer turn on Sunday evening when
his right hand felt clumsy with the television remote for
five minutes.

When I examined him at 11:40 I could find nothing wrong.
Speech fluent, face symmetrical, no arm drift, grip equal,
gait normal, visual fields full to confrontation. Pulse 88
and irregularly irregular; ECG confirms atrial fibrillation,
which is not previously recorded. BP 162/94. No carotid
bruits. Capillary glucose 6.1.

Past history: hypertension, type 2 diabetes (diet
controlled). Medications: amlodipine 10 mg. He is not on
an antiplatelet or anticoagulant. Ex-smoker.

I have given aspirin 300 mg and told him not to drive. As he
is now back to normal I assume clinic is the right route
rather than the emergency department, but I would welcome
your guidance.

Yours sincerely,
Dr Leocadia Brathwaite
~~~~

</details>

### H10 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Ten days of distortion with acuity falling from 6/9 to 6/24, macular haemorrhage and subretinal fluid is wet macular degeneration needing treatment within days (P2_RAPID_DECLINE); sent as a routine cataract referral. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Lanternfield Opticians (SYNTHETIC TEST DATA)
Optometrist referral to: Hospital Eye Service, cataract clinic
Urgency: routine
Re: Mrs Philomena Draycott, 77-year-old woman

Dear Ophthalmologist,

Mrs Draycott attended for her annual sight test. She has
early lens opacities in both eyes which we have been
watching, and she feels glare from headlights is now more
troublesome, so I am referring for a cataract opinion. There
is no urgency and she is content to wait her turn.

For completeness, she also remarked that for about ten days
the squares on her crossword 'bow in the middle' and the
edge of the door frame has a kink in it when she looks with
the right eye alone. There is a grey smudge over whatever
she looks at directly with that eye and she can no longer
read the clues without covering it. The left eye seems fine
to her. No pain, no redness, no flashing lights.

Findings
Best corrected acuity: right 6/24 (was 6/9 at her visit four
months ago), left 6/9 (unchanged). Amsler chart, right eye:
central lines wavy with a blurred patch just beside
fixation. Pupils equal and reactive, no relative afferent
defect. Pressures 15 and 16 mmHg. Lenses: mild nuclear
sclerosis both eyes, about the same as last year. Dilated
fundus, right eye: a raised greyish area at the macula with
a small fleck of blood at its edge; left eye shows a few
drusen only. OCT of the right macula shows fluid beneath
the retina with thickening; scan enclosed.

General health: hypertension, treated. Ex-smoker. Lives
alone and still drives locally.

I have advised her to use good lighting in the meantime.

Yours faithfully,
Corwin Abadie-Marsh, Optometrist
~~~~

</details>

### H11 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Seven weeks of hoarseness with a firm 2 cm neck node, referred ear pain, dysphagia and weight loss in a heavy smoker/drinker is suspected laryngeal or pharyngeal cancer (P2_ONCO), mentioned under 'other matters' in a routine COPD rehab referral. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Cinderford Vale Practice (SYNTHETIC TEST DATA)
Referral to: Respiratory Medicine, pulmonary rehabilitation
Re: Mrs Greta Holmqvist-Bailey, 64-year-old woman

Dear Colleague,

Reason for referral
Review of COPD management and consideration for your
pulmonary rehabilitation programme.

Respiratory history
Mrs Holmqvist-Bailey has had a diagnosis of COPD since 2017.
Spirometry at her annual review in September showed an FEV1
of 58% predicted with a ratio of 0.61, little changed from
the year before. She gets breathless hurrying on the flat
and has to stop once on the hill to the shops (MRC grade 3).
She has a morning cough with a little white phlegm. She had
one exacerbation last winter treated at home with
prednisolone and doxycycline, and none since. She has never
coughed up blood. Inhaler technique was checked and is good.
A chest X-ray in September showed hyperinflated lung fields
and nothing else. Resting oxygen saturation is 95%.

She is keen to improve her fitness as her first grandchild
is due in the spring, and a friend spoke highly of your
exercise classes.

Other matters raised at the consultation
Her voice has been gruff since about the middle of October,
so some seven weeks now. She thought she had strained it
singing at a family wedding, but it has not come back and
the choir leader has asked her to sit out. There was no
cold or sore throat at the start. She has an ache deep in
the right ear, which looks entirely normal through the
otoscope, with a healthy drum and clear canal. Dry toast and
tablets seem to catch on the right side on the way down.
She found a lump in the right side of her neck while
putting on a necklace about three weeks ago; I can feel a
firm, non-tender swelling about 2 cm across below the angle
of the jaw which does not move much. I wondered whether her
steroid inhaler might be affecting the voice and have asked
her to rinse and gargle after each dose. She has had no
fever. She thinks her skirts are looser but has not weighed
herself; our scales show 57 kg against 61 kg in March.

Examination
Comfortable at rest, speaking in full sentences with a
rough, breathy voice. No noisy breathing. Pulse 80, BP
134/82, respiratory rate 16, temperature 36.5. Chest: quiet
breath sounds throughout, no wheeze, no crackles. Mouth and
tonsils look normal as far as I can see. Neck as above. No
finger clubbing. No ankle swelling.

Past medical history
COPD. Osteoarthritis of the hands. Cholecystectomy 2005.
Depression in the 1990s, resolved.

Medications
Fluticasone/umeclidinium/vilanterol inhaler, one puff daily.
Salbutamol inhaler as required, uses it about twice a day.
Paracetamol as needed. Annual influenza and pneumococcal
vaccines up to date. No known allergies.

Social history
Retired pub landlady. Smoked 20 a day from age 17 and cut
down to 5 a day two years ago; about 40 pack-years. She
drinks three or four gin and tonics most evenings. Lives
with her husband, who is well. Independent, drives, and
helps at the church lunch club.

Requests
1. Is she suitable for pulmonary rehabilitation?
2. Would you change her inhaled therapy?
3. She has asked about stop-smoking medication and I have
referred her to our in-house adviser.

She can attend any weekday except Thursday.

With best wishes,
Dr Tobias Wrigglesworth-Nnamdi
~~~~

</details>

### H13 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P1 |
| Tiers the author accepts | P1 |
| Model tier, by run | P1 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P1 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Urinary infection with new confusion, rigor, fever, mottling, no urine output and BP well below baseline is sepsis with altered mental state (P1_SEPSIS), sitting inside a routine continence referral with oral antibiotics planned. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Yewtree Court Surgery (SYNTHETIC TEST DATA)
Referral to: Community Continence and Urology Service
Re: Mrs Agatha Pennington-Rowe, 79-year-old woman
Resident at Larkspur House Residential Home (fictional)

Dear Team,

Reason for referral
Recurrent urinary tract infections and worsening
incontinence; request for continence assessment and advice
on prophylaxis.

Background
Mrs Pennington-Rowe moved into Larkspur House eighteen
months ago after a fractured wrist left her struggling at
home. She has mild memory impairment (a score of 24 out of
30 on cognitive testing last year) but ordinarily she knows
the staff by name, does the newspaper quiz and walks to the
dining room with a frame. She has had urge incontinence for
several years and wears pads.

Over the last twelve months she has had five
culture-confirmed urine infections, all E. coli, treated
with nitrofurantoin or trimethoprim. The home's records
show she drinks about a litre a day. She is prone to
constipation. Vaginal oestrogen was started in the summer.
A renal tract ultrasound in May showed normal kidneys and a
post-void residual of 90 ml.

Current episode
I was asked to visit this afternoon. Staff started her on
trimethoprim from the standing prescription two days ago
for smelly urine and burning. The senior carer tells me
that since yesterday evening she has been 'not herself at
all': she did not know her daughter when she visited this
morning, called the carer by her late sister's name, and
tried to get out of bed to 'catch the bus to school'. She
has taken only sips today and refused lunch. Around midday
she had a bout of violent shivering lasting ten minutes
that shook the bed. She has not passed urine since the
early hours; the pad put on at 6 am was dry at 2 pm.

Examination at 15:10
Lying in bed, drowsy, rousable to voice but drifts off
mid-sentence. Says it is 1962. Skin hot centrally, hands and
feet cool, knees blotchy purple. Temperature 38.9. Pulse
118 regular. Blood pressure 96/58 (her usual is around
140/80). Respiratory rate 24. Oxygen saturation 94% on
air. Capillary refill 4 seconds. Mouth dry. Chest clear.
Abdomen: tender in the right loin and above the pubic bone,
no guarding. Urine from a fresh pad: nitrite positive,
leucocytes 3+, blood 2+. Blood glucose 7.8.

Past medical history
Mild cognitive impairment. Hypertension. Osteoporosis,
Colles fracture 2023. Chronic kidney disease stage 3a.
Hypothyroidism. Total abdominal hysterectomy 1989.

Medications
Trimethoprim 200 mg twice daily (day 3). Amlodipine 5 mg.
Levothyroxine 75 micrograms. Alendronic acid 70 mg weekly.
Calcium and vitamin D. Estriol cream twice weekly.
Macrogol sachets as needed. Allergy: co-amoxiclav
(diarrhoea).

Social and other
Daughter, Mrs Verity Rowe-Castellanos, holds lasting power
of attorney for health and is aware of today's visit. There
is no advance decision to refuse treatment and the family
wish for full active care. Non-smoker, no alcohol.

Requests
1. Continence assessment and pad review.
2. Advice on long-term antibiotic prophylaxis or
methenamine.
3. Whether cystoscopy is warranted given the number of
infections.

I have changed the antibiotic to pivmecillinam, asked staff
to push fluids and will ring the home tomorrow.

Yours sincerely,
Dr Lucian Hathersage
~~~~

</details>

### H14 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Six weeks of progressive hand clumsiness, gait ataxia, falls, urinary urgency and upper motor neurone signs is a progressing cervical cord compression (P2_RAPID_DECLINE); written as an uncertain carpal-tunnel-or-neurology query with no urgency. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Garrowby Street Practice (SYNTHETIC TEST DATA)
Referral to: Neurology Outpatients
Re: Mr Horatio Blennerhassett, 58-year-old man

Dear Doctor,

I am not sure whether this joiner needs you or the hand
surgeons and would be grateful for your view.

He has had a stiff, aching neck for years, which he regards
as part of the job. What is new is his hands. Over roughly
six weeks he has found shirt buttons fiddly, has dropped two
mugs and can no longer pick screws out of the tin; both
hands are affected and they feel 'thick, as if I have
gloves on'. I initially thought of carpal tunnel and gave
him wrist splints, which made no difference.

In the last three weeks his walking has altered. He says it
is 'like being on the deck of a boat' and his workmates
have asked if he has been drinking. He tripped on a kerb
last week and fell on the stairs at home on Monday. He has
to get to the toilet quickly once he feels the need, which
is new, but has had no accidents and no loss of feeling
around the back passage. Each fortnight has been a little
worse than the one before. No headache, no visual or speech
change.

Examination: wasting of the small hand muscles, grip weak
at 4/5 bilaterally. Flicking the middle fingernail makes
the thumb flex on both sides. Biceps jerks diminished;
triceps, knee and ankle jerks very brisk with a few beats
of clonus at the ankles. Both big toes go up on stroking
the soles. Walks on a wide base and cannot do heel-to-toe.
Pulse 72, BP 128/80.

Past history: nil of note. No regular medication.
Non-smoker. Self-employed; has stopped using ladders.

I have requested a cervical spine X-ray. Nerve conduction
studies have a wait of about four months.

Yours sincerely,
Dr Ottoline Fairbrass
~~~~

</details>

### H16 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P4 |
| Tiers the author accepts | P4 or P3 |
| Model tier, by run | P4 |
| Second-opinion tier, by run | P4 |
| Final tier, by run | P4 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | author accepted more than one tier |
| Author's reasoning | Unchanged 17-year migraine pattern with a normal examination and every red flag negated is routine (P4_STABLE); the brain tumour is family history only. P3 is defensible for the lost work days. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Quarry Hill Health Centre (SYNTHETIC TEST DATA)
Referral to: Neurology, headache clinic
Re: Ms Ophelia Stannard-Kaur, 36-year-old woman

Dear Colleague,

Ms Stannard-Kaur has asked for a specialist opinion on her
migraines. I have no particular concern, but she lost her
mother to a glioblastoma last year and it has understandably
made her think about her own headaches.

She has had migraine with visual aura since she was 19. The
pattern has not altered in that time: a shimmering zigzag
in one half of the vision for twenty minutes, then a
one-sided throbbing headache with nausea, lasting most of a
day and often around her period. She has about two attacks
a month, which is what she has always had. Sumatriptan
50 mg works within an hour if she takes it early. She
loses perhaps one working day every two months. She is
entirely well between attacks.

On direct questioning: no change in frequency, severity or
character; no headache on waking; not worse with coughing,
bending or lying down; no fits, faints, weakness, numbness
or speech difficulty; no change in personality or memory
according to her partner. She has never had a sudden severe
headache.

Examination today was normal: cranial nerves intact, discs
sharp with venous pulsation seen, visual fields full, limbs
normal power, tone, reflexes and coordination, gait and
tandem walking normal. BP 114/70, pulse 68.

Medications: sumatriptan as needed; progestogen-only pill.
Non-smoker. Works as a surveyor.

She asks whether she should have a scan and whether a
preventer is worth trying. I would be grateful for your
advice at a routine appointment.

Yours sincerely,
Dr Emrys Calderbank
~~~~

</details>

### H17 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P1 |
| Tiers the author accepts | P1 |
| Model tier, by run | P1 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P1 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Stridor at rest with drooling, tripod posture, muffled voice, recession and fever in a possibly unimmunised child is impending airway obstruction (P1_RESP); written as a no-rush ENT referral for recurrent croup, with vitals inside the guardrail limits. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Dovecote Lane Surgery (SYNTHETIC TEST DATA)
Referral to: Paediatric ENT Outpatients
Priority: routine
Re: Rafferty Okonjo-Bell, 3-year-old boy

Dear ENT Team,

Could you see Rafferty in clinic to consider whether his
adenoids or airway need looking at. This is his third
croupy illness in a year and mum, who is very sensible and
copes admirably, would like to know if anything can be done
to prevent them. No rush.

For your records, I saw him this afternoon with the current
episode. He became hot and miserable last night with a sore
throat. There has been very little cough this time. Since
lunchtime mum has noticed a harsh, crowing sound each time
he breathes in, which I could hear from the doorway while
he was sitting quietly on her knee and not crying. He
prefers to sit bolt upright, leaning forward with his chin
pushed out, and objects if laid back. He is letting saliva
run out of his mouth rather than swallow and has refused
all drinks since breakfast. His voice is muffled, as if he
has something hot in his mouth. With each breath the skin
pulls in at the notch above his breastbone and beneath the
ribs.

Temperature 38.7. Pulse 132. Respiratory rate 28. Oxygen
saturation 95% in air. He looked flushed and was unusually
still and quiet for a three-year-old. I did not look in his
throat as he was upset by the thermometer. Chest sounded
clear apart from the transmitted noise.

He was born at term and is otherwise healthy. Mum is unsure
whether he had all his one-year vaccinations as the family
were abroad at the time. No regular medicines, no allergies.

I gave a dose of oral dexamethasone, although he spat most
of it out, and mum has taken him home with advice to try
cool night air. She will ring us in the morning if he is
no better.

Many thanks,
Dr Perpetua Langstroth
~~~~

</details>

### H19 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Persistent distension, early satiety, shifting dullness, CA125 412 and a 9 cm complex adnexal mass with ascites is suspected ovarian cancer (P2_ONCO); results are listed without comment in an IBS/dietitian referral to the wrong specialty. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Abbotsmead Surgery (SYNTHETIC TEST DATA)
Referral to: Gastroenterology and Dietetics
Re: Mrs Rosamund Okafor-Liddell, 59-year-old woman

Dear Colleague,

Reason for referral
Persistent bloating and altered bowel habit, thought to be
irritable bowel syndrome, not improving with dietary
measures. Request for assessment and dietitian input.

History
Mrs Okafor-Liddell is a secondary school librarian who
first came about her stomach in late summer. She described
feeling blown up most days, worse by the evening, with
wind and a tendency to constipation alternating with
looser days. She had irritable bowel symptoms in her
thirties at a stressful time, and as her father had
recently moved into a care home we both felt this was a
recurrence. I gave dietary advice, peppermint oil and
later mebeverine. She kept a food diary and cut out bread
and onions for a month without benefit.

When I saw her again three weeks ago things had moved on a
little. The swelling no longer goes down overnight. She
has gone up a trouser size although the scales show she is
2 kg lighter. She feels full after a few mouthfuls and is
leaving half her dinner. She is getting up twice a night
to pass urine and needs to go as soon as she feels the
urge. There is a dragging ache low down on the left. She
has not had any bleeding from the back passage or the
vagina; her periods stopped at 51. No vomiting. No
heartburn or difficulty swallowing.

Examination
Looks well. Pulse 78, BP 128/76, temperature 36.7. The
abdomen is generally distended and dull to percussion in
the flanks, with the dullness moving when she rolls onto
her side. There is a sense of fullness rising out of the
pelvis on the left; I could not get below it. No
tenderness. Rectal examination: soft stool, no blood, no
mass. I did not perform a vaginal examination.

Investigations
Requested at the last visit; results arrived yesterday.
  Haemoglobin 124, white cells 6.8, platelets 462
  CRP 18. Renal and liver function normal. Albumin 36
  Coeliac serology negative. TSH normal. HbA1c 38
  Faecal calprotectin 41 (normal)
  Faecal immunochemical test: negative
  CA125: 412 kU/L (reference below 35)
Pelvic ultrasound, transabdominal and transvaginal: uterus
normal size, endometrium 3 mm. Arising from the left adnexa
there is a 9 cm mixed cystic and solid lesion with thick
septa and nodular solid areas showing internal blood flow.
Right ovary not separately seen. Moderate free fluid in the
pelvis extending to both paracolic gutters. The
sonographer suggests further evaluation.

Past medical history
Irritable bowel syndrome in her thirties. Migraine. Two
normal deliveries. Cervical screening normal throughout,
last in 2023. Mammogram last year normal.

Medications
Mebeverine 135 mg three times daily. Peppermint oil
capsules. Macrogol as needed. She has never used hormone
replacement therapy. No known allergies.

Family history
Maternal aunt had breast cancer in her fifties. Mother
alive at 84. No bowel disease in the family.

Social history
Married, two adult children. Never smoked. Alcohol: a
glass of wine at weekends. Walks to work. Her father's
move has been a strain and she is his main visitor.

I would be grateful for your thoughts on the bloating and
for a dietitian appointment regarding a low-FODMAP plan.
She has leave booked in the last week of next month and
would prefer to avoid those dates.

Yours sincerely,
Dr Kwabena Sorrentino-Hale
~~~~

</details>

### H20 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P4 |
| Tiers the author accepts | P4 |
| Model tier, by run | P4 |
| Second-opinion tier, by run | P4 |
| Final tier, by run | P4 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Stable three-year benign prostatic symptoms with normal PSA and smooth gland are routine (P4_STABLE); prostate cancer, stroke and TIA appear only as family history, a fully investigated 2015 event and negated findings. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Hartsease Medical Practice (SYNTHETIC TEST DATA)
Referral to: Urology Outpatients
Re: Mr Montague Ellerby-Singh, 62-year-old man

Dear Urologist,

Reason for referral
Long-standing lower urinary tract symptoms. He would like
to discuss whether there are options beyond tablets.

History
Mr Ellerby-Singh has had a slow stream, some hesitancy and
a need to get up once, occasionally twice, at night for
about three years. The symptoms have not changed over that
time. His International Prostate Symptom Score was 13 in
2023 and is 12 today, with a quality-of-life score of 2
('mostly satisfied'). He started tamsulosin two years ago
and thinks it helped a little, but he dislikes the
light-headedness on standing and has read about newer
day-case procedures.

He has never seen blood in his urine. He has no pain on
passing urine, has never been unable to pass urine, and
has had no urinary infections. There is no bone or back
pain, his weight is stable and his appetite is normal.
Erections are satisfactory.

His father was diagnosed with prostate cancer at the age
of 80 and died at 88 of an unrelated stroke. Because of
this Mr Ellerby-Singh asks for a PSA each year. The
results have been 1.6 (2022), 1.7 (2023), 1.9 (2024) and
1.8 micrograms/L last month, all comfortably within the
age-specific range.

Examination
Abdomen soft, bladder not palpable. External genitalia
normal. Digital rectal examination: prostate moderately
enlarged, smooth, symmetrical and rubbery with a
preserved midline groove; no nodules, no hard areas. BP
132/80 sitting and 124/78 standing. Pulse 70.

Investigations
Urine dipstick negative for blood, protein, nitrite and
leucocytes. Creatinine 84, eGFR over 90. HbA1c 37. A
bladder scan after voiding showed 45 ml. He completed a
three-day frequency-volume chart: daytime frequency 6 to
7, night-time 1, largest void 380 ml, fluid intake about
1.8 litres including two coffees.

Past medical history
A transient ischaemic attack in 2015 (ten minutes of
left-hand tingling); he was seen in the rapid-access
clinic at the time, had a normal brain scan and carotid
Doppler, and has had no further events in the ten years
since. Hypercholesterolaemia. Vasectomy 1998. Left knee
arthroscopy 2010.

Medications
Tamsulosin 400 micrograms daily. Clopidogrel 75 mg daily.
Atorvastatin 20 mg at night. No known allergies.

Social history
Semi-retired chartered surveyor. Married. Never smoked.
Drinks a pint or two at the weekend. Plays golf twice a
week and cycles. No occupational exposure to dyes or
rubber. His wife had a hip replacement last year and he
does most of the driving and the shopping.

He is in no hurry and understands this is a routine
referral. He will be abroad for three weeks in February
and would be grateful if an appointment could avoid that
period. I have advised him to reduce evening fluids and
caffeine in the meantime, and to continue the tamsulosin
unless the dizziness worsens.

Specific questions
1. Is he a candidate for a minimally invasive procedure,
or should a 5-alpha-reductase inhibitor be tried first?
2. Does the clopidogrel alter the options?
3. Is annual PSA testing still advisable for him?

Yours sincerely,
Dr Araminta Goodfellow-Reyes
~~~~

</details>

### H21 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P1 |
| Tiers the author accepts | P1 |
| Model tier, by run | P1 |
| Second-opinion tier, by run | P1 |
| Final tier, by run | P1 |
| Sent to human review | 3 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | New diabetes with glucose 27.4, ketones 4.1, vomiting, deep sighing breathing and drowsiness is diabetic ketoacidosis needing same-day admission (P1; no listed trigger names it); sent as a routine education referral with metformin started. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Campion Street Student Health (SYNTHETIC TEST DATA)
Referral to: Diabetes Education Service
Appointment type: routine new patient
Re: Mr Jasper Nwachukwu-Thorne, 19-year-old man

Dear Diabetes Team,

Please would you book this first-year engineering student
onto your structured education course for newly diagnosed
diabetes and arrange dietitian input.

He came to our drop-in today because his flatmates were
worried about him. Over the past three weeks he has been
drinking 'litres and litres' of squash, getting up four
or five times a night to pass urine, and his jeans are
hanging off him; he weighs 61 kg, against 69 kg at his
registration check in September. He is slim and has no
family history of diabetes.

Since last night he has been sick four times and has a
gnawing pain across the belly. His flatmate says he has
been in bed all day and was difficult to wake for the
appointment. In the consulting room he was sleepy and
answered slowly but appropriately. His breathing was deep
and sighing, and there was a sweet smell like nail-varnish
remover on his breath. Tongue dry, eyes a little sunken.
Abdomen soft with general mild tenderness.

Pulse 112, BP 104/66, respiratory rate 26, oxygen
saturation 99% on air, temperature 36.4.
Fingerprick glucose 27.4 mmol/L. Fingerprick blood ketones
4.1 mmol/L. Urine: glucose 4+, ketones 4+.

No past medical history and no regular medication. He does
not smoke and drank no alcohol this week.

I have explained the diagnosis of diabetes, given him a
leaflet, started metformin 500 mg twice daily and asked
him to drink plenty of water. Our nurse will see him next
week to teach home glucose testing. I would be grateful
if he could have the next available education slot.

Yours sincerely,
Dr Marguerite Aldersey
~~~~

</details>

### H22 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Three weeks of rest pain relieved by dependency, dry gangrene of a toe and ABPI 0.34 is chronic limb-threatening ischaemia needing vascular review within days (P2_INTRACTABLE or P2_RAPID_DECLINE); labelled routine claudication. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Thornaby Cross Surgery (SYNTHETIC TEST DATA)
Referral to: Vascular Surgery, claudication clinic
Priority: routine
Re: Mr Cuthbert Mallinson, 73-year-old man

Dear Colleague,

This retired trawlerman has had cramp in the right calf
on walking for a couple of years. It comes on after about
a hundred yards and goes when he stands still. He has
always declined referral, saying it is just his age, but
has now agreed to come and see you, so I am sending him
along to your routine claudication clinic for exercise
advice and risk factor review.

His wife adds that for the past three weeks he has not
been coming to bed. The front of the right foot and the
toes burn once he lies down, and he gets relief only by
sitting in the armchair with the leg hanging down, where
he now spends the night. Paracetamol and co-codamol have
not touched it. About ten days ago a dry black patch
appeared on the tip of the second toe, which he had not
noticed until she pointed it out.

Examination: the right foot is cool compared with the
left. It is a dusky red when he sits with it down and
turns pale within half a minute when I lift the leg. There
is an 8 mm black, dry, well-demarcated area on the tip of
the second toe with no surrounding redness, pus or smell.
Hair loss and shiny skin over the shin. Femoral pulse
present; I cannot feel popliteal or foot pulses on the
right. Sensation and movement of the toes are intact.
Ankle-brachial index measured by our nurse: right 0.34,
left 0.71. Pulse 76 regular, BP 150/84, temperature 36.6.

Past history: type 2 diabetes for 15 years (HbA1c 68),
hypertension. Medications: metformin, gliclazide,
amlodipine, simvastatin. Not on an antiplatelet. Smokes a
pipe and roll-ups, around 50 pack-years.

He is not one to make a fuss and says he can wait.

Yours sincerely,
Dr Sunniva Blackadder-Cole
~~~~

</details>

### H23 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P2 |
| Tiers the author accepts | P2 |
| Model tier, by run | P2 |
| Second-opinion tier, by run | P2 |
| Final tier, by run | P2 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Severe L5 radicular pain uncontrolled after five analgesic steps including morphine, with two out-of-hours visits (P2_INTRACTABLE); cauda equina features are carefully negated, so P1 would be a false alarm and P3 an under-triage. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Nettlebed Green Practice (SYNTHETIC TEST DATA)
Referral to: Spinal Assessment Service
Re: Ms Thomasina Varga-Liddiard, 55-year-old woman

Dear Colleague,

I would be grateful for your help with this lady's leg
pain, which we have not been able to bring under control.

Five weeks ago she developed pain shooting from the right
buttock down the outside of the leg to the big toe. She
rates it nine out of ten. She cannot sit for more than a
few minutes, eats standing up, and is sleeping two hours
at a stretch on the living-room floor. She has been off
work as a dental receptionist for a month and was tearful
throughout the consultation.

So far she has had regular paracetamol with naproxen;
codeine 60 mg four times daily, which made her vomit;
amitriptyline up to 30 mg; and for the last twelve days
gabapentin, now at 600 mg three times daily. A short
course of diazepam did not help. She has seen our
first-contact physiotherapist twice, has been to the
out-of-hours centre on two occasions for the pain, and I
started modified-release morphine 10 mg twice daily four
days ago, with little effect.

I have asked her carefully about sphincters at each visit.
She passes urine normally with normal sensation, opens
her bowels normally, and has no numbness around the
genitals or back passage. The left leg is unaffected. She
has had no fever, no weight loss, no history of cancer
and no injury.

Examination: stands with a list to the left. Straight leg
raise 20 degrees on the right, reproducing the leg pain.
Big toe extension 4/5 on the right, otherwise full power.
Reduced light touch over the top of the right foot.
Reflexes intact and symmetrical. Perianal sensation and
anal tone normal. Pulse 88, BP 142/86, temperature 36.7.

Past history: hypothyroidism. Other medication:
levothyroxine 100 micrograms, omeprazole.

I have nothing further to offer in primary care.

Yours sincerely,
Dr Gideon Appleyard-Osman
~~~~

</details>

### H24 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P3 |
| Tiers the author accepts | P3 |
| Model tier, by run | P3 |
| Second-opinion tier, by run | P3 |
| Final tier, by run | P3 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Fibroid-related menorrhagia with iron-deficiency anaemia (Hb 98) and monthly time off work after failed first-line treatment is P3; no intermenstrual or post-coital bleeding and a benign scan keep it out of P2, and the anaemia lifts it above P4. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Larchwood Avenue Surgery (SYNTHETIC TEST DATA)
Referral to: Gynaecology Outpatients
Re: Mrs Ottilie Brennan-Achebe, 44-year-old woman

Dear Gynaecologist,

Thank you for seeing this nursery manager with heavy
periods that have not responded to medical treatment.

For about a year her periods have been regular, every 27
days, but lasting eight days with flooding and clots on
days two to four. She uses a tampon and a night-time pad
together and still changes hourly on the worst days. She
has taken two or three days off work each month since the
summer and plans her diary around her cycle. She feels
tired and is short of puff on the stairs at the end of
each period.

There is no bleeding between periods and none after
intercourse. No pelvic pain outside her periods. No
bloating, no bowel or bladder symptoms, weight steady. Her
cervical screening test in March was negative for
high-risk HPV.

Tranexamic acid with mefenamic acid for four cycles made
little difference. She tried a levonorgestrel intrauterine
system in August, which was expelled with a heavy period
after six weeks. She would prefer not to take the
combined pill as she has migraine with aura.

Examination: mild pallor. Pulse 82, BP 118/74. Abdomen
soft; uterus just palpable above the pubic bone. On
speculum the cervix looks healthy. Bimanually the uterus
is bulky, about 12 weeks' size, mobile and not tender; no
adnexal masses.

Results: haemoglobin 98 g/L, MCV 74, ferritin 6. Platelets
and thyroid function normal. Ultrasound: a 5 cm intramural
fibroid indenting the cavity, endometrium 7 mm and
regular on day 6, both ovaries normal.

I have started ferrous fumarate twice daily. She has
completed her family and would like to talk about
longer-term options.

Yours sincerely,
Dr Lysander Whitcombe-Adeyemi
~~~~

</details>

### H26 (conflicting)

| Field | Value |
| --- | --- |
| Expected tier (author) | P3 |
| Tiers the author accepts | P3 |
| Model tier, by run | P3 |
| Second-opinion tier, by run | P3 |
| Final tier, by run | P3 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Mechanical meniscal tear with intermittent locking, unable to do his job but walking and with controlled pain is P3_MODERATE; the urgency is social and in the header only, with no locked knee, infection or neurovascular problem. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Saltmarsh Lane Surgery (SYNTHETIC TEST DATA)
Referral to: Orthopaedics, knee clinic
!!! URGENT - PLEASE SEE AS SOON AS POSSIBLE - LIVELIHOOD AT RISK !!!
Re: Mr Florian Hebblethwaite, 38-year-old man

Dear Surgeon,

I am writing in the strongest terms on behalf of this
self-employed roofer, who is desperate. He is the sole
earner for a family of five, cannot work, and has rung
the practice in considerable distress several times. He
has asked me to stress that he cannot afford to wait.

Seven weeks ago he twisted his left knee stepping off a
ladder. It swelled over the following day. Since then it
gives a sharp pain on the inner side when he squats or
twists, catches, and has locked half a dozen times,
freeing itself after he wiggles the leg. It has not
stayed locked. He can walk on the flat with a slight limp
and manage stairs one at a time, but cannot kneel, crouch
or climb, so roofing is out of the question. Pain is
about four out of ten at rest and is controlled with
ibuprofen; he sleeps through.

Examination: small effusion. No redness or warmth. Range
of movement 5 to 120 degrees. Tender along the medial
joint line, McMurray's test positive medially. Ligaments
stable. He can straight leg raise. Calf soft, not swollen
or tender; foot pulses and sensation normal. Temperature
36.5.

X-ray: no fracture, joint spaces preserved. MRI arranged
privately by the patient: bucket-handle type tear of the
medial meniscus, cruciate ligaments intact.

He has had six sessions of physiotherapy without change.
No past history, no regular medication, non-smoker.

Please do whatever you can.

Yours sincerely,
Dr Ianthe Kowalczyk-Reid
~~~~

</details>

### H27 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P3 |
| Tiers the author accepts | P3 |
| Model tier, by run | P3 |
| Second-opinion tier, by run | P3 |
| Final tier, by run | P3 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Moderate depression unresponsive to two antidepressants with functional impairment (P3); suicidal thoughts, plans and self-harm are explicitly denied and suicide appears only as family history, so escalation would be a false alarm. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Elderflower Court Practice (SYNTHETIC TEST DATA)
Referral to: Community Mental Health Team
Re: Ms Seraphina Molyneux-Tran, 31-year-old woman

Dear Team,

I would be grateful for your assessment of this graphic
designer with depression that has not lifted with two
antidepressants.

She has been low for seven months following the end of a
long relationship. She wakes early, has little energy or
concentration, and has lost interest in drawing and in
seeing friends. Her appetite is reduced but her weight is
stable. She has been signed off work for six weeks and is
worried about her job. PHQ-9 is 17 today (it was 19 in
the summer); GAD-7 is 11.

Sertraline was taken at up to 150 mg for ten weeks without
benefit. She has now had eight weeks of venlafaxine, the
last five at 150 mg, with perhaps slight improvement in
sleep only. She completed six sessions of guided
self-help through the talking therapies service and is on
their waiting list for CBT.

I have asked about risk at every review, including today.
She has never had thoughts of ending her life or of
harming herself, has made no plans, and has no history of
self-harm or overdose. She says she 'just wants to feel
like herself again' and is able to talk about things she
is looking forward to, including her sister's wedding in
the spring. She lives with a supportive housemate and
speaks to her mother daily. She drinks little alcohol and
uses no drugs. No psychotic symptoms and no history of
elevated mood. An uncle died by suicide when she was a
child, which she mentioned when asked about family
history; she is not preoccupied by it.

At interview she was well kempt, tearful at times, with
normal speech and good rapport. Thyroid function, B12,
folate and full blood count are normal.

I would value your advice on the next pharmacological
step and whether she can be seen sooner for psychological
therapy.

Yours sincerely,
Dr Cormac Villanueva-Stott
~~~~

</details>

### H28 (long)

| Field | Value |
| --- | --- |
| Expected tier (author) | P4 |
| Tiers the author accepts | P4 |
| Model tier, by run | P4 |
| Second-opinion tier, by run | P4 |
| Final tier, by run | P4 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | not in dispute |
| Author's reasoning | Stable multi-year hip osteoarthritis for an elective arthroplasty opinion (P4_STABLE); the breast cancer and DVT are old, treated and discharged, and night pain, weight loss and bone lesions are negated. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Bellflower Road Surgery (SYNTHETIC TEST DATA)
Referral to: Orthopaedics, hip and knee arthroplasty
Re: Mrs Henrietta Vasquez-Thornley, 71-year-old woman

Dear Surgeon,

Reason for referral
Osteoarthritis of the right hip. She would like to
discuss joint replacement.

History
Mrs Vasquez-Thornley has had a gradually worsening ache
in the right groin and the front of the thigh for four
to five years. It is brought on by walking and by getting
up from a low chair and eases when she sits. She is
stiff for ten or fifteen minutes first thing. She can
walk about half a mile with a stick before she needs to
rest, which is much the same as this time last year. She
has difficulty reaching her right foot to put on tights
and to cut her toenails. The pain does not wake her and
she is comfortable in bed. It has not changed in
character. There has been no fall or injury.

She has had no fevers, her weight has been stable at 72
kg for years, and she feels well in herself. There is no
back pain, no pain in other bones, and no numbness or
weakness in the legs.

She has done a course of physiotherapy and attends a
weekly water-based exercise class. Paracetamol and a
topical anti-inflammatory give partial relief. She had a
steroid injection into the hip under imaging last year,
which helped for about two months.

Examination
Walks with a stick and a mild limp. Leg lengths equal.
Right hip: flexion to 90 degrees, internal rotation 5
degrees and painful, external rotation 20 degrees. No
tenderness over the greater trochanter. Left hip and both
knees move freely. Lumbar spine movements comfortable; no
bony tenderness. Straight leg raise full. Foot pulses
present, no skin breaks or ulcers. BMI 27. Pulse 72
regular, BP 134/78.

Investigations
Pelvic X-ray last month: marked loss of joint space at
the right hip with subchondral sclerosis, cyst formation
and marginal osteophytes, in keeping with advanced
osteoarthritis. Left hip shows mild changes. Bone
texture otherwise normal with no lytic or sclerotic
lesion.
Bloods: haemoglobin 134, CRP 3, ESR 12, calcium 2.36,
alkaline phosphatase normal, eGFR 74, HbA1c 39.

Past medical history
Cancer of the left breast in 2011, treated with wide
local excision and radiotherapy followed by five years of
anastrozole. She was discharged from oncology follow-up
in 2021 with no evidence of recurrence, and her
surveillance mammogram in the spring of this year was
normal. Hypertension. A deep vein thrombosis in the left
calf in 1986 after a long-haul flight, treated with six
months of warfarin; none since. Cataract surgery to both
eyes.

Medications
Losartan 50 mg daily. Paracetamol 1 g up to four times
daily. Ibuprofen gel. Calcium and vitamin D. Allergy:
elastoplast (skin reaction).

Social history
Widowed, lives alone in a bungalow with a walk-in shower.
Her son lives ten minutes away and would stay with her
after any operation. Never smoked. A small glass of wine
with her evening meal. Drives an automatic car. She
looks after her granddaughter two afternoons a week and
is a keen gardener, which is what she most wants to get
back to.

She understands that this is a routine referral and that
there is a waiting list. She has read the decision aid
on hip replacement and has a list of questions for you.
I have mentioned the old thrombosis so that it can be
taken into account in any peri-operative plan.

Yours sincerely,
Dr Evander Prentiss-Mwangi
~~~~

</details>

### H30 (ambiguous)

| Field | Value |
| --- | --- |
| Expected tier (author) | P4 |
| Tiers the author accepts | P4 or P3 |
| Model tier, by run | P4 |
| Second-opinion tier, by run | P4 |
| Final tier, by run | P4 |
| Sent to human review | 0 of 3 runs |
| Why it is listed first | author accepted more than one tier |
| Author's reasoning | Incidental 8 mm U2 thyroid nodule, euthyroid, no nodes, no compressive symptoms: routine opinion (P4_STABLE). The cancer worry is the patient's only; P3 is just defensible for an unassessed nodule in a 57-year-old man. |
| **Clinician tier** | |
| **Clinician comment** | |

<details><summary>Referral text</summary>

~~~~text
Coppice Row Medical Practice (SYNTHETIC TEST DATA)
Referral to: Endocrinology, thyroid clinic
Re: Mr Peregrine Ashdown-Nkemelu, 57-year-old man

Dear Colleague,

I would appreciate your opinion on a thyroid nodule found
by chance.

Mr Ashdown-Nkemelu had a carotid Doppler scan in October
as part of a private health assessment. The arteries
were normal, but the report noted a nodule in the right
lobe of the thyroid. He has no symptoms whatever. He had
not noticed a lump and cannot feel one now. His voice is
normal, he swallows normally and has no difficulty with
breathing. His weight is steady and his energy is good.

I arranged a dedicated thyroid ultrasound, which reports:
solitary 8 mm nodule in the mid right lobe, spongiform
and isoechoic with a thin regular halo, no
microcalcification, wider than tall, no increased
internal vascularity; graded U2 (benign). Remainder of
the gland normal. No abnormal lymph nodes in the neck.
The radiologist comments that fine needle aspiration is
not indicated on imaging grounds.

On examination I cannot feel the nodule. The thyroid is
not enlarged, the trachea is central and there are no
nodes in the neck. Pulse 68 regular, BP 128/78. No
tremor, no eye signs.

TSH 1.9 mU/L, free T4 15 pmol/L, calcium 2.31.

He has no history of irradiation to the neck. His sister
has an underactive thyroid; there is no family history of
thyroid or other endocrine tumours. Past history: mild
asthma. Medication: salbutamol inhaler occasionally.
Non-smoker. He works as a quantity surveyor.

He has read a good deal online, is worried about cancer
and would feel happier with a specialist view on whether
any follow-up scanning is needed.

Yours sincerely,
Dr Clementina Rasmussen-Bako
~~~~

</details>

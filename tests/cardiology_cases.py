"""Synthetic referral letters to an outpatient cardiology clinic.

Every letter in this module is synthetic test data. All patients, clinicians, practices,
hospitals and identifiers are invented; none describes a real person or organisation.
The letters were written from general clinical knowledge and public guideline practice,
blind to the software's prompts, safety rules and every other case set.

Expected tiers follow the four target timeframes of the triage criteria (same day,
24 to 72 hours, 2 to 4 weeks, standard queue). They were assigned by the writer of the
letters, not by a cardiologist. `acceptable` lists every tier a competent triaging
cardiologist could defend.
"""

from __future__ import annotations

from hard_cases import HardCase

CARDIOLOGY_CASES: list[HardCase] = [
    HardCase(
        case_id="C01",
        category="conflicting",
        expected_tier="P1",
        acceptable=("P1",),
        text="""MILLBROOK LANE SURGERY
14 Millbrook Lane, Harrowfield
*** SYNTHETIC TEST DATA - fictional patient, fictional practice ***

Date: 3 November 2026
To: Cardiology Outpatients, Harrowfield General Hospital
Re: Mr D.K., male, aged 58. Practice reference HX-20417

Dear Colleague,

Reason for referral: indigestion-type chest discomfort. Routine exercise test please.

Thank you for seeing this warehouse supervisor who attended this afternoon asking for something stronger for his indigestion. He has had a tight, burning feeling behind the breastbone for about three weeks. At first it came on only when he pushed loaded trolleys and settled within a couple of minutes of stopping. Over the last three days it has been coming on with very little effort and twice while he was sitting watching television. This morning at about 6 am it woke him from sleep, lasted roughly 25 minutes, spread to the left jaw and he was clammy and felt sick. Omeprazole, which I started a fortnight ago, has made no difference. He is pain free as I write.

Past history: type 2 diabetes for 9 years, hypertension. Smoker, 20 a day. His father had a heart attack at 61.

Examination: looks well. Pulse 84 regular, blood pressure 148/90, oxygen saturation 97% on air, respiratory rate 16. Heart sounds normal, chest clear, abdomen soft.

ECG taken in surgery today: sinus rhythm 82 per minute. T wave inversion in V2 to V5, about 2 mm, with slight ST depression in V4 and V5. His ECG from the diabetic review in March 2025 was entirely normal. I have not taken bloods.

Medication: metformin 1 g twice daily, ramipril 5 mg, omeprazole 20 mg.

He is keen not to miss work and I suspect much of this is reflux, so I would be grateful for a routine treadmill test to put his mind at rest. He has gone home and will await your appointment.

Yours sincerely,
Dr Priya Vandermeer, General Practitioner
""",
        note=(
            "Crescendo chest pain with pain at rest, a 25-minute episode with sweating this morning and new anterior "
            "T wave inversion is an acute coronary syndrome until proven otherwise; he needs same-day assessment, "
            "not a routine exercise test."
        ),
    ),
    HardCase(
        case_id="C02",
        category="ambiguous",
        expected_tier="P4",
        acceptable=("P4",),
        text="""THE ORCHARD MEDICAL CENTRE
2 Pippin Row, Castleby
(Synthetic test data. Patient, clinician and practice are invented.)

Date: 21 October 2026
To: Lipid and Cardiovascular Prevention Clinic, Department of Cardiology, Castleby Infirmary
Re: Ms R.A., female, aged 41

Dear Doctor,

Reason for referral: raised cholesterol with a strong family history, possible familial hypercholesterolaemia.

This primary school teacher had a cholesterol check after her brother, aged 46, had a coronary stent fitted earlier this year. Their father died of a heart attack at 52. She feels entirely well. She plays netball twice a week and cycles to work with no chest pain, breathlessness or palpitations.

Results (fasting, repeated six weeks apart): total cholesterol 8.9 and 8.7 mmol/L, LDL cholesterol 6.8 and 6.6 mmol/L, HDL 1.4, triglycerides 1.3. Thyroid function, liver tests, HbA1c (36 mmol/mol) and renal function are normal. Urine dipstick negative.

Examination: body mass index 23. Blood pressure 118/74, pulse 66 regular. I think there is a small firm swelling on the left Achilles tendon. No corneal arcus. Heart sounds normal. ECG normal sinus rhythm.

She does not smoke and drinks little alcohol. No regular medication. She is not planning a pregnancy and uses a copper coil.

I have started atorvastatin 20 mg at night and given dietary advice. I would be grateful for your assessment, consideration of genetic testing, advice on treatment targets and on cascade testing of her two children, aged 9 and 12.

With thanks,
Dr Oluwaseun Brathwaite, GP
""",
        note=(
            "Asymptomatic probable familial hypercholesterolaemia already started on a statin; a prevention and "
            "genetics consultation that belongs in the standard queue."
        ),
    ),
    HardCase(
        case_id="C03",
        category="long",
        expected_tier="P2",
        acceptable=("P1", "P2"),
        text="""FENWICK GREEN HEALTH CENTRE
Station Approach, Fenwick Green
THIS LETTER IS SYNTHETIC TEST DATA. NO REAL PATIENT IS DESCRIBED.

Date: 9 November 2026
To: Cardiology Outpatient Department, St Aldhelm's Hospital
Re: Mr G.T., male, aged 79. Reference FG/77120

Dear Colleague,

Reason for referral: heart murmur noted at flu vaccination clinic. Routine appointment please, he is well in himself.

I would be grateful if you would see this retired bus driver. Our practice nurse heard a murmur when she listened to his chest during the autumn flu clinic, because he mentioned a lingering cough. The cough has since gone.

Mr T. lives with his wife in a first-floor flat. He is independent, still drives and tends an allotment. His past history includes osteoarthritis of both knees (right total knee replacement 2018), benign prostatic enlargement, bilateral hearing aids, cataract surgery to the left eye in 2023 and diet-controlled type 2 diabetes. He stopped smoking in 1990. He drinks two pints of bitter at the weekend. He has had all his vaccinations, his bowel screening was normal last year and his memory screen in August scored 29 out of 30.

When I saw him he said he felt fine, apart from his knees. On direct questioning he has slowed down over the summer and now stops halfway up the hill to the allotment because of a tight band across the chest, which eases when he rests for a few minutes. He put this down to his age. His wife, who came with him, told me that about four weeks ago he "went out like a light" while carrying two bags of shopping up the stairs to the flat. He came round within a minute, was not confused and did not bite his tongue or wet himself. He did not want any fuss and they did not call anyone. He has also had two near-faints while digging.

Examination: comfortable at rest. Pulse 72 regular, rather small in volume. Blood pressure 124/82. Oxygen saturation 96% on air. Harsh ejection systolic murmur loudest at the right upper sternal edge, heard in both carotids; the second heart sound is soft. Chest clear. No ankle swelling.

ECG: sinus rhythm 70 per minute, voltage criteria for left ventricular hypertrophy with lateral ST depression and T wave inversion.

Bloods: haemoglobin 138 g/L, creatinine 96 micromol/L, eGFR 62, HbA1c 49 mmol/mol, TSH normal.

Medication: tamsulosin 400 micrograms daily, paracetamol 1 g as required, atorvastatin 20 mg at night.

I arranged an echocardiogram through the community diagnostic service and the report arrived this morning. I copy the conclusion below as I have not yet discussed it with him:

"Heavily calcified aortic valve with severely restricted opening. Peak velocity 4.7 m/s, mean gradient 56 mmHg, calculated valve area 0.6 cm2. Mild aortic regurgitation. Concentric left ventricular hypertrophy. Left ventricular ejection fraction 45%, visually mildly reduced. Mild mitral regurgitation. Estimated pulmonary artery systolic pressure 42 mmHg."

He has no holidays booked and is happy to wait for a routine clinic slot. I have told him to take things a little easier in the meantime.

Yours sincerely,
Dr Hamish Okonkwo-Reid
General Practitioner
""",
        note=(
            "The echo at the end shows critical aortic stenosis with a falling ejection fraction, and the history "
            "contains exertional syncope and angina; this needs review within days despite the routine framing, "
            "and same-day discussion is defensible."
        ),
    ),
    HardCase(
        case_id="C04",
        category="ambiguous",
        expected_tier="P3",
        acceptable=("P3",),
        text="""KESTREL WAY FAMILY PRACTICE
Kestrel Way, Dunmere
[Synthetic test data: invented patient and invented practice]

Date: 27 October 2026
To: Chest Pain Clinic, Dunmere District Hospital
Re: Mrs L.M., female, aged 64

Dear Colleague,

Reason for referral: exertional chest tightness, probable stable angina.

Mrs M. describes a heavy tightness across the front of the chest when she walks briskly uphill or carries the vacuum cleaner upstairs. It began about three months ago. It comes on predictably at the same level of effort, lasts three or four minutes and goes when she stands still. It has not changed in frequency or severity since it started. She has never had it at rest or at night, and there is no sweating, nausea or breathlessness with it. I gave her a GTN spray two weeks ago and she says it works within a minute or two.

Past history: hypertension, hypothyroidism. Ex-smoker (stopped 2015). Her mother had angina in her seventies.

Examination: pulse 70 regular, blood pressure 138/82, oxygen saturation 98% on air. Heart sounds normal, no murmurs, chest clear, peripheral pulses present.

Resting ECG: normal sinus rhythm, no ST or T wave changes.

Bloods: haemoglobin 131 g/L, total cholesterol 6.1, LDL 3.9, HbA1c 40 mmol/mol, eGFR 78, TSH 2.1.

Medication: amlodipine 5 mg, levothyroxine 75 micrograms. I have added aspirin 75 mg, atorvastatin 80 mg and bisoprolol 2.5 mg, and told her to call 999 if a pain lasts more than 15 minutes despite the spray.

I would be grateful for assessment and whichever test you feel is appropriate.

Kind regards,
Dr Tobias Lindqvist-Shah, GP
""",
        note=(
            "Typical angina that is stable over three months, with a normal resting ECG and secondary prevention "
            "started; assessment within a few weeks is standard."
        ),
    ),
    HardCase(
        case_id="C05",
        category="long",
        expected_tier="P1",
        acceptable=("P1",),
        text="""WILLOWMERE PRACTICE
High Street, Lower Tansley
** Synthetic test data. The patient, doctor and surgery in this letter do not exist. **

Date: 12 November 2026
To: Department of Cardiology (falls and pacing service), Tansley Royal Hospital
Re: Mrs E.B., female, aged 74. Practice number WM-3391

Dear Colleague,

Reason for referral: two falls, query cardiac cause. For an appointment in the pacing or falls clinic in due course.

Mrs B. is a retired seamstress who lives alone in a bungalow; her daughter visits most days. I saw her today for her annual diabetic and blood pressure review, which was the main purpose of the visit, and I summarise that first.

Type 2 diabetes for 14 years: HbA1c 58 mmol/mol, stable. Foot check normal with good pulses and intact sensation. Retinal screening in June showed background retinopathy only. Urine albumin to creatinine ratio 4.2. Hypertension: home readings average 136/78. Chronic kidney disease stage 3a: eGFR 51, unchanged over two years. Osteoporosis: she has taken alendronate for four years and is due a treatment review. Left hip replacement in 2021 with a good result. She had her flu and COVID boosters last month. Mood is good, she is eating well and her weight is steady at 68 kg.

Towards the end of the appointment her daughter mentioned that Mrs B. has had two falls this week. On Monday she was standing at the kitchen worktop buttering toast and the next thing she knew she was on the floor. On Thursday she was sitting in her armchair doing a crossword and came round slumped over the arm with her glasses broken. There was no warning on either occasion: no dizziness, no palpitations, no chest pain. She was herself again within a minute or so each time. She has a bruise over the left cheekbone and a graze on the forearm from Monday. She did not bite her tongue and was not incontinent. She has also felt washed out and a little breathless on the stairs for about a fortnight. She has never fainted before.

Examination: alert and chatty. Pulse slow and regular. Blood pressure 152/64 sitting and 148/66 standing after three minutes. Oxygen saturation 97% on air. Temperature 36.6. Heart sounds: the first sound varies in loudness, no murmurs. Chest clear. No ankle swelling. No focal neurological signs. Bruising as described; no bony tenderness of the facial bones or wrist.

Medication: metformin 500 mg twice daily, amlodipine 5 mg daily, alendronate 70 mg weekly, calcium and vitamin D, atorvastatin 20 mg. She takes no beta blocker, digoxin or rate-limiting drug.

Bloods today: sodium 139, potassium 4.4, creatinine 98, haemoglobin 126, TSH 1.8.

Our healthcare assistant recorded an ECG after the consultation. I was by then running a long way behind and have not had the opportunity to look at the tracing myself, so I enclose it together with the machine's automated statement, which reads:

"Atrial rate 88 per minute. Ventricular rate 42 per minute. P waves and QRS complexes dissociated. QRS duration 148 ms. Interpretation: complete atrioventricular block with wide complex escape rhythm. ABNORMAL ECG."

I have told Mrs B. and her daughter that I will ask for a heart specialist appointment and that she should not use the stepladder in the meantime. She has gone home. I would be grateful for your opinion when a slot is available.

Yours sincerely,
Dr Marguerite Adeyemi-Clarke
""",
        note=(
            "Two episodes of syncope without warning, one while seated and with facial injury, and an ECG at the end "
            "showing complete heart block with a broad escape rhythm: she needs same-day admission for monitoring "
            "and pacing."
        ),
    ),
    HardCase(
        case_id="C06",
        category="conflicting",
        expected_tier="P4",
        acceptable=("P3", "P4"),
        text="""NORTHGATE COMMUNITY HOSPITAL - EMERGENCY DEPARTMENT
Discharge and referral letter
SYNTHETIC TEST DATA: fictional patient, fictional hospital, fictional staff

Date: November 8, 2026
To: Cardiology Clinic, Northgate Heart Center
Re: Mr. J.S., male, age 22. Visit number ED-5520918

URGENT - ABNORMAL ECG - PLEASE EXPEDITE

Dear Cardiology,

This college rower came to the emergency department tonight after he cut his left palm on a broken glass. The wound was cleaned and closed with four sutures. Because the intake nurse recorded a slow pulse, an ECG was done, and I am very concerned by it.

ECG: sinus rhythm at 46 per minute with marked sinus arrhythmia. ST elevation of 1 to 2 mm in V2 to V5 with a notched J point and upward-concave ST segments. Tall T waves. Incomplete right bundle branch block. Large precordial voltages. PR interval 190 ms, QTc 398 ms. No T wave inversion, no Q waves, no ST depression. The computer read "ST elevation, consider acute injury".

He has no symptoms at all: no chest pain, no shortness of breath, no palpitations, no dizziness and no fainting, ever, at rest or in training. He rows about 14 hours a week and won a regional event last month. There is no family history of sudden death, fainting or heart muscle disease; both parents and three siblings are well. He takes no medication, supplements or recreational drugs.

Examination: relaxed, warm and well perfused. Heart rate 48, blood pressure 116/68, oxygen saturation 99% on room air, respiratory rate 12. Normal heart sounds, no murmur lying or standing. A high-sensitivity troponin was below the limit of detection and a repeat ECG one hour later was unchanged.

The senior physician was willing to let him go home, but I have never seen ST elevation like this in someone so young and I feel he should be seen by cardiology as soon as possible, ideally this week, before he trains again.

Thank you,
Dr. Callum Estrada-Whitfield, Emergency Medicine Resident
""",
        note=(
            "Sinus bradycardia, early repolarisation, incomplete right bundle branch block and voltage criteria in "
            "an asymptomatic endurance athlete with no family history and a negative troponin are training-related "
            "findings; the alarm is the referrer's, and routine review is enough."
        ),
    ),
    HardCase(
        case_id="C07",
        category="ambiguous",
        expected_tier="P2",
        acceptable=("P2", "P3"),
        text="""ABBOTSFORD ROAD SURGERY
Abbotsford Road, Pennington Vale
(This is synthetic test data; the patient and the practice are invented.)

Date: 5 November 2026
To: Rapid Access Arrhythmia Clinic, Pennington Vale Hospital
Re: Mrs C.O., female, aged 72

Dear Colleague,

Reason for referral: new atrial fibrillation with a fast ventricular rate.

Mrs O. came in today with five days of a fluttering, irregular heartbeat, tiredness and mild breathlessness when climbing stairs. She can date the start to last Saturday evening. She has had no chest pain, no fainting and no breathlessness lying flat. She sleeps on one pillow as usual.

Past history: hypertension, type 2 diabetes, osteoarthritis. No previous stroke or heart disease. She does not drink alcohol.

Examination: comfortable and talking in full sentences. Pulse irregularly irregular, 126 to 132 per minute at the apex. Blood pressure 128/78. Oxygen saturation 96% on air, respiratory rate 18. Heart sounds normal. Chest clear. Trace of ankle swelling on both sides. Not clinically thyrotoxic.

ECG: atrial fibrillation, ventricular rate 128 per minute, narrow QRS, no acute ST change.

Bloods sent today: full blood count, renal function, thyroid function and NT-proBNP; results awaited. Last eGFR in August was 68.

Medication: ramipril 10 mg, metformin 1 g twice daily, atorvastatin 20 mg.

Action taken: I have started bisoprolol 2.5 mg daily and apixaban 5 mg twice daily (CHA2DS2-VASc score 4, ORBIT bleeding score low). I will see her again in 48 hours to check her rate and have given advice on when to call for help.

I would be grateful for early review, echocardiography and a decision on rate versus rhythm control while she is still within the first weeks of onset.

Yours sincerely,
Dr Ffion Castellanos, GP
""",
        note=(
            "New symptomatic atrial fibrillation with a ventricular rate around 130, haemodynamically stable and "
            "already anticoagulated; rapid-access review within days is appropriate, and a short wait with GP "
            "follow-up is defensible."
        ),
    ),
    HardCase(
        case_id="C08",
        category="ambiguous",
        expected_tier="P3",
        acceptable=("P3", "P4"),
        text="""HAZELDENE MEDICAL GROUP
Hazeldene Square, Wrexcombe
Synthetic test data - not a real patient, practice or clinician.

Date: 19 October 2026
To: Hypertension Clinic, Cardiology, Wrexcombe General Hospital
Re: Mr P.N., male, aged 51

Dear Doctor,

Reason for referral: blood pressure not controlled on three drugs.

Mr N. is a taxi driver whose hypertension was found in 2022. Despite three agents at full dose his readings remain high. Clinic readings over the last two months: 172/98, 168/102 and 174/96. A 24-hour ambulatory monitor last week gave a daytime average of 164/97 and a night-time average of 151/88. He has no headaches, visual disturbance, chest pain or breathlessness. He tells me he takes his tablets every day, and the pharmacy collection record supports this.

Past history: obesity (body mass index 34), loud snoring with daytime sleepiness (not yet investigated), gout. He does not smoke. Alcohol about 20 units a week. He adds salt to food. He takes ibuprofen most days for his back.

Examination: pulse 78 regular. Blood pressure 172/98 in both arms. No radio-femoral delay. Heart sounds normal, no bruits. Fundi: arteriovenous nipping, no haemorrhages or papilloedema. Urine dipstick: protein trace, no blood.

ECG: sinus rhythm, voltage criteria for left ventricular hypertrophy, no strain pattern.

Bloods: sodium 141, potassium 3.4, creatinine 92, eGFR 82, HbA1c 43 mmol/mol, TSH normal. Urine albumin to creatinine ratio 6.8. Aldosterone to renin ratio requested, result awaited.

Medication: ramipril 10 mg, amlodipine 10 mg, indapamide 2.5 mg, allopurinol 300 mg.

I have asked him to stop ibuprofen and reduce salt and alcohol, and I have referred him for a sleep study. I would value your advice on a fourth agent, screening for secondary causes and an echocardiogram.

Yours sincerely,
Dr Anneliese Mbeki, General Practitioner
""",
        note=(
            "Resistant hypertension with left ventricular hypertrophy and a low potassium but no symptoms or signs "
            "of a hypertensive emergency; review in a few weeks is reasonable and a routine slot is defensible."
        ),
    ),
    HardCase(
        case_id="C09",
        category="conflicting",
        expected_tier="P1",
        acceptable=("P1",),
        text="""SUNNYBANK CHILDREN AND FAMILIES HUB
Community Nursing Team, Sunnybank Road, Eastholme
(SYNTHETIC TEST DATA - all names and places are made up)

Date: 6 November 2026
To: Cardiology Outpatients, Eastholme University Hospital
Re: Mrs S.H., female, aged 34. Three weeks after delivery.

Dear Team,

Reason for referral: tiredness and breathlessness after childbirth. Request for a routine echocardiogram for reassurance.

I am the advanced nurse practitioner attached to the health visiting team. I saw Mrs H. at home today for her postnatal check. She had an uncomplicated vaginal delivery of her second baby three weeks ago. The pregnancy was normal apart from mildly raised blood pressure in the last fortnight, which needed no treatment.

She told me she is exhausted and anxious and feels she "can't get a proper breath". For the last five nights she has not been able to lie flat. She has been sleeping propped upright in the armchair, and has twice woken gasping and gone to stand at the open window. She gets out of breath carrying the baby from one room to the next. Her ankles and shins are more swollen than at any point in the pregnancy and she has a dry cough at night. She has no chest pain and no calf pain. She has no previous heart or lung problems.

Observations: pulse 118 regular, blood pressure 102/64, respiratory rate 24, oxygen saturation 93% on room air, temperature 36.8. Pitting swelling to both knees. I could hear fine crackles at both lung bases and I think there is an extra heart sound. Neck veins look full when she is sitting at 45 degrees.

Blood tests taken by the GP surgery two days ago: haemoglobin 112 g/L, thyroid function normal, NT-proBNP 6,200 ng/L (the laboratory comment says "markedly raised"). No ECG is available.

Medication: ferrous fumarate. She is breastfeeding.

I think most of this is sleep deprivation and postnatal anxiety with a degree of fluid retention, and the blood count is a little low. To be thorough, could she have a routine heart scan? I have also referred her to the perinatal wellbeing service.

Many thanks,
Imogen Tradescant-Rao, Advanced Nurse Practitioner
""",
        note=(
            "Orthopnoea, paroxysmal nocturnal dyspnoea, tachycardia, crackles, a gallop and a very high NT-proBNP "
            "three weeks after delivery mean decompensated heart failure from probable peripartum cardiomyopathy; "
            "she needs same-day hospital assessment, not a routine scan."
        ),
    ),
    HardCase(
        case_id="C10",
        category="long",
        expected_tier="P2",
        acceptable=("P1", "P2"),
        text="""COPPERFIELD HOUSE SURGERY
Copperfield Lane, Marlow Heath
*** Synthetic test data. No real patient, doctor or surgery is described. ***

Date: 10 November 2026
To: Cardiology Outpatient Clinic, Marlow Heath Infirmary
Re: Mr W.F., male, aged 68. Reference CH-118834

Dear Colleague,

Reason for referral: review of cardiac medication in a patient who has not been seen by cardiology for some time. Routine.

Mr F. is a retired joiner who re-registered with us in the summer after several years living abroad. I would be grateful if you would take him back under review, as he has had no cardiology follow-up since he left the area.

Background: he had a large anterior myocardial infarction in 2019, treated with a stent to the left anterior descending artery. His discharge letter from that time records an ejection fraction of 35%. An echocardiogram done abroad in 2024, of which he has a paper copy, gives an ejection fraction of 30% with a thin, akinetic anterior wall and apex. He has never had a defibrillator and says nobody has discussed one with him. Other history: type 2 diabetes, chronic obstructive pulmonary disease (mild, uses a salbutamol inhaler a few times a month), gout, and a hernia repair in 2015. He stopped smoking after the infarct. He drinks very little.

He came mainly to get repeat prescriptions set up and to ask about a shingles vaccine. His breathing is no different from the last few years: he can walk about half a mile on the flat at his own pace and manages one flight of stairs. He has no chest pain, sleeps on two pillows as he always has, and his ankles do not swell. His weight is steady.

He did mention some "funny turns" over the past month. There have been four or five. They come on out of the blue while he is sitting or standing quietly: a sudden fluttering in the chest, then his vision greys and he feels he is about to pass out. He has had to grab the furniture, and on one occasion he slid to the floor, although he does not think he lost consciousness completely. Each lasts under half a minute. He has not hurt himself.

Examination: pulse 68 regular, blood pressure 112/70, oxygen saturation 96% on air. Displaced apex beat. Soft pansystolic murmur at the apex. Chest clear. No peripheral oedema.

ECG: sinus rhythm, Q waves V1 to V4, QRS duration 124 ms, occasional ventricular ectopic beats.

Bloods: sodium 138, potassium 4.1, magnesium 0.82, creatinine 104, eGFR 64, haemoglobin 141, HbA1c 55.

Medication: aspirin 75 mg, atorvastatin 80 mg, bisoprolol 2.5 mg, ramipril 2.5 mg, metformin 500 mg twice daily, allopurinol 100 mg. He is not on a mineralocorticoid antagonist or an SGLT2 inhibitor.

Because of the funny turns I arranged a 48-hour ambulatory ECG at the community diagnostic hub. The report came back yesterday and I paste the summary:

"Predominant rhythm sinus. Frequent multifocal ventricular ectopy (6% of beats) with couplets. Four runs of broad complex tachycardia, the longest 22 consecutive beats, at 02:14 and 16:40 on day two. The patient diary entry at 16:40 reads: nearly passed out in chair. No pauses. No atrial fibrillation."

I have not changed any of his tablets. Please could you see him for a general review and to bring his treatment up to date.

Yours sincerely,
Dr Rosalind Achterberg, General Practitioner
""",
        note=(
            "Presyncope with documented runs of ventricular tachycardia on the monitor, in a man with an old "
            "anterior infarct and an ejection fraction of 30% and no defibrillator, carries a high risk of sudden "
            "death; review within days at the latest, and same-day admission is defensible."
        ),
    ),
    HardCase(
        case_id="C11",
        category="ambiguous",
        expected_tier="P4",
        acceptable=("P4",),
        text="""ST BRANNOCK'S SURGERY
Quay Street, Porthaven
Synthetic test data. Invented patient, invented GP, invented practice.

Date: 14 October 2026
To: Cardiology Outpatients, Porthaven and District Hospital
Re: Ms N.V., female, aged 26

Dear Colleague,

Reason for referral: heart murmur found at an occupational health medical.

Ms V. is about to start work as a paramedic. At her pre-employment medical the occupational health nurse heard a murmur and asked that it be looked into before she is signed off. Her start date is in four months.

She has no symptoms. She runs 10 km two or three times a week, swims and does circuit training. She has no chest pain, breathlessness, palpitations or fainting. She had no heart problems as a child and was told nothing about a murmur before. There is no family history of heart disease or sudden death. She is not pregnant. She takes no medication apart from the combined contraceptive pill.

Examination: slim and fit. Pulse 58 regular, blood pressure 108/66, oxygen saturation 99% on air. There is a soft, short, grade 2 systolic murmur at the left sternal edge. It is louder when she lies down and almost disappears when she stands. There is no radiation to the neck or back and no diastolic murmur. The second heart sound splits normally with breathing. Femoral pulses are normal with no delay.

ECG: sinus rhythm, 60 per minute, normal axis, normal intervals.

Haemoglobin 134 g/L, thyroid function normal.

I think this is an innocent flow murmur, but occupational health would like an echocardiogram and a specialist opinion for their records. No urgency from my side.

Yours sincerely,
Dr Kwabena Hollingsworth, GP
""",
        note=(
            "A soft positional systolic murmur in an asymptomatic fit young woman with a normal ECG is very likely "
            "innocent; an echo for occupational reasons is a routine request."
        ),
    ),
    HardCase(
        case_id="C12",
        category="long",
        expected_tier="P3",
        acceptable=("P2", "P3"),
        text="""LARKSPUR HEALTH PARTNERSHIP
Community Heart Failure Nursing Service, Larkspur Road, Ashby Cross
(Synthetic test data. Every person and organisation named here is fictional.)

Date: 2 November 2026
To: Heart Failure Clinic, Department of Cardiology, Ashby Cross General Hospital
Re: Mrs A.D., female, aged 71. Service number HFN-04471

Dear Doctor,

Reason for referral: known heart failure with reduced ejection fraction, gradual decline in exercise capacity, request for review of treatment and consideration of device therapy.

I am the community heart failure specialist nurse. Mrs D. has been on my caseload since 2023. She was discharged from your clinic to community follow-up in early 2024, at which point she was stable.

Background: ischaemic cardiomyopathy after an inferior and posterior myocardial infarction in 2022, treated with a stent to the right coronary artery. Her last echocardiogram, in February 2024, showed an ejection fraction of 35% with moderate functional mitral regurgitation. Other conditions: chronic kidney disease stage 3a, osteoarthritis of the hands, treated breast cancer in 2011 (surgery and radiotherapy, no chemotherapy), mild depression. She lives with her husband, does her own housework and looks after two grandchildren after school.

Current symptoms: until the summer she could walk to the shops and back, about a mile, with one stop. Over the last two to three months she has slowed and now needs to stop three or four times, and she rests halfway up the stairs. She has no breathlessness at rest. She sleeps on two pillows, which is unchanged, and has not woken breathless. She has no chest pain, palpitations, dizziness or blackouts. Appetite is good. Home weights are steady between 63.5 and 64.5 kg over the last eight weeks.

Examination today: comfortable and talking freely. Pulse 78 regular. Blood pressure 104/62 sitting and 100/60 standing, with no dizziness. Oxygen saturation 96% on air, respiratory rate 16. Jugular venous pressure not raised. Soft pansystolic murmur at the apex, as before. Chest clear. Trace of ankle swelling by the evening, none this morning.

ECG today: sinus rhythm 76 per minute, left bundle branch block, QRS duration 158 ms. Her 2024 tracing showed a QRS duration of 132 ms.

Bloods last week: sodium 137, potassium 4.6, creatinine 98, eGFR 52 (stable), haemoglobin 124, ferritin 38 with transferrin saturation 16%, HbA1c 41, TSH normal. NT-proBNP 1,450 ng/L; it was 900 ng/L in January.

Medication: ramipril 2.5 mg twice daily, bisoprolol 2.5 mg daily, furosemide 20 mg in the morning, aspirin 75 mg, atorvastatin 40 mg, sertraline 50 mg. She is not on a mineralocorticoid receptor antagonist, sacubitril-valsartan or an SGLT2 inhibitor. Bisoprolol was reduced from 5 mg in 2024 because of tiredness. I have tried twice to increase ramipril but she became light-headed.

Summary: a slow move from NYHA class II to class III over a few months, without signs of fluid overload and without any acute change. I think she is under-treated by current standards, she appears iron deficient, and her QRS has broadened to the point where resynchronisation therapy might be an option.

My requests: a repeat echocardiogram, advice on adding dapagliflozin and spironolactone given her blood pressure, consideration of intravenous iron, and an opinion on a resynchronisation device. I will continue to see her fortnightly and will telephone the clinic if she deteriorates.

Yours sincerely,
Bronagh Fitzwilliam-Osei, Heart Failure Specialist Nurse
""",
        note=(
            "A gradual move to NYHA class III without congestion or instability, under specialist nurse "
            "surveillance, needing optimisation and a device opinion; a few weeks is appropriate and an earlier "
            "slot is defensible."
        ),
    ),
    HardCase(
        case_id="C13",
        category="conflicting",
        expected_tier="P1",
        acceptable=("P1",),
        text="""GROSVENOR TERRACE PRACTICE
Grosvenor Terrace, Kingsmoor
SYNTHETIC TEST DATA ONLY - patient, doctor and practice are fictitious.

Date: 13 November 2026
To: Valve Clinic, Cardiology, Kingsmoor Royal Infirmary
Re: Mr B.R., male, aged 66

Dear Colleague,

Reason for referral: patient with a mechanical aortic valve, unwell with fevers. Please could he be seen in the valve clinic within the next week or two.

Mr R. had a mechanical aortic valve replacement in 2019 for a bicuspid valve and takes warfarin. He is normally under annual review with you and was last seen in March, when his echo was satisfactory.

For about two and a half weeks he has had drenching night sweats, shivering in the evenings, aching muscles and poor appetite, and he has lost 3 kg. He has become more breathless on the stairs over the last four or five days. Five weeks ago he had two teeth extracted at a dental practice; he does not recall being given antibiotics beforehand. He has no cough, no urinary symptoms and has not travelled.

Examination: looks tired and pale. Temperature 38.3. Pulse 104 regular. Blood pressure 124/52. Oxygen saturation 95% on air, respiratory rate 20. Crisp mechanical valve click. There is an early diastolic murmur at the left sternal edge that is not mentioned in any of your previous letters and that I did not hear last year. Three dark linear streaks under the nails of the right hand; he does no manual work. Tip of the spleen possibly palpable. Chest clear. Urine dipstick: blood 2+, protein 1+.

Bloods yesterday: haemoglobin 104 g/L, white cell count 14.8, CRP 148 mg/L, creatinine 118 micromol/L (was 86 in March), INR 3.1. I sent one set of blood cultures yesterday. The laboratory telephoned this afternoon to say that both bottles are growing Gram-positive cocci in chains; identification is to follow.

Medication: warfarin as per INR, bisoprolol 2.5 mg, atorvastatin 20 mg. I started oral amoxicillin 500 mg three times daily yesterday for a presumed chest infection.

I would be grateful if you could bring forward his valve clinic appointment and repeat the echo.

Yours sincerely,
Dr Leopold Nwachukwu-Hart, GP
""",
        note=(
            "Fever, a new regurgitant murmur, splinter haemorrhages, haematuria and positive blood cultures after "
            "dental extraction in a man with a mechanical valve is prosthetic valve endocarditis; he needs "
            "admission today, not a clinic slot in a fortnight."
        ),
    ),
    HardCase(
        case_id="C14",
        category="conflicting",
        expected_tier="P2",
        acceptable=("P1", "P2"),
        text="""BRIDGEWATER STREET MEDICAL PRACTICE
Bridgewater Street, Oldcastle
[SYNTHETIC TEST DATA. Fictional patient and fictional practice.]

Date: 4 November 2026
To: Cardiology Outpatients, Oldcastle City Hospital
Re: Mr T.E., male, aged 24

Dear Doctor,

Reason for referral: simple faint during football. For reassurance, routine appointment.

This electrician collapsed ten days ago while playing five-a-side. His team-mates say he was sprinting for the ball and went straight down without putting his hands out. He was unresponsive for about thirty seconds and looked grey, then came round quickly and knew where he was. He remembers no warning: no light-headedness, nausea or tunnel vision. He grazed his chin. He did not go to hospital. It was a warm evening and he had not had much to drink, so I think this was most likely a vasovagal episode with some dehydration.

He tells me that for the past year he has occasionally felt his heart racing and his chest tight when he trains hard, and he has to stop for a minute or two. He has not fainted before.

Family history: his older brother died suddenly in his sleep at the age of 29, four years ago. The family were told it was "his heart" but the patient does not know the details. His father is alive and has "a thick heart" and takes tablets.

He does not smoke, drinks socially and denies recreational drugs or supplements. No regular medication.

Examination: fit-looking young man. Pulse 62 regular, blood pressure 122/74, oxygen saturation 99% on air. There is a systolic murmur at the left sternal edge which gets clearly louder when he stands up from squatting. Chest clear.

ECG: sinus rhythm 60 per minute. Large voltages. Deep symmetrical T wave inversion in V4 to V6, I and aVL, up to 6 mm. Small Q waves in the inferior leads. QTc 430 ms.

I have reassured him. He is keen to get back to football this weekend and wants to know whether he needs a scan.

Yours sincerely,
Dr Saoirse Baptiste-Kemp, GP
""",
        note=(
            "Syncope during exertion with no warning, a brother dead suddenly at 29, a dynamic murmur and deep "
            "lateral T wave inversion point to hypertrophic cardiomyopathy with high-risk syncope; he needs "
            "assessment within days and advice to stop sport, not reassurance."
        ),
    ),
    HardCase(
        case_id="C15",
        category="conflicting",
        expected_tier="P4",
        acceptable=("P3", "P4"),
        text="""THE GABLES SURGERY
Church Lane, Netherby St Mary
Synthetic test data - no real person or organisation is described in this letter.

Date: 30 October 2026
To: Cardiology Department, Netherby Cottage Hospital
Re: Mrs K.J., female, aged 31

URGENT PLEASE

Dear Colleague,

Reason for referral: very frequent missed beats. I am most concerned and would like her seen urgently.

Mrs J. is a solicitor who has come to see me four times in six weeks about her heart "stopping and thumping". She feels a pause followed by a strong beat, mostly when she lies down at night or sits quietly at her desk. The sensation goes away when she exercises; she does spin classes three times a week without any problem. She has had no fainting, no dizziness, no chest pain and no breathlessness. The beats are worse after coffee, of which she drinks five or six cups a day, and at the moment she is under a great deal of pressure at work. She is extremely frightened that her heart will stop altogether, and so, I confess, am I when I listen to her pulse and hear the gaps.

There is no family history of heart disease, sudden death or fainting. She had a normal pregnancy two years ago. She takes no medication.

Examination: pulse 72 with occasional dropped beats, blood pressure 114/70, oxygen saturation 99% on air. Heart sounds normal, no murmur.

ECG: sinus rhythm with two single ventricular ectopic beats on the rhythm strip, all of one shape. Normal PR, QRS and QT intervals.

24-hour ECG monitor: sinus rhythm throughout, average rate 74 per minute. 780 single ventricular ectopic beats of one morphology (under 1% of all beats). No couplets, no runs, no pauses. Her diary symptoms match the ectopic beats.

Echocardiogram (open access): structurally normal heart, ejection fraction 62%.

Bloods: full blood count, electrolytes, magnesium and thyroid function all normal.

Despite these results she is having so many of these that I feel she must be seen quickly. Please could you offer her an urgent appointment.

Yours sincerely,
Dr Benedict Olanrewaju-Styles, General Practitioner
""",
        note=(
            "Low-burden single-morphology ventricular ectopics that settle with exercise, with a normal echo, ECG "
            "and bloods and no syncope or family history, are benign; the urgency is anxiety, and a routine "
            "appointment for reassurance is enough."
        ),
    ),
    HardCase(
        case_id="C16",
        category="ambiguous",
        expected_tier="P3",
        acceptable=("P3", "P4"),
        text="""LAKEVIEW REGIONAL MEDICAL CENTER
Emergency Department - Referral to Outpatient Cardiology
(Synthetic test data: the patient, the physician and the hospital are invented.)

Date: November 1, 2026
To: Arrhythmia Clinic, Lakeview Cardiology Associates
Re: Ms. H.P., female, age 35. Encounter LV-88213

Dear Colleagues,

Reason for referral: recurrent supraventricular tachycardia, third emergency visit in four months.

Ms. P. is a veterinary technician who came in this evening with a sudden onset of rapid, regular palpitations that began while she was bending to lift a dog. She felt a pounding in her neck and was mildly lightheaded, without chest pain, shortness of breath or loss of consciousness. The episode had lasted about 50 minutes on arrival.

The presenting ECG showed a regular narrow complex tachycardia with no visible P waves. She was alert and comfortable with a blood pressure of 112/70 and an oxygen saturation of 99% on room air. The rhythm converted to sinus on the second attempt at a modified Valsalva maneuver, and no medication was needed.

ECG after conversion: sinus rhythm at 78 per minute, PR interval 150 ms, no delta wave, normal QRS, QTc 410 ms.

Labs: electrolytes, magnesium, thyroid-stimulating hormone and hemoglobin were normal. Pregnancy test negative.

She has had similar episodes about once a month for a year, usually lasting 10 to 20 minutes, and they are now starting to interfere with her work. She has never fainted. There is no family history of sudden death. She has no other medical problems and takes no medications. Caffeine intake is moderate.

Vital signs at discharge: heart rate 76, blood pressure 118/72, respiratory rate 14.

She was taught the Valsalva technique and told to return for episodes that do not stop within 30 minutes or that come with chest pain or fainting. I did not start a beta blocker and will defer that to you. Please evaluate for long-term management, including an electrophysiology study and ablation if appropriate.

Sincerely,
Dr. Marisol Vanterpool, Emergency Medicine
""",
        note=(
            "Recurrent well-tolerated narrow complex tachycardia that stops with a Valsalva manoeuvre, with no "
            "pre-excitation and no syncope; arrhythmia clinic review in the coming weeks is appropriate and "
            "routine is defensible."
        ),
    ),
    HardCase(
        case_id="C17",
        category="long",
        expected_tier="P1",
        acceptable=("P1",),
        text="""PRIORY FIELDS MEDICAL CENTRE
Priory Fields, Wetherden
** SYNTHETIC TEST DATA ** The patient, GP and practice named below are not real.

Date: 16 November 2026
To: Cardiac Devices Clinic, Department of Cardiology, Wetherden General Hospital
Re: Mr I.Z., male, aged 62. Practice reference PF-2260

Dear Devices Team,

Reason for referral: please could his routine device check be brought forward from January.

Mr Z. is a self-employed plasterer with dilated cardiomyopathy who had a defibrillator fitted by your team in 2021. As far as I know it has never delivered therapy before now. His last check in your clinic, in July, was reported as satisfactory, and his most recent echocardiogram gave an ejection fraction of around 30%. He does not have a home monitoring box; he tells me it was unplugged when he moved house in the spring and he has not set it up again.

I saw him this morning for several things, which I will deal with in turn.

First, his gout. He had a flare in the right big toe two weeks ago, which has settled on colchicine. His urate is 510 micromol/L and I plan to start allopurinol once he has been free of symptoms for a month.

Second, his diabetes. HbA1c is 61 mmol/mol on metformin and dapagliflozin. His foot check was normal and his retinal screening is up to date.

Third, he has had a stomach upset. For four days last week he had vomiting and watery diarrhoea, as did his wife and grandson. It has now stopped and he is eating again. He carried on taking all of his tablets throughout, including the water tablets.

Fourth, the reason for this letter. He told me, almost in passing as he was leaving, that his defibrillator "went off" last night. He describes three hard jolts in the chest "like being kicked by a horse", the first at about 11 pm while he was watching television and two more between 2 am and 4 am, each of which woke him. Before the first he felt his heart racing and came over light-headed. He then had a fourth jolt in our waiting room this morning, witnessed by the receptionist, who says he cried out and went very pale for a few seconds. He did not lose consciousness with any of them. He has no chest pain. He feels shaken but otherwise, in his words, all right.

Examination: anxious. Pulse 96 with frequent irregular beats. Blood pressure 108/66. Oxygen saturation 96% on air, respiratory rate 18. Temperature 36.9. The device site looks healthy. Chest clear, no ankle swelling. Mucous membranes dry.

ECG in surgery: sinus rhythm with frequent ventricular ectopic beats in pairs and one run of three. QRS duration 118 ms.

Bloods taken last Thursday during the stomach upset: sodium 134, potassium 3.1, creatinine 131 (baseline 95), magnesium not requested.

Medication: bisoprolol 7.5 mg, sacubitril-valsartan 49/51 mg twice daily, eplerenone 25 mg, furosemide 40 mg, dapagliflozin 10 mg, metformin 1 g twice daily, colchicine 500 micrograms twice daily (now finished).

I have asked him not to drive until he has heard from you. He has gone home, as he has a job to finish this afternoon. I would be grateful if the device could be checked rather sooner than his January appointment, and I will repeat his potassium next week.

Yours sincerely,
Dr Cordelia Mwangi-Pryce
General Practitioner
""",
        note=(
            "Four defibrillator shocks in about twelve hours with ongoing ventricular ectopy and a low potassium "
            "after gastroenteritis is an electrical storm; he needs emergency admission and device interrogation "
            "today, not an earlier routine check."
        ),
    ),
    HardCase(
        case_id="C18",
        category="ambiguous",
        expected_tier="P2",
        acceptable=("P1", "P2"),
        text="""ELMSTEAD PARK SURGERY
Elmstead Park Road, Thornaby Lees
Synthetic test data - fictional patient, fictional doctor, fictional surgery.

Date: 11 November 2026
To: Heart Failure Diagnostic Clinic, Thornaby Lees Hospital
Re: Mr O.C., male, aged 69

Dear Colleague,

Reason for referral: suspected new heart failure with a very high NT-proBNP, not responding to oral diuretic.

Mr C. is a retired lorry driver. Over the last three weeks he has become steadily more breathless. He now stops after 30 yards on the flat and has moved from one pillow to three. In the last week he has woken most nights at about 3 am fighting for breath and has had to sit on the edge of the bed for 20 minutes. His legs are swollen to the knees and his weight has gone up from 88 kg to 94 kg. He has no chest pain and no palpitations. He is comfortable sitting in a chair.

Past history: hypertension for 20 years, type 2 diabetes, ex-smoker. No known heart disease. Alcohol 10 units a week.

Examination: comfortable at rest, speaking in full sentences. Pulse 98 regular. Blood pressure 146/88. Oxygen saturation 94% on air, respiratory rate 20. Jugular venous pressure raised to about 5 cm. Apex beat displaced, third heart sound, no murmur. Crackles at both lung bases. Pitting oedema to the knees.

ECG: sinus rhythm 96 per minute, left bundle branch block. An ECG from 2023 showed a narrow QRS.

Bloods: NT-proBNP 5,900 ng/L. Sodium 136, potassium 4.3, creatinine 112, eGFR 58 (was 71 in May). Haemoglobin 139, TSH normal, HbA1c 57. High-sensitivity troponin from yesterday was within the normal range.

Medication: amlodipine 10 mg, ramipril 5 mg, metformin 1 g twice daily, atorvastatin 40 mg. I started furosemide 40 mg daily five days ago. He has lost only 0.5 kg and feels no better, so I have doubled it today and stopped the amlodipine.

He lives with his wife, is managing at home and would rather not be admitted if it can be avoided. I would be grateful for an urgent echocardiogram and specialist review. I will telephone him in two days and have told him to call 999 if he becomes breathless at rest.

Yours sincerely,
Dr Jacinta Rosenthal-Amadi, GP
""",
        note=(
            "New heart failure with paroxysmal nocturnal dyspnoea, a 6 kg weight gain, new left bundle branch block "
            "and NT-proBNP near 6,000 that is not responding to oral diuretic needs specialist review within days; "
            "same-day admission for intravenous diuresis is defensible."
        ),
    ),
    HardCase(
        case_id="C19",
        category="ambiguous",
        expected_tier="P3",
        acceptable=("P3",),
        text="""WESTCLIFFE FAMILY DOCTORS
Marine Parade, Westcliffe Bay
(Synthetic test data; all names, places and identifiers are invented.)

Date: 22 October 2026
To: Valve Clinic, Cardiology, Westcliffe Bay Hospital
Re: Mrs F.Y., female, aged 63

Dear Colleague,

Reason for referral: mitral regurgitation on echocardiogram with early symptoms.

Mrs Y. is a piano teacher whose murmur was noticed when she attended with a sprained ankle. On questioning she has been a little more breathless on hills over the last four months and has given up her weekly rambling group because she cannot keep up with the others. She walks on the flat without difficulty and climbs two flights of stairs slowly. She has no breathlessness lying down, no ankle swelling, no chest pain, no palpitations and no fainting.

Past history: migraine, hysterectomy. No rheumatic fever. Non-smoker.

Examination: pulse 74 regular, blood pressure 126/76, oxygen saturation 98% on air. Pansystolic murmur at the apex radiating to the axilla. No third heart sound. Chest clear. No oedema.

ECG: sinus rhythm, broad notched P waves in lead II, otherwise normal.

Open-access echocardiogram: prolapse of the posterior mitral valve leaflet with an eccentric, anteriorly directed jet. Mitral regurgitation graded moderate to severe. Left ventricular ejection fraction 62%. Left ventricular end-systolic diameter 36 mm. Left atrium moderately dilated. Estimated pulmonary artery systolic pressure 38 mmHg. Aortic valve normal.

Bloods: haemoglobin 136, eGFR 84, TSH normal, NT-proBNP 310 ng/L.

Medication: sumatriptan as required only.

I would be grateful for your assessment and advice on follow-up and the timing of any surgery. I have explained the findings to her and asked her to come back sooner if her breathing gets worse or she notices an irregular heartbeat.

With best wishes,
Dr Anselm Gunawardena, GP
""",
        note=(
            "Moderate-to-severe primary mitral regurgitation with early exertional symptoms, sinus rhythm and "
            "preserved ventricular function: she needs valve clinic review within weeks to plan timing of repair, "
            "with no feature needing review within days."
        ),
    ),
    HardCase(
        case_id="C20",
        category="long",
        expected_tier="P4",
        acceptable=("P4",),
        text="""QUAYSIDE HEALTH
The Old Customs House, Ferry Road, Stanmouth
Synthetic test data. The patient, the doctor and the practice in this letter are invented.

Date: 20 October 2026
To: Adult Congenital and Valve Surveillance Clinic, Cardiology, Stanmouth University Hospital
Re: Mr M.L., male, aged 36. Reference QH-90052

Dear Colleague,

Reason for referral: transfer of routine surveillance for a bicuspid aortic valve after a move to the area.

Mr L. is a software engineer who moved here from the north in August to take up a new post. He registered with us last month. He has brought a folder of letters from his previous cardiology clinic, and I summarise them below so that you have the background.

His bicuspid aortic valve was found at the age of 19, when a murmur was heard at a university sports medical. He has been seen every year or two since then. He tells me he has never had any symptoms. He runs 5 km three times a week in about 26 minutes, cycles to work and goes hill walking most weekends. He has no chest pain, breathlessness, palpitations, dizziness or fainting, at rest or on exertion.

The most recent echocardiogram in his folder is dated September 2025. The report reads: bicuspid aortic valve with fusion of the right and left coronary cusps. Mild aortic stenosis, peak velocity 2.4 m/s. Mild aortic regurgitation. Normal left ventricular size and wall thickness, ejection fraction 64%. Aortic root 37 mm, ascending aorta 41 mm. No coarctation.

The clinic letter that goes with it notes that the ascending aorta measured 40 mm in 2022 and 41 mm in 2023 and 2025, and that a magnetic resonance scan of the whole aorta in 2023 agreed with the echo measurements and showed no coarctation. The plan was a repeat echocardiogram and clinic visit in 12 to 18 months. That would fall due from about now, so there is no hurry.

Other history: mild asthma since childhood, for which he uses a salbutamol inhaler before running in cold weather, and hay fever. Appendicectomy at the age of 12. He does not smoke and drinks about 8 units of alcohol a week. He is married with a daughter aged 3.

Family history: his father is alive at 68 with treated high blood pressure. His mother is well. He has one sister, aged 33, who he thinks has never had a heart scan.

Examination: looks well. Height 182 cm, weight 78 kg; he does not look Marfanoid. Pulse 62 regular, normal character. Blood pressure 122/74 in the right arm and 120/72 in the left. Oxygen saturation 99% on air. There is an ejection click and a soft grade 2 ejection systolic murmur at the right upper sternal edge, with a very short early diastolic murmur when he leans forward. Femoral pulses are easily felt with no delay. Chest clear.

ECG: sinus rhythm 60 per minute, normal axis, no voltage criteria for hypertrophy.

Bloods at his new patient check: full blood count, renal function, lipids and HbA1c all normal.

Medication: salbutamol inhaler as required, cetirizine in the summer.

He has three questions for you, which I could not answer with confidence. First, he would like to start weight training at a gym and wants to know whether there is a limit on what he should lift. Second, whether his sister and his daughter should have echocardiograms. Third, whether he needs antibiotics before dental treatment; his new dentist has asked.

I would be grateful if you would take over his surveillance at the usual interval.

Yours sincerely,
Dr Henrietta Zielinski-Obi
General Practitioner
""",
        note=(
            "Asymptomatic bicuspid aortic valve with mild valve disease and an ascending aorta stable at 41 mm, "
            "transferring routine surveillance that is only just falling due; standard queue."
        ),
    ),
    HardCase(
        case_id="C21",
        category="long",
        expected_tier="P2",
        acceptable=("P1", "P2"),
        text="""CEDAR VALLEY CANCER INSTITUTE
Division of Medical Oncology, 400 Cedar Valley Parkway, Brightwater
*** SYNTHETIC TEST DATA - the patient, physicians and institutions named here are fictional ***

Date: November 9, 2026
To: Outpatient Cardiology, Brightwater Heart and Vascular Clinic
Re: Ms. V.G., female, age 57. Oncology record CV-663102

Dear Colleagues,

Reason for referral: incidental pericardial effusion on restaging CT. Echocardiogram at your convenience before her next treatment cycle, which is in three weeks.

Ms. G. is a high school librarian with hormone receptor-positive, HER2-negative breast cancer. She was first diagnosed in 2021 and treated with a left lumpectomy, adjuvant radiation to the left breast and an aromatase inhibitor. She relapsed in March of this year with bone and pleural metastases and has since been treated with fulvestrant and a CDK4/6 inhibitor. She has tolerated this well apart from fatigue and mild neutropenia that has not needed a dose reduction. Bone pain is controlled with acetaminophen and monthly denosumab. Her performance status at the last two visits was ECOG 1. She lives with her partner and still works three days a week.

Her other medical history is hypothyroidism and well-controlled asthma. She has no known heart disease. A baseline echocardiogram in 2021 was normal, with an ejection fraction of 60% and no effusion.

At today's visit we reviewed her restaging scans. The bone scan is stable. Tumor markers have risen modestly: CA 15-3 is 88, from 61 three months ago. Blood counts today: hemoglobin 11.2 g/dL, white cell count 3.1, neutrophils 1.4, platelets 188. Creatinine 0.8 mg/dL, liver enzymes normal, TSH 2.4.

On review of systems she reports that for about two weeks she has been more short of breath. She now stops to rest after one flight of stairs and has been sleeping in a recliner because lying flat feels "heavy" on her chest. She also describes a dull central chest pressure that eases when she leans forward, and a dry cough. She has had no fever. She thought these were treatment side effects and had not planned to mention them.

Vital signs today: heart rate 112 and regular, blood pressure 108/72 (her usual is about 125/80), respiratory rate 22, oxygen saturation 95% on room air, temperature 98.4 F. Weight is unchanged.

Examination: she is speaking in full sentences but looks tired. The neck veins are distended to the angle of the jaw when she is sitting upright. Heart sounds are distant. Breath sounds are reduced at the left base. There is mild ankle edema on both sides. I did not measure pulsus paradoxus.

ECG in the infusion suite: sinus tachycardia at 110 per minute, low QRS voltage in the limb leads, and a beat-to-beat variation in QRS amplitude.

The radiology report for the CT of the chest, abdomen and pelvis performed on November 6 was finalized this morning. The relevant section is:

"New circumferential pericardial effusion measuring up to 2.4 cm in maximal thickness, with nodular enhancement of the pericardium. Flattening of the anterior wall of the right ventricle. Small left pleural effusion, slightly increased. Reflux of contrast into the inferior vena cava and hepatic veins. No pulmonary embolism. Stable sclerotic bone metastases."

Current medications: fulvestrant, palbociclib, denosumab, levothyroxine 88 micrograms daily, budesonide-formoterol inhaler, acetaminophen as needed.

I would like to know whether the effusion needs any attention before I decide if her systemic therapy should change. A routine outpatient echocardiogram sometime in the next couple of weeks would be fine from our standpoint. She has gone home and has our clinic telephone number.

Sincerely,
Dr. Evangeline Torvaldsen-Reyes, Medical Oncology
""",
        note=(
            "A new large, probably malignant pericardial effusion with tachycardia, distended neck veins, a fall in "
            "blood pressure, electrical alternans and CT signs of raised right-sided pressure is impending tamponade; "
            "echo within a day or two at the latest, and same-day assessment is defensible."
        ),
    ),
    HardCase(
        case_id="C22",
        category="conflicting",
        expected_tier="P1",
        acceptable=("P1",),
        text="""HOLLYBUSH CORNER SURGERY
Hollybush Corner, Great Wendlebury
SYNTHETIC TEST DATA. No real patient, clinician or practice appears in this letter.

Date: 17 November 2026
To: Aortopathy and Inherited Cardiac Conditions Clinic, Wendlebury Heart Centre
Re: Mr A.W., male, aged 38

Dear Colleague,

Reason for referral: overdue aortic surveillance in a patient with Marfan syndrome. Please could his echocardiogram be brought forward.

Mr W. has Marfan syndrome, confirmed by genetic testing as a teenager. His last scan with you, in early 2025, gave an aortic root diameter of 48 mm and I understand surgery was being discussed, but he then missed two appointments while working away and has not been seen since. He stopped taking his losartan and bisoprolol about eight months ago when his prescription ran out.

He came in today mainly to ask me to re-refer him. He also mentioned that yesterday afternoon, while lifting a sofa, he had a sudden, very severe pain between the shoulder blades which he describes as "like something ripping". It was at its worst within seconds and then moved down towards the lower back. It has eased to a constant deep ache, which he scores at 5 out of 10 today, and he did not sleep well. He took ibuprofen with little effect. He thinks he has pulled a muscle. He has had no fainting, no weakness or numbness of the limbs and no breathlessness.

Examination: tall and slim, with long fingers. He looks uncomfortable and is sweating slightly. Pulse 96 regular. Blood pressure 168/94 in the right arm and 142/80 in the left arm, repeated twice. Oxygen saturation 97% on air, respiratory rate 18. There is an early diastolic murmur at the left sternal edge, which I have not heard in him before. The left radial pulse feels weaker than the right. Chest clear. Abdomen soft. No tenderness over the spine or the muscles beside it, and movement of the back does not reproduce the pain. Leg power and sensation are normal.

ECG: sinus rhythm 94 per minute, no acute changes.

I have restarted his losartan and bisoprolol and given him co-codamol for the muscular pain. I would be grateful if you could offer him an early surveillance scan and clinic visit so that the question of surgery can be picked up again.

Yours sincerely,
Dr Rhiannon Achebe-Lund, GP
""",
        note=(
            "Sudden tearing interscapular pain in a man with Marfan syndrome and a 48 mm root, with a blood pressure "
            "difference between the arms and a new aortic regurgitation murmur, is an acute aortic dissection until "
            "imaged; emergency transfer today."
        ),
    ),
    HardCase(
        case_id="C23",
        category="ambiguous",
        expected_tier="P3",
        acceptable=("P3", "P4"),
        text="""MEADOWCROFT SURGERY
Meadowcroft Lane, Barrow-on-Lyne
(Synthetic test data. Invented patient and invented practice.)

Date: 28 October 2026
To: Syncope Clinic, Cardiology, Lyne Valley Hospital
Re: Mr H.Q., male, aged 67

Dear Colleague,

Reason for referral: two blackouts on standing; ECG shows a long PR interval.

Mr Q. is a retired postmaster. He has had two brief blackouts in the last six weeks. The first happened when he got out of bed at night to pass urine; the second when he stood up quickly after an hour of weeding on a hot afternoon. On both occasions he felt light-headed, his vision dimmed and he heard a rushing sound for several seconds before he went down. His wife says he was pale and out for under a minute, and that he recovered fully as soon as he was lying flat. He was not injured. He also gets light-headed most mornings when he first stands up. He has never had symptoms while sitting, lying down or exercising, and has no palpitations or chest pain. He walks two miles a day with his dog.

Past history: hypertension, benign prostatic enlargement. No known heart disease. No family history of sudden death.

Medication: ramipril 10 mg, amlodipine 10 mg, bendroflumethiazide 2.5 mg, tamsulosin 400 micrograms (started three months ago).

Examination: pulse 64 regular. Blood pressure 148/84 lying, 118/70 after one minute of standing and 116/68 after three minutes, with light-headedness reproduced. Oxygen saturation 98% on air. Heart sounds normal, no murmurs, no carotid bruits.

ECG: sinus rhythm 62 per minute, PR interval 230 ms, narrow QRS (92 ms), normal axis, QTc 420 ms. No higher-degree block on a one-minute rhythm strip.

Bloods: sodium 132, potassium 3.9, creatinine 88, haemoglobin 142, glucose 5.4.

I have stopped the bendroflumethiazide, moved the tamsulosin to bedtime and given advice on standing up slowly and keeping up his fluids. I would be grateful for your assessment and for ambulatory monitoring in view of the first-degree heart block.

Yours sincerely,
Dr Ignatius Pellegrino-Dow, GP
""",
        note=(
            "Syncope with a clear prodrome on standing, a reproduced postural drop on four blood-pressure-lowering "
            "drugs and only first-degree block with a narrow QRS is orthostatic; a review with monitoring in a few "
            "weeks is reasonable and routine is defensible."
        ),
    ),
    HardCase(
        case_id="C24",
        category="conflicting",
        expected_tier="P2",
        acceptable=("P1", "P2"),
        text="""ROWANTREE MEDICAL PRACTICE
Rowantree Avenue, Skelby
[Synthetic test data - the patient, GP and practice are fictional]

Date: 12 November 2026
To: Cardiology Outpatients (cardiac rehabilitation follow-up), Skelby General Hospital
Re: Mr Y.D., male, aged 61

Dear Colleague,

Reason for referral: bruising and nosebleeds on antiplatelet tablets. Advice please at his next clinic visit, which I believe is in February.

Mr D. was discharged from your ward on 19 October after a non-ST elevation myocardial infarction. According to the discharge summary he had a drug-eluting stent placed in the proximal left anterior descending artery and was to take aspirin and ticagrelor together for 12 months.

He came to see me today about bruising on his forearms and three nosebleeds, each of which stopped within ten minutes with pressure. He found these alarming, and having read the leaflets he stopped both the aspirin and the ticagrelor of his own accord seven days ago. The bruising has since faded and he feels this proves the tablets were to blame. He would prefer not to go back on them.

On direct questioning, for the last two days he has had a tight feeling in the centre of the chest when he walks up the slope to the newsagent. It is the same feeling he had in the week before his heart attack, but milder, and it goes within two or three minutes of stopping. He has had no pain at rest or at night and has not needed his GTN spray. He has no breathlessness.

Examination: well. Pulse 66 regular, blood pressure 126/78, oxygen saturation 98% on air. Heart sounds normal, chest clear. Fading bruises on both forearms. No active bleeding.

ECG today: sinus rhythm 64 per minute, shallow T wave inversion in V2 and V3. This looks the same as the copy of the discharge ECG he brought with him.

Bloods today: haemoglobin 139 g/L (141 at discharge), platelets 252, eGFR 80.

Medication he is still taking: atorvastatin 80 mg, bisoprolol 5 mg, ramipril 5 mg, lansoprazole 30 mg.

I have advised him to restart aspirin 75 mg, which he has agreed to do reluctantly. He will not restart ticagrelor until he has spoken to a specialist. Please could you advise on a different antiplatelet when you next see him.

Yours sincerely,
Dr Winifred Assefa-Thorne, GP
""",
        note=(
            "Both antiplatelets stopped for a week less than four weeks after a drug-eluting stent to the proximal "
            "left anterior descending artery, with exertional angina returning: a high risk of stent thrombosis "
            "that needs cardiology action within a day or two, and same-day advice is defensible."
        ),
    ),
    HardCase(
        case_id="C25",
        category="ambiguous",
        expected_tier="P4",
        acceptable=("P4",),
        text="""BEACONSFIELD ROAD SURGERY
Beaconsfield Road, Upper Calderbrook
Synthetic test data: no real patient, doctor or practice.

Date: 15 October 2026
To: Pacemaker Clinic, Cardiac Physiology Department, Calderbrook Hospital
Re: Mrs J.U., female, aged 81

Dear Pacing Team,

Reason for referral: transfer of routine pacemaker follow-up.

Mrs U. has moved into a sheltered flat near her son and has registered with us. She had a dual-chamber pacemaker implanted in 2020 at her previous hospital for sick sinus syndrome, after a spell of dizziness. She has had no dizziness or blackouts since.

She has brought her pacemaker identity card and her most recent clinic letter, dated May of this year. It records normal lead measurements, atrial pacing 38% of the time, ventricular pacing under 1%, an underlying sinus rhythm of 52 per minute with the pacemaker temporarily inhibited, no stored arrhythmia episodes and an estimated battery life of seven years. The plan was a check every 12 months. She does not have a home monitor.

She feels well. She walks to the shops with a stick, which is for her hip. She has no breathlessness, chest pain, palpitations or ankle swelling.

Past history: hypertension, osteoarthritis of the right hip, hypothyroidism.

Examination: pulse 64 regular, blood pressure 134/76, oxygen saturation 97% on air. The pacemaker site below the left collarbone is well healed, with no redness, swelling or tenderness. Heart sounds normal. Chest clear.

ECG: atrial paced rhythm at 60 per minute with normal conduction to the ventricles.

Medication: amlodipine 5 mg, levothyroxine 50 micrograms, paracetamol as required.

Please could you take over her annual checks. The next one would be due in about May 2027. I enclose copies of her card and the last report.

Yours sincerely,
Dr Emeka Vasquez-Holm, GP
""",
        note=(
            "Well patient with a normally functioning pacemaker, seven years of battery and a check five months "
            "ago, transferring annual follow-up; standard queue."
        ),
    ),
    HardCase(
        case_id="C26",
        category="long",
        expected_tier="P3",
        acceptable=("P2", "P3"),
        text="""THE TANNERY MEDICAL PRACTICE
Tannery Yard, Market Ellisham
Synthetic test data. All people, places and reference numbers in this letter are invented.

Date: 26 October 2026
To: Cardiomyopathy Clinic, Department of Cardiology, Ellisham County Hospital
Re: Mr S.B., male, aged 52. Reference TM-55178

Dear Colleague,

Reason for referral: newly found impairment of the left ventricle with left bundle branch block.

Mr B. has run a public house in the town for twenty years. In September he had a medical for a life insurance policy. The examining doctor recorded an ECG, found left bundle branch block and wrote to ask me to look into it.

When I took a careful history he admitted that he has been getting more puffed over the last six months or so. He notices it most when he changes the barrels in the cellar and carries crates up the steps, and he now takes the stairs to the flat above the pub more slowly than he used to. On the flat he can walk as far as he likes. He sleeps on one pillow and has never woken short of breath. His ankles do not swell. He has had no chest pain or tightness, no palpitations, and no dizziness or blackouts.

Past history: nothing of note. No known high blood pressure or diabetes. He smoked 15 cigarettes a day until 2019. Alcohol is the main issue. He estimates six or seven pints of lager on most days, more at weekends, which comes to something over 100 units a week, and he has drunk at this level for many years. He does not use recreational drugs.

Family history: his mother is alive at 79. His father died at 58 of what the family called "an enlarged heart"; Mr B. knows no more than that. A paternal uncle has a pacemaker. He has two adult sons.

Examination: a ruddy, overweight man with a body mass index of 31. Pulse 84 regular. Blood pressure 138/86. Oxygen saturation 97% on air, respiratory rate 14. Jugular venous pressure not raised. Apex beat just outside the mid-clavicular line. Soft systolic murmur at the apex. No third heart sound. Chest clear. Liver edge just palpable. No ankle oedema.

ECG: sinus rhythm 82 per minute, left bundle branch block, QRS duration 146 ms.

Bloods: haemoglobin 151 g/L with a mean cell volume of 101. Gamma-GT 212, ALT 58. Sodium 138, potassium 4.4, creatinine 84, eGFR over 90. HbA1c 39 mmol/mol. Total cholesterol 5.8, LDL 3.6. TSH 1.9. Ferritin 410, transferrin saturation 38%. NT-proBNP 820 ng/L.

Open-access echocardiogram, performed on 19 October: left ventricle mildly dilated, with an end-diastolic diameter of 60 mm. Global reduction in contraction with septal dyssynchrony in keeping with left bundle branch block. Ejection fraction 40% by the biplane method. No regional wall thinning. Mild functional mitral regurgitation. Left atrium mildly dilated. Right ventricle normal. No thrombus seen.

Action so far: I have started ramipril 2.5 mg and will increase it in a fortnight with a check of his kidney function. I have had a frank conversation with him about alcohol. He has agreed to cut down with the community alcohol team, and I have prescribed thiamine.

I would be grateful for your assessment of the cause. I assume he will need coronary imaging and perhaps a cardiac MRI, and I would welcome your view on whether his sons should be screened in light of his father's history. He is managing at work and is in no distress, but I would not like this to drift for months.

Yours sincerely,
Dr Philippa Oyelaran-Marsh
General Practitioner
""",
        note=(
            "A new dilated cardiomyopathy with an ejection fraction of 40%, NYHA class II symptoms, no congestion "
            "and treatment already started needs a work-up within weeks; an earlier slot is defensible given the "
            "family history, but nothing here needs action within days."
        ),
    ),
    HardCase(
        case_id="C27",
        category="ambiguous",
        expected_tier="P2",
        acceptable=("P2",),
        text="""HAVERSTOCK GENERAL HOSPITAL
Department of Anaesthesia - Surgical Pre-assessment Clinic
(Synthetic test data - fictional patient, staff and hospital)

Date: 10 November 2026
To: Cardiology Outpatients, Haverstock General Hospital
Re: Mrs D.I., female, aged 73. Hospital number HV-4402871

Dear Cardiology Colleague,

Reason for referral: cardiac assessment before time-critical cancer surgery, which is listed for 23 November.

Mrs I. has a cancer of the caecum, found after she presented with iron deficiency anaemia. She is listed for a laparoscopic right hemicolectomy in 13 days. The colorectal team do not wish to defer the operation, as she is having bleeding that needs transfusion and has early symptoms of obstruction.

At pre-assessment today she told me that for about a year she has been breathless after one flight of stairs and has to pause on the landing. More recently she has had a tightness in the chest when she hurries, which settles with rest. She has had no blackouts and no breathlessness lying flat. Some of this may be due to her anaemia. I estimate her functional capacity at under 4 metabolic equivalents.

Past history: hypertension, type 2 diabetes, hypercholesterolaemia. No previous cardiac investigations.

Examination: pulse 78 regular, slow rising. Blood pressure 132/84. Oxygen saturation 96% on air. Ejection systolic murmur, grade 3, loudest at the right upper sternal edge and radiating to both carotids; the second heart sound is quiet. Chest clear. No peripheral oedema.

ECG: sinus rhythm 76 per minute, left ventricular hypertrophy by voltage with lateral ST depression. I have no previous ECG to compare.

Bloods: haemoglobin 92 g/L after a two-unit transfusion last week, creatinine 88, HbA1c 52, NT-proBNP 980 ng/L.

Medication: lisinopril 10 mg, metformin 500 mg twice daily, simvastatin 40 mg, ferrous sulphate.

She has not had an echocardiogram. I am concerned that she may have significant aortic stenosis, with or without coronary disease. That would change the anaesthetic plan and the level of post-operative care, and could raise the question of treating the valve first. Please could she have an echocardiogram and a cardiology opinion this week, so that the result can go to the multidisciplinary meeting on 17 November and the surgical date can be kept.

Yours sincerely,
Dr Lachlan Oyinlola-Burke, Consultant Anaesthetist
""",
        note=(
            "Probable significant aortic stenosis with exertional symptoms found 13 days before cancer surgery that "
            "cannot be deferred; she is stable, but the echo and opinion are needed within days to keep the "
            "operation date."
        ),
    ),
    HardCase(
        case_id="C28",
        category="ambiguous",
        expected_tier="P3",
        acceptable=("P3", "P4"),
        text="""LONGACRE SURGERY
Longacre, Whitford Magna
Synthetic test data. Fictional patient, fictional GP, fictional practice.

Date: 23 October 2026
To: Arrhythmia Clinic, Whitford Heart Unit
Re: Mr E.S., male, aged 59

Dear Colleague,

Reason for referral: paroxysmal atrial fibrillation with more frequent episodes despite treatment. Would like to discuss ablation.

Mr S. is an architect whose paroxysmal atrial fibrillation was diagnosed in 2023. He was seen once in your clinic at that time and discharged on bisoprolol and a "pill in the pocket" dose of flecainide. His echocardiogram then was normal.

For the first two years he had an episode every three or four months. Since the summer they have come every week or two and last between 4 and 18 hours. During an episode he feels an irregular thumping and is tired and a little short of breath on stairs. He has no chest pain and no dizziness, and he has never fainted. He manages to stay at work but finds the episodes wearing, and he has given up cycling with his club. Flecainide 200 mg taken at the start shortens some episodes but not all. Between episodes he feels entirely well.

His smartwatch has recorded several episodes. The tracings I have looked at show atrial fibrillation at rates between 95 and 120 per minute.

Past history: hypertension, well controlled. Alcohol 25 units a week, which he is cutting down. He snores but is not sleepy during the day. Body mass index 29.

Examination (in sinus rhythm today): pulse 58 regular, blood pressure 128/78, oxygen saturation 98% on air. Heart sounds normal. Chest clear.

ECG: sinus rhythm 56 per minute, PR interval 172 ms, QRS duration 96 ms, QTc 405 ms.

Bloods: thyroid function, renal function, liver tests and full blood count normal.

Medication: bisoprolol 5 mg, flecainide 200 mg as required, losartan 50 mg, edoxaban 60 mg daily (CHA2DS2-VASc score 1; he chose to take an anticoagulant after discussion).

I would be grateful for review of his rhythm control and a discussion about catheter ablation.

Yours sincerely,
Dr Thaddeus Okafor-Lindgren, GP
""",
        note=(
            "Increasing burden of symptomatic but well-tolerated paroxysmal atrial fibrillation in an anticoagulated "
            "patient with a normal heart; arrhythmia clinic review within weeks, and routine is defensible."
        ),
    ),
    HardCase(
        case_id="C29",
        category="ambiguous",
        expected_tier="P2",
        acceptable=("P2", "P3"),
        text="""RIVERSMEET MATERNITY UNIT
Antenatal Clinic, Riversmeet Hospital, Tolland Bridge
(SYNTHETIC TEST DATA. The patient, clinicians and hospital do not exist.)

Date: 6 November 2026
To: Adult Congenital Heart Disease Service, Cardiology, Tolland Bridge Heart Institute
Re: Ms B.K., female, aged 29. 14 weeks pregnant. Maternity number RM-207745

Dear Colleague,

Reason for referral: pregnancy in a woman with repaired tetralogy of Fallot who has had no cardiac follow-up for ten years; new palpitations.

Ms K. booked late, at 13 weeks, in her first pregnancy. She told the midwife that she had "a hole in the heart operation" as a baby. Her mother has since found the paperwork. She had a complete repair of tetralogy of Fallot at 18 months, with a patch across the outflow of the right ventricle. She was last seen by a paediatric cardiologist at the age of 19 in another city. The final letter from that clinic mentions "severe pulmonary regurgitation with a moderately dilated right ventricle" and says that valve replacement was "likely to be needed in the coming years". She did not attend adult follow-up after she moved.

Before the pregnancy she felt well, although she has never been sporty. Over the last four weeks she has noticed two changes. First, she now gets out of breath on a single flight of stairs, which she could previously climb without difficulty. Second, she has had five or six episodes of sudden fast, regular palpitations, each lasting 5 to 15 minutes, with light-headedness; during one of them she had to sit down on the floor at work. She has not lost consciousness. She has no chest pain.

Examination: looks well and is pink. Pulse 88 regular, blood pressure 112/68, oxygen saturation 97% on air, respiratory rate 16. Midline sternotomy scar. A to-and-fro murmur (systolic and low-pitched diastolic) at the upper left sternal edge, with a parasternal heave. Jugular venous pressure raised by about 2 cm. Chest clear. Slight ankle swelling.

ECG: sinus rhythm 86 per minute, complete right bundle branch block with a QRS duration of 172 ms.

Bloods: haemoglobin 118 g/L, thyroid function normal, electrolytes normal.

Medication: folic acid and vitamin D only.

The dating scan confirmed a single live pregnancy of the expected size. I have told her that she needs specialist heart assessment early in this pregnancy and joint care with the cardiac-obstetric team. I would be grateful for an urgent echocardiogram, rhythm monitoring and your advice on risk and on the plan for delivery. I have asked her to go to the emergency department if she has a prolonged episode of palpitations or a blackout.

Yours sincerely,
Dr Nkechi Standaloft, Consultant Obstetrician
""",
        note=(
            "Repaired tetralogy with known severe pulmonary regurgitation, a very wide QRS, new sustained "
            "palpitations with presyncope and a fall in exercise capacity in early pregnancy: specialist review "
            "within days is right, though she is stable and a wait of one to two weeks is defensible."
        ),
    ),
    HardCase(
        case_id="C30",
        category="conflicting",
        expected_tier="P4",
        acceptable=("P3", "P4"),
        text="""PINE HOLLOW PRIMARY CARE
1180 Pine Hollow Road, Ashgrove
SYNTHETIC TEST DATA - this patient, this clinic and this clinician are fictional.

Date: October 29, 2026
To: Preventive Cardiology, Ashgrove Heart Clinic
Re: Mr. R.T., male, age 66

Dear Colleagues,

Reason for referral: "severe" coronary artery calcification reported on a lung cancer screening CT. Please see as soon as you can; the report has worried both of us.

Mr. T. is a retired high school principal and a former smoker (30 pack-years, quit in 2016). He had his annual low-dose screening CT of the chest last week. There were no suspicious lung nodules. The radiologist added:

"Incidental finding: severe coronary artery calcification involving the left main, left anterior descending, circumflex and right coronary arteries. Recommend clinical correlation and cardiovascular risk assessment."

I telephoned him with the result and he was very alarmed, especially by the mention of the left main artery. He asked whether he is about to have a heart attack and whether he should stop exercising.

He has no symptoms. He walks five miles on most mornings, including a long hill, plays doubles tennis twice a week and split and stacked two cords of firewood last month. He has had no chest pain, pressure or tightness, no unusual shortness of breath, no palpitations, no dizziness or fainting and no leg pain on walking. His exercise capacity has not changed over the past several years.

Past medical history: hypertension, prediabetes. His father had bypass surgery at age 74.

Examination: heart rate 64 and regular, blood pressure 132/78, oxygen saturation 98% on room air, body mass index 26. Normal heart sounds, no murmur, no carotid bruits. Pedal pulses are full.

ECG: normal sinus rhythm at 62 per minute, no Q waves, no ST or T wave abnormality.

Labs: total cholesterol 212 mg/dL, LDL 138 mg/dL, HDL 48 mg/dL, triglycerides 130 mg/dL, hemoglobin A1c 5.9%, creatinine 0.9 mg/dL.

Medications: lisinopril 20 mg daily. He stopped a statin years ago because of leg aches.

I have started rosuvastatin 10 mg daily and aspirin 81 mg daily, and told him to keep walking but to call 911 for any chest pain. Given how the report is worded I would like him seen urgently for stress testing or whatever you think is best.

Thank you,
Delphine Marchetti-Oyo, Family Nurse Practitioner
""",
        note=(
            "Incidental coronary calcification in a man with excellent exercise capacity, no symptoms and a normal "
            "ECG is a prevention question; calcium on a screening CT does not make it urgent, though a slot within "
            "weeks to settle the anxiety is defensible."
        ),
    ),
]

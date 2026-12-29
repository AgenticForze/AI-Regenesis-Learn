import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
W('16.2.1', 'Health Regulation', ['healthcare', 'hipaa', 'fda', 'samd', 'clinical-safety', 'cds'], ['15.7', '15.9'],
  level='Advanced', minutes=14, hands=10,
  summary='The rules that shape agentic AI in healthcare: HIPAA privacy and security, FDA regulation of AI-enabled device software (and when clinical decision support is not a device), CMS interoperability rules, the EU AI Act and MDR, and clinical safety practice.',
  objectives=['Explain how HIPAA applies to agents handling health data', 'Screen a software function against the four non-device CDS criteria', 'Describe FDA’s PCCP approach for updating AI-enabled devices', 'Set up clinical safety governance for an agent'],
  minute=['**HIPAA** governs protected health information: minimum necessary access, business associate agreements with vendors, security safeguards and de-identification.',
          'FDA regulates software that is a **device**. Clinical decision support is excluded only if it meets **four criteria**; FDA updated that guidance in **January 2026**, and over 1,600 AI-enabled devices are authorized.',
          'A **predetermined change control plan (PCCP)** lets a cleared AI device change in planned ways. Clinical safety cases document hazards and mitigations.'],
  why="Healthcare agents can save clinicians hours, but they touch the most sensitive data and can affect patient safety. Knowing early whether a function is a regulated device, and how PHI flows, decides the whole project plan.",
  idea='''### Three questions for every agent

1. **Does it touch PHI?** Then HIPAA applies: business associate agreements with AI vendors, minimum necessary access, audit logs, encryption, breach procedures.
2. **Is it a device?** Software that diagnoses, treats or analyzes medical images or signals is usually a device; CDS that supports a clinician who can review the basis may not be.
3. **What could hurt a patient?** A clinical safety case lists hazards, controls and residual risk, signed by a clinical safety officer.

### The regimes

| Regime | Scope |
| --- | --- |
| HIPAA (US) | PHI privacy, security, breach notification |
| FDA device rules | AI-enabled device software; PCCP for planned updates |
| CMS-0057-F | Prior-authorization APIs and decision timelines for payers |
| EU AI Act + MDR | AI in medical devices is high-risk (Annex I, from August 2028) |
| GDPR | Health data is special-category data |

Step through a function.''',
  flow=fd('Three questions before building',
          [('f', 'Function', 'what it does', 80, 130, 120, 'input'), ('p', 'PHI?', 'HIPAA', 240, 60, 110, 'decision'), ('d', 'Device?', 'four CDS criteria', 240, 200, 150, 'decision'),
           ('s', 'Safety case', 'hazards', 430, 130, 130, 'risk'), ('c', 'Controls', 'BAA, access, review', 600, 130, 150, 'process'), ('g', 'Go-live', 'monitored', 750, 130, 100, 'output')],
          [('f', 'p'), ('f', 'd'), ('p', 's'), ('d', 's'), ('s', 'c'), ('c', 'g')],
          [('Describe the function', 'What it reads and what it outputs.', ['f'], []),
           ('PHI and device questions', 'HIPAA scope; the four non-device CDS criteria.', ['p', 'd'], ['f>p', 'f>d']),
           ('Safety case', 'List hazards and mitigations.', ['s'], ['p>s', 'd>s']),
           ('Controls, then go-live', 'Agreements, access, clinician review, monitoring.', ['c', 'g'], ['s>c', 'c>g'])]),
  ex_title='de-identify and screen',
  example='''Pattern-based redaction turns a note into “Pt [NAME], DOB [DATE], MRN [ID], seen [DATE] at [ADDRESS]. Phone [PHONE]. A1c 8.1, start metformin.” The clinical content survives; identifiers are gone.

A function that summarizes labs for a clinician passes all four CDS criteria (likely non-device). One that **analyzes ECG signals** and hides its basis fails criteria 1 and 4: it **may be a device** and needs regulatory review.''',
  nb=NB + '16-2-1-deidentify-and-cds-check.ipynb', nb_min=10, nb_title='De-identification and a decision-support screen',
  nb_text='You will redact identifiers from a note and screen two functions against the four CDS criteria. Then add an email pattern.',
  mistakes=[('Sending PHI to a model without a BAA.', 'a HIPAA violation.', 'business associate agreements and approved endpoints.'),
            ('Assuming “it is just a summary”.', 'a regulated device ships unreviewed.', 'screen against the CDS criteria early.'),
            ('Regex-only de-identification.', 'names in free text leak.', 'trained detectors plus review, or expert determination.')],
  uc=dict(healthcare=[('Hospital AI governance', 'A health system had dozens of AI pilots.', 'Each pilot answered the three questions at intake; device candidates went to regulatory affairs.', 'Vendor tools also need BAAs.'),
                      ('Device maker adding AI', 'A monitor vendor added an arrhythmia model.', 'It filed with a PCCP describing planned retraining and validation.', 'Changes outside the PCCP need a new submission.')],
          finance=[('Health insurer claims AI', 'An insurer used AI to review claims.', 'HIPAA applies to the insurer as a covered entity; review by clinicians for denials.', 'Some states restrict AI-only denials.')]),
  comparison=ct(['Non-device CDS', 'AI-enabled device'], [
      ('Analyzes images or signals', ['No', 'Often'], True),
      ('Clinician can review basis', ['Yes', 'Not necessarily'], True),
      ('FDA submission', ['Not required', 'Required; PCCP for planned changes'], True)],
      'The four CDS criteria decide whether FDA device rules apply.'),
  quiz=[('What must be in place before sending PHI to an AI vendor?', ['A press release', 'A business associate agreement', 'A patent', 'Nothing'], 1, 'HIPAA.'),
        ('Which feature usually makes software a device?', ['Showing a calendar', 'Analyzing medical images or signals', 'Sending reminders', 'Billing'], 1, 'Criterion 1.'),
        ('What does a PCCP allow?', ['Unlimited changes', 'Planned modifications to a cleared AI device without new submissions', 'Avoiding FDA', 'Marketing'], 1, 'Within the plan.'),
        ('When did FDA update its CDS guidance?', ['January 2026', '2011', 'Never', '2030'], 0, 'Revised final guidance.'),
        ('Why is regex de-identification not enough?', ['It is slow', 'Free-text identifiers are missed', 'It is illegal', 'It deletes data'], 1, 'Add detectors and review.')],
  takeaways=['Ask PHI, device, safety.', 'Screen CDS criteria early.', 'Safety case before go-live.'],
  deeper='HIPAA details, FDA guidance and safety cases',
  deeper_md=f'''### HIPAA

De-identification uses Safe Harbor (remove 18 identifier types) or expert determination. Covered entities and business associates must apply the Security Rule’s administrative, physical and technical safeguards; HHS proposed updates to the Security Rule in 2025.

### FDA

FDA finalized PCCP guidance for AI-enabled device software functions (December 2024, updated August 2025) and has a draft lifecycle guidance for AI-enabled devices. The January 2026 CDS guidance relaxed the stance on single recommendations but does not squarely address AI. FDA maintains a public list of authorized AI-enabled devices.

### Clinical safety

Clinical risk management (for example NHS DCB0129/DCB0160 in England) asks for a hazard log, safety case and named clinical safety officer; similar practice works anywhere.

{NOTLEGAL}

{S(FDA, ('FDA PCCP guidance', 'https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial'), ('Covington on the 2026 CDS guidance', 'https://www.cov.com/en/news-and-insights/insights/2026/01/5-key-takeaways-from-fdas-revised-clinical-decision-support-cds-software-guidance'))}'''),

W('16.2.2', 'Clinical Documentation', ['healthcare', 'ambient-scribe', 'documentation', 'faithfulness'], ['16.2.1', '18.1'],
  level='Advanced', minutes=12, hands=10,
  summary='Ambient scribes turn a visit conversation into a draft note. The danger is content nobody said. This chapter covers capture, drafting, faithfulness checks against the transcript and clinician sign-off.',
  objectives=['Describe the ambient documentation pipeline', 'Check a draft note for unsupported medications and findings', 'Design clinician review that catches errors', 'Measure scribe quality'],
  minute=['Ambient scribes **listen, transcribe and draft** a structured note (for example SOAP) for the clinician to edit and sign.',
          'The main risk is **unsupported content**: an invented medication, dose or finding. Check every clinical entity in the note against the transcript.',
          'Patients should know the visit is recorded; the clinician is the author and **signs** the note.'],
  why="Documentation burden is a major driver of clinician burnout, and ambient scribes are one of the fastest-adopted AI tools in health systems. A single invented order in a signed note, though, is a patient-safety event.",
  idea='''### The pipeline

Consent, then audio capture; speech-to-text with speaker labels; draft a note in the clinic’s template; extract clinical entities (medications, doses, vitals, diagnoses); check each against the transcript; highlight unsupported items; clinician edits and signs.

### What to check

| Entity | Check |
| --- | --- |
| Medications | Mentioned in transcript; action (start, stop, continue) matches |
| Doses | Number and unit match |
| Vitals and labs | Values appear in transcript or chart |
| Diagnoses | Supported by discussion; not upcoded |

Step through a visit.''',
  flow=fd('Ambient documentation with checks',
          [('a', 'Visit audio', 'with consent', 80, 130, 130, 'input'), ('t', 'Transcript', 'speakers', 240, 130, 120, 'process'), ('n', 'Draft note', 'SOAP', 390, 130, 110, 'model'),
           ('c', 'Faithfulness', 'entities vs transcript', 560, 130, 170, 'decision'), ('s', 'Clinician', 'edits, signs', 730, 130, 120, 'risk')],
          [('a', 't'), ('t', 'n'), ('n', 'c'), ('c', 's'), ('t', 'c', ", dashed: true")],
          [('Capture with consent', 'The patient knows the visit is recorded.', ['a'], []),
           ('Transcribe and draft', 'Speaker-labeled transcript, then a structured note.', ['t', 'n'], ['a>t', 't>n']),
           ('Check faithfulness', 'Every medication, dose and value must appear in the transcript.', ['c'], ['n>c', 't>c']),
           ('Sign', 'Flags shown first; the clinician signs.', ['s'], ['c>s'])]),
  ex_title='an invented statin',
  example='''The visit discussed switching lisinopril to losartan 50 mg and continuing aspirin 81 mg. The draft plan also says **start atorvastatin 20 mg**, which nobody mentioned. The check passes lisinopril, losartan, aspirin and the blood pressure (132/84) and **flags atorvastatin** for the clinician to confirm or delete.''',
  nb=NB + '16-2-2-scribe-faithfulness-check.ipynb', nb_min=10, nb_title='An ambient scribe with a faithfulness check',
  nb_text='You will check a draft note’s medications and vitals against the visit transcript. Then add a dose check.',
  mistakes=[('Signing without reading.', 'invented content enters the record.', 'flags first; sample audits of signed notes.'),
            ('No consent process.', 'patient trust and legal issues.', 'clear notice and opt-out.'),
            ('Only measuring time saved.', 'errors go unmeasured.', 'track edit rates and flagged-item rates.')],
  uc=dict(healthcare=[('Primary-care scribe rollout', 'Clinicians spent evenings on notes.', 'Ambient drafts with entity checks; clinicians review flags first.', 'Accents and noise reduce accuracy; monitor by clinic.'),
                      ('Discharge summaries', 'Summaries were late and incomplete.', 'The agent drafts from the chart with citations to source notes.', 'Medication lists must reconcile exactly.')],
          finance=[('Adviser meeting notes', 'Advisers must record client meetings.', 'Same capture-draft-check pattern for suitability notes.', 'Recordkeeping rules apply.')]),
  comparison=ct(['Unchecked scribe', 'Scribe with faithfulness check'], [
      ('Invented content', ['Reaches the note silently', 'Highlighted for the clinician'], True),
      ('Clinician time', ['Low until an error', 'Slightly more, focused on flags'], False),
      ('Audit', ['Hard', 'Entities and checks logged'], False)],
      'A cheap check turns silent errors into visible flags.'),
  quiz=[('What is the main safety risk of ambient scribes?', ['Slow typing', 'Unsupported content such as invented medications', 'Too many notes', 'Cost'], 1, 'Faithfulness.'),
        ('Who is the author of the note?', ['The scribe', 'The clinician who signs it', 'The vendor', 'The patient'], 1, 'Signature.'),
        ('In the notebook, what was flagged?', ['Aspirin', 'Losartan', 'Atorvastatin', 'Blood pressure'], 2, 'Not in transcript.'),
        ('What should patients be told?', ['Nothing', 'That the visit is recorded, with a choice', 'Only after', 'The vendor name only'], 1, 'Consent.'),
        ('Which metric reveals quality issues?', ['Minutes saved only', 'Edit rates and flagged-item rates', 'Number of logins', 'Audio length'], 1, 'Measure errors.')],
  takeaways=['Check every entity.', 'Flags first, then sign.', 'Measure errors, not just time.'],
  deeper='evaluation, coding and regulation',
  deeper_md=f'''### Evaluation

Score drafts against clinician-edited finals: omission rate, hallucination rate by entity type, and severity. Review a random sample of signed notes, not only flagged ones (18.1).

### Coding

Notes drive billing codes; avoid upcoding by tying diagnoses and complexity to documented discussion.

### Regulation

Documentation support is generally treated as administrative rather than a device, but features that suggest diagnoses or treatment may meet the device definition (16.2.1). PHI handling follows HIPAA with a BAA for the vendor.

{NOTLEGAL}'''),

W('16.2.3', 'Prior Authorization', ['healthcare', 'prior-authorization', 'fhir', 'cms-0057-f'], ['16.2.1', '10.6'],
  level='Advanced', minutes=12, hands=10,
  summary='A prior-authorization agent checks a request against a payer’s coverage criteria, assembles the evidence for each criterion, tracks decision deadlines and submits through FHIR APIs, with clinicians confirming medical necessity.',
  objectives=['Explain the prior-authorization workflow and its delays', 'Check a request against coverage criteria and gather evidence', 'Describe CMS-0057-F timelines and API requirements', 'Keep clinical judgment with clinicians on both sides'],
  minute=['Prior authorization delays care and costs staff hours; much of it is **finding evidence** that criteria are met.',
          'Under **CMS-0057-F**, impacted payers must decide expedited requests within **72 hours** and standard ones within **7 days** (from 2026), and offer a **FHIR Prior Authorization API** from **January 2027**.',
          'Provider-side agents assemble packets; payer-side agents can speed approvals, but **denials need clinical review**.'],
  why="Prior authorization is one of the most hated processes in US healthcare. Agents that assemble complete, criteria-matched packets cut back-and-forth, and the 2027 API mandate makes end-to-end automation practical.",
  idea='''### The workflow

Determine whether authorization is needed; fetch the payer’s criteria; check each criterion against the chart; gather documents for each; flag gaps; clinician signs; submit (FHIR API or portal); track the deadline and respond to requests for information.

### Two sides

| Side | Agent role | Guardrail |
| --- | --- | --- |
| Provider | Assemble packet, track status | Clinician confirms necessity |
| Payer | Check criteria, auto-approve clear cases | Clinician reviews any denial |

### The 2027 APIs

The rule requires Prior Authorization, Provider Access, Payer-to-Payer and expanded Patient Access APIs built on HL7 FHIR, which agents can call as tools.

Step through a request.''',
  flow=fd('A prior-authorization packet',
          [('o', 'Order', 'service', 80, 130, 100, 'input'), ('c', 'Criteria', 'payer policy', 220, 130, 120, 'data'), ('m', 'Match', 'chart evidence', 380, 130, 130, 'model'),
           ('g', 'Gaps?', '', 530, 130, 90, 'decision'), ('k', 'Clinician', 'signs', 660, 60, 110, 'risk'), ('s', 'Submit', 'FHIR API', 660, 200, 110, 'output')],
          [('o', 'c'), ('c', 'm'), ('m', 'g'), ('g', 'm', ", dashed: true, label: 'request docs'"), ('g', 'k'), ('k', 's')],
          [('Fetch criteria', 'Payer policy for this service.', ['o', 'c'], ['o>c']),
           ('Match evidence', 'Each criterion linked to chart evidence.', ['m'], ['c>m']),
           ('Fill gaps', 'Missing items are requested before submitting.', ['g'], ['m>g', 'g>m']),
           ('Sign and submit', 'Clinician confirms; the agent submits and tracks the deadline.', ['k', 's'], ['g>k', 'k>s'])]),
  ex_title='a knee replacement request',
  example='''For total knee arthroplasty, all four criteria are met with evidence: diagnosis **M17.11**, **14 weeks** of conservative therapy (12 required), imaging showing **severe** narrowing, and BMI **33** (under 40). The packet goes to the clinician for sign-off. Sent on 28 December 2026 at 09:00, an expedited decision is due by **31 December 09:00** and a standard one by **4 January 2027**.''',
  nb=NB + '16-2-3-prior-auth-packet.ipynb', nb_min=10, nb_title='Assemble a prior-authorization packet',
  nb_text='You will check a request against coverage criteria, list evidence for each and compute decision deadlines. Then shorten conservative therapy and see what is requested.',
  mistakes=[('Submitting incomplete packets.', 'requests for information add days.', 'check every criterion before submitting.'),
            ('Automated denials.', 'patient harm and regulatory risk.', 'clinician review for any denial.'),
            ('Ignoring deadlines.', 'missed timelines and escalations.', 'track and alert on decision windows.')],
  uc=dict(healthcare=[('Imaging center', 'Staff spent hours per MRI authorization.', 'The agent assembles packets from the referral and chart and submits through payer APIs.', 'Criteria differ by payer and plan.'),
                      ('Payer auto-approval', 'A health plan had a backlog of straightforward requests.', 'Clear cases meeting criteria are approved automatically; others go to nurses and physicians.', 'Some states regulate AI use in utilization review.')],
          finance=[('Insurance claims', 'Commercial claims needed document checks.', 'The same criteria-matching pattern prepares claims for adjusters.', 'Denials need human review.')]),
  comparison=ct(['Manual', 'Agent-assembled'], [
      ('Packet completeness', ['Often missing items', 'Each criterion evidenced'], True),
      ('Turnaround', ['Days', 'Hours, within regulatory windows'], False),
      ('Clinical judgment', ['Clinician', 'Clinician'], True)],
      'Agents do the paperwork; clinicians keep the judgment.'),
  quiz=[('What makes prior authorization slow?', ['Clinicians', 'Finding and sending evidence that criteria are met', 'Fax machines only', 'Weather'], 1, 'Evidence work.'),
        ('Under CMS-0057-F, what is the standard decision window?', ['72 hours', '7 calendar days', '30 days', '1 year'], 1, 'Expedited is 72 hours.'),
        ('When must impacted payers offer the FHIR Prior Authorization API?', ['January 2027', '2030', 'Already in 2020', 'Never'], 0, 'API compliance dates.'),
        ('Who should review a denial?', ['The agent', 'A clinician', 'Billing', 'Nobody'], 1, 'Clinical judgment.'),
        ('In the notebook, how many criteria were met?', ['All four', 'Two', 'None', 'One'], 0, 'Packet ready.')],
  takeaways=['Evidence per criterion.', 'Track the deadlines.', 'Clinicians decide; denials get review.'],
  deeper='FHIR, Da Vinci and state rules',
  deeper_md=f'''### Standards

HL7 Da Vinci implementation guides (Coverage Requirements Discovery, Documentation Templates and Rules, Prior Authorization Support) define how providers discover requirements and submit through FHIR.

### Timelines

CMS-0057-F set operational provisions from 1 January 2026 (decision timeframes, reasons for denial, public metrics) and API requirements generally from 1 January 2027. Exact dates vary by payer type.

### State rules

Several states have passed laws restricting automated denials or requiring physician review in utilization management; check where you operate.

{NOTLEGAL}

{S(CMS, ('CMS-0057-F overview page', 'https://www.cms.gov/initiatives/burden-reduction/overview/interoperability/policies-regulations/cms-interoperability-prior-authorization-final-rule-cms-0057-f'))}'''),

W('16.2.4', 'Care Coordination', ['healthcare', 'care-coordination', 'transitions-of-care', 'readmissions'], ['16.2.1', '11.8'],
  level='Advanced', minutes=12, hands=10,
  summary='Care coordination agents turn care plans into tasks with owners and dates, watch them across teams after discharge, and escalate gaps by risk, so fewer patients fall through the cracks.',
  objectives=['Turn a discharge plan into owned, dated tasks', 'Detect overdue and unowned tasks', 'Escalate by clinical risk', 'Coordinate across organizations safely'],
  minute=['After discharge, care spans **many teams**: specialists, labs, pharmacy, home health, primary care.',
          'Most gaps are **tasks nobody owns** or that slip past due. An agent watching the plan catches them.',
          'The agent **reminds and escalates**; care managers and clinicians do the clinical work.'],
  why="Missed follow-ups after discharge drive avoidable readmissions and harm. Coordinating across systems is tedious and constant, which is exactly where an always-on agent helps.",
  idea='''### From plan to tasks

Parse discharge instructions into tasks (visit, lab, call, medication change), each with an owner, due date and risk. Watch for completion signals from schedules, lab results and calls.

### Rules for escalation

| Condition | Action |
| --- | --- |
| High-risk task overdue or unowned | Escalate to care manager now |
| Medium-risk overdue | Remind owner, then escalate |
| Completed | Close and log |

### Across organizations

Use standard exchange (FHIR, Direct messaging, health information exchanges), share minimum necessary data and log every message.

Step through a discharge.''',
  flow=fd('Watching a care plan',
          [('p', 'Discharge', 'plan', 80, 130, 110, 'input'), ('t', 'Tasks', 'owner, due, risk', 240, 130, 140, 'process'), ('w', 'Watch', 'signals', 410, 130, 110, 'data'),
           ('g', 'Gap?', 'overdue, unowned', 560, 130, 140, 'decision'), ('e', 'Escalate', 'care manager', 720, 60, 130, 'risk'), ('r', 'Remind', 'owner', 720, 200, 110, 'output')],
          [('p', 't'), ('t', 'w'), ('w', 'g'), ('g', 'e', ", label: 'high'"), ('g', 'r', ", label: 'medium'")],
          [('Make tasks', 'Each instruction gets an owner, date and risk.', ['p', 't'], ['p>t']),
           ('Watch signals', 'Schedules, results and calls mark completion.', ['w'], ['t>w']),
           ('Find gaps', 'Overdue or unowned tasks.', ['g'], ['w>g']),
           ('Act by risk', 'High risk escalates; medium gets a reminder.', ['e', 'r'], ['g>e', 'g>r'])]),
  ex_title='two gaps after discharge',
  example='''Of five post-discharge tasks, the agent finds two gaps on 28 December: a **repeat potassium lab** two days overdue with **no owner** (high risk, escalated to the care manager now) and a **medication reconciliation call** one day overdue (medium risk, owner reminded).''',
  nb=NB + '16-2-4-care-coordination-gaps.ipynb', nb_min=10, nb_title='Care coordination: find the gaps after discharge',
  nb_text='You will turn discharge instructions into tasks and detect overdue or unowned ones. Then add an unowned wound check.',
  mistakes=[('Tasks without owners.', 'everyone assumes someone else has it.', 'every task gets an owner at creation.'),
            ('Alerting everyone about everything.', 'alert fatigue.', 'escalate by risk.'),
            ('Sharing full records across organizations.', 'privacy risk.', 'minimum necessary data, logged.')],
  uc=dict(healthcare=[('Heart-failure transitions', 'Readmissions within 30 days were high.', 'The agent tracks follow-up visits, labs and weight checks and escalates missed ones.', 'Data from outside clinics may arrive late.'),
                      ('Oncology navigation', 'Patients juggled many appointments.', 'The agent coordinates scans, infusions and visits and flags conflicts.', 'Patient preferences must drive scheduling.')],
          telecom=[('Fiber installation', 'Installs need several teams in order.', 'Same owned-task watching for permits, crews and activation.', 'Lower stakes, same pattern.')]),
  comparison=ct(['Manual coordination', 'Agent-watched plan'], [
      ('Unowned tasks', ['Found late or never', 'Found immediately'], True),
      ('Escalation', ['Ad hoc', 'By risk, consistent'], False),
      ('Clinical work', ['People', 'People'], True)],
      'The agent watches; people care.'),
  quiz=[('What causes most post-discharge gaps?', ['Bad medicine', 'Tasks nobody owns or that slip past due', 'Weather', 'Billing'], 1, 'Ownership.'),
        ('What happens to a high-risk overdue task?', ['Nothing', 'Escalate to the care manager now', 'Delete it', 'Wait a week'], 1, 'By risk.'),
        ('How should data be shared across organizations?', ['Full record', 'Minimum necessary, via standard exchange, logged', 'By email attachments', 'Not at all'], 1, 'HIPAA principle.'),
        ('In the notebook, which task was escalated?', ['Cardiology visit', 'Repeat potassium lab', 'Discharge summary', 'Home-health call'], 1, 'Overdue, no owner.'),
        ('Who does the clinical work?', ['The agent', 'Clinicians and care managers', 'The patient alone', 'IT'], 1, 'Agent coordinates.')],
  takeaways=['Every task has an owner.', 'Escalate by risk.', 'Share the minimum, log everything.'],
  deeper='multi-agent coordination and measurement',
  deeper_md=f'''### Multi-agent designs

A coordinator agent can work with scheduling, pharmacy and outreach agents (11.8), each with narrow permissions. Keep one source of truth for the care plan.

### Measurement

Track time-to-completion for high-risk tasks, the share of tasks with owners, readmissions and patient-reported experience. Compare with matched controls before claiming impact (15.11).

### Patient contact

Outreach to patients by text or voice needs consent and plain language, and escalation to a person when symptoms are reported.

{NOTLEGAL}'''),

W('16.2.5', 'Trial Matching', ['healthcare', 'clinical-trials', 'eligibility', 'matching'], ['16.2.1', '6.4'],
  level='Advanced', minutes=12, hands=10,
  summary='A trial-matching agent turns free-text eligibility criteria into checks, screens patients against them and explains which criteria each patient misses, so coordinators can confirm matches faster.',
  objectives=['Convert eligibility criteria into structured checks', 'Screen patients and explain misses', 'Measure agreement with coordinator review', 'Handle consent and privacy in recruitment'],
  minute=['Many trials struggle to **recruit enough patients** on time; screening charts by hand is slow.',
          'An agent parses criteria into **checks**, screens records and lists the **criteria each patient misses**.',
          'Coordinators and investigators **confirm eligibility**; outreach follows consent and IRB-approved processes.'],
  why="Slow recruitment delays new treatments. Explained matches let coordinators spend their time on likely candidates and on fixing missing data rather than rereading charts.",
  idea='''### Criteria to checks

Free-text criteria (“HbA1c between 7.0% and 10.5% within 90 days”) become structured checks with a source field and a recency window. Coordinators review the parsed checks once per trial.

### Screening with explanations

| Output | Why it helps |
| --- | --- |
| Eligible, with evidence | Fast confirmation |
| Not eligible: criterion X | Rules out quickly |
| Unknown: data missing | Order a test or check notes |

### Privacy

Screening for recruitment uses PHI under specific HIPAA provisions or waivers; contact goes through the care team.

Step through a screen.''',
  flow=fd('Explained trial matching',
          [('c', 'Criteria', 'free text', 80, 130, 110, 'input'), ('p', 'Parse', 'checks', 230, 130, 100, 'model'), ('r', 'Review', 'coordinator', 370, 60, 120, 'risk'),
           ('s', 'Screen', 'patient records', 370, 200, 140, 'data'), ('x', 'Explain', 'met, missed, unknown', 560, 130, 170, 'process'), ('k', 'Confirm', 'investigator', 730, 130, 120, 'output')],
          [('c', 'p'), ('p', 'r'), ('r', 's'), ('s', 'x'), ('x', 'k')],
          [('Parse criteria', 'Free text becomes structured checks.', ['c', 'p'], ['c>p']),
           ('Review checks', 'A coordinator approves the parsed checks once.', ['r'], ['p>r']),
           ('Screen', 'Run checks over records.', ['s'], ['r>s']),
           ('Explain and confirm', 'Missed criteria listed; people confirm.', ['x', 'k'], ['s>x', 'x>k'])]),
  ex_title='five patients, one trial',
  example='''For a type 2 diabetes cardiovascular trial with five criteria, P1 and P5 are **eligible**. P2 misses **HbA1c 7.0–10.5** (11.2), P3 misses **eGFR ≥ 45** (40) and P4 misses **no insulin use**. The agent agrees with coordinator review on **5 of 5**, and each miss says exactly what to check.''',
  nb=NB + '16-2-5-trial-matching.ipynb', nb_min=10, nb_title='Match patients to a trial and explain why',
  nb_text='You will encode eligibility criteria as checks, screen patients and list missed criteria. Then add a criterion and a patient field.',
  mistakes=[('Unreviewed parsing.', 'a misread criterion screens everyone wrongly.', 'coordinator reviews parsed checks.'),
            ('Ignoring data recency.', 'old labs make wrong matches.', 'recency windows per criterion.'),
            ('Contacting patients directly.', 'consent and trust problems.', 'outreach through the care team, IRB-approved.')],
  uc=dict(healthcare=[('Oncology trial recruitment', 'A cancer center screened hundreds of charts per trial.', 'The agent pre-screens and ranks; coordinators review the top candidates with explanations.', 'Biomarker data may be in PDFs.'),
                      ('Sponsor feasibility', 'Sponsors needed patient counts per site.', 'Aggregate, de-identified counts from screening estimate feasibility.', 'No PHI leaves the site.')],
          finance=[('Product eligibility', 'Banks check customers against product criteria.', 'Same parse-check-explain pattern for eligibility with reasons.', 'Fair lending rules apply.')]),
  comparison=ct(['Manual chart review', 'Explained matching'], [
      ('Speed', ['Slow, per chart', 'Fast pre-screen'], True),
      ('Explanations', ['In the reviewer’s head', 'Missed criteria listed'], True),
      ('Final decision', ['Investigator', 'Investigator'], False)],
      'Explained matching speeds screening and keeps decisions with investigators.'),
  quiz=[('What slows trial recruitment?', ['Too many patients', 'Manual screening of records against criteria', 'Weather', 'Fees'], 1, 'Agents help here.'),
        ('Why list missed criteria?', ['Length', 'Coordinators can rule out or fix data gaps quickly', 'Marketing', 'Billing'], 1, 'Explanations.'),
        ('Who confirms eligibility?', ['The agent', 'Coordinators and investigators', 'Sponsors', 'Patients'], 1, 'People.'),
        ('In the notebook, why was P3 not eligible?', ['Age', 'eGFR below 45', 'Insulin', 'HbA1c'], 1, 'eGFR 40.'),
        ('How should patients be contacted?', ['Directly by the agent', 'Through the care team under approved processes', 'Never', 'By sponsor ads only'], 1, 'Consent and IRB.')],
  takeaways=['Parse once, review once.', 'Explain every miss.', 'People confirm and contact.'],
  deeper='parsing approaches and regulation',
  deeper_md=f'''### Parsing

LLMs can convert criteria into structured logic (for example, OMOP concept sets with value and time windows). Evaluate parsing against hand-coded criteria for a sample of trials; ClinicalTrials.gov provides criteria text at scale.

### Regulation

Screening and recruitment follow HIPAA (authorizations, waivers or preparatory-to-research provisions), IRB oversight and, in the EU, the Clinical Trials Regulation and GDPR.

### Fairness

Check whether automated screening under-identifies groups because of missing data or coding differences, and act to broaden recruitment.

{NOTLEGAL}'''),

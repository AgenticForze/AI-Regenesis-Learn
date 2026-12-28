"""Phase 16 deck — domain deep dives."""
from p_common import *
from helpers import mod, tp


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Data, evidence'], 'blue'), ('TEAL', 'Process', ['Steps, operations'], 'teal'),
        ('AMBER', 'Model / output', ['Scores, decisions'], 'amber'), ('PURPLE', 'Risk / decision', ['Gates, risk'], 'purple'),
        ('GRAY', 'Cost', ['Money, effort'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('A SNAPSHOT', 'Facts reflect December 2026; notebook figures and costs are illustrative.', 'gray'))






def MX(cols, rows, fw, b): return lambda: t_matrix(cols, rows, first_w=fw, banner=b)
def FL(steps, det, b): return lambda: t_flow(steps, details=det, banner=b)
def CA(cards, cols, b=None): return lambda: t_cards(cards, cols=cols, banner=b)
def CP(panels, b=None): return lambda: t_compare(panels, banner=b)


def BARS(title, items, maxv, b, lw=220, bw=320):
    def f():
        g = [T(10, 22, title, 'th', 's', 'gray')]
        sv, y = bars(10, 50, lw, bw, items, maxv, bar_h=26, gap=10)
        g.append(sv); g.append(banner(*b, y=y + 10, h=80)); return svg(''.join(g))
    return f


def M(i, name, c, stage, q, topics, bul, onote, slides, anti, abul, anote):
    return mod(i, name, c, stage, q, tp(i, topics), bul, onote,
               [S(title=t, svg=f, acc=a, bullets=b, notes=n) for t, f, a, b, n in slides], anti, abul, anote)



def TITLE_VIZ():
    g = []
    for i, (t, c) in enumerate([('Finance', 'blue'), ('Healthcare', 'teal'), ('Telecom', 'purple')]):
        y = 30 + i * 90
        g.append(box(20, y, 190, 60, c, [(t, 'tb'), ('rules + agents', 'ts')]))
        g.append(arrow(210, y + 30, 360, 160, c))
    g.append(box(360, 115, 200, 90, 'amber', [('Shared patterns', 'tb'), ('evidence, review, limits', 'ts')]))
    g.append(arrow(560, 160, 620, 160, 'amber'))
    g.append(box(620, 115, 180, 90, 'green', [('One platform', 'tb'), ('build once', 'ts')]))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01–M06', 'Finance', 'rules, research, underwriting, fraud, surveillance, quant', 'blue'),
            ('M07–M11', 'Healthcare', 'rules, scribe, prior auth, coordination, trials', 'teal'),
            ('M12–M17', 'Telecom', 'AIOps, care, churn, dispatch, APIs, slices', 'purple'),
            ('M18', 'Cross-domain', 'patterns and lessons', 'amber'), ('M19', 'Wrap-up', 'mini project', 'gray'),
            ('★', 'Every module', 'overview → 3 slides → top 5', 'red')]
    return t_cards(mods, cols=3, cls='ts')


AN = ('<b>Prepare</b>, not decide', '<b>Limits</b> outside', '<b>Evidence</b>', '<b>Measure</b>')

MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 16 goes deep into three regulated industries, then pulls out the patterns they share."),
        S(title='Phase 16 Map: 20 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="Eighteen notebooks with synthetic data."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'Rules as of <b>December 2026</b>', '<b>Not</b> legal advice', 'Figures <b>illustrative</b>'], notes="Confirm requirements with compliance, legal and clinical safety teams."),
    ]),
    # ---------------- FINANCE ----------------
    M(1, 'Finance Regulation', 'blue', 'Finance', 'Which rules apply to an agent in a bank, and how do you satisfy them once?',
      [('Regimes', 'US, EU, Singapore', 'blue'), ('SR 26-2', 'what changed', 'purple'), ('Controls', 'one set', 'green')],
      ['Map by <b>activity</b>', 'Know <b>SR 26-2</b>', 'Know <b>MAS</b> and <b>EU</b>', 'One <b>control set</b>'], "Obligations follow what the agent does.",
      [('The Main Regimes', MX([('Asks for', 'blue')], [('SR 26-2 / OCC 2026-13', ['Risk-based model risk management']), ('Fair lending (ECOA)', ['Specific adverse-action reasons']), ('EU AI Act', ['Credit scoring high-risk (Dec 2027)']), ('DORA', ['ICT and third-party risk']), ('MAS AI guidelines', ['Inventory, materiality, lifecycle'])], 190, ('DECEMBER 2026 SNAPSHOT', 'Not legal advice; confirm with compliance.', 'blue')), 'blue', ['<b>US</b>', '<b>EU</b>', '<b>Singapore</b>', '<b>Activity</b>'], "16.1.1 table."),
       ('SR 11-7 → SR 26-2', CP([dict(t='SR 11-7 (2011)', s='detailed guidance', c='gray', items=['→ applied prescriptively', '→ little room to tier', '→ silent on GenAI'], foot=('REPLACED', 'April 2026')), dict(t='SR 26-2 (2026)', s='principles, risk-based', c='blue', items=['✓ effort matches risk', '⚠ GenAI and agents out of scope', '→ own governance; AI RFI planned'], foot=('ALSO', 'replaced SR 21-8'))]), 'purple', ['<b>Principles</b>', '<b>Tiering</b>', '<b>Agents</b>: own governance', '<b>RFI</b> coming'], "Fed, OCC, FDIC."),
       ('One Control Set', CA([('INVENTORY', 'Owner, tier', ['MAS, SR 26-2'], 'blue'), ('VALIDATE', 'Independent', ['SR 26-2, AI Act'], 'teal'), ('EXPLAIN', 'Reasons', ['Fair lending'], 'amber'), ('OVERSEE', 'Human review', ['AI Act, MAS'], 'purple')], 2, ('7 OBLIGATIONS → 9 CONTROLS', 'A credit assistant in the US, EU and Singapore. 16.1.1 notebook.', 'green')), 'green', ['<b>Map once</b>', '<b>Cite</b> regimes', '<b>Evidence</b>', '<b>Reuse</b>'], "Controls cite every regime they serve.")],
      [('GenAI as out of scope', 'No inventory', 'Own governance'), ('One project per rule', 'Duplicate evidence', 'One control set'), ('Mapping by technology', 'Inconsistent', 'Map by activity'), ('Ignoring vendors', 'Hidden risk', 'Third-party review'), ('Stale timelines', 'Wrong dates', 'Track Omnibus')],
      ['<b>Activity</b>', '<b>One set</b>', '<b>Vendors</b>', '<b>Dates</b>'], "Ask: is every agent in your model inventory?"),
    M(2, 'Research Copilot', 'blue', 'Finance', 'How do you trust a copilot that reads filings for analysts?',
      [('Pipeline', 'entitle, retrieve, draft', 'blue'), ('Verify', 'numbers vs source', 'red'), ('Rules', 'walls, research', 'purple')],
      ['<b>Entitle</b> at retrieval', '<b>Cite</b> every claim', '<b>Verify</b> numbers', '<b>Analyst</b> authors'], "A wrong number that looks right is the main risk.",
      [('The Pipeline', FL([('Question', 'analyst', 'blue'), ('Entitle', 'walls', 'purple'), ('Retrieve', 'filings', 'blue'), ('Draft', 'claims', 'amber'), ('Verify', 'numbers', 'red')], [['As of', 'a date'], ['MNPI,', 'licenses'], ['10-K, calls,', 'research'], ['Each with', 'a citation'], ['Fail →', 'fix or flag']], ('CITE AND VERIFY', 'Every figure must trace to its cited passage.', 'blue')), 'blue', ['<b>Entitle</b>', '<b>Retrieve</b>', '<b>Draft</b>', '<b>Verify</b>'], "16.1.2."),
       ('Catching a Wrong Figure', MX([('Check', 'teal')], [('Revenue 12.4 billion', ['✓ in 10-K p.41']), ('Margin 18.2%', ['✓ in 10-K p.41']), ('Net debt “fell to 2.4 billion”', ['✗ source says 3.1 billion'])], 230, ('NUMBER CHECK IN CODE', 'Unsupported figures go back to the model or the analyst. 16.1.2 notebook.', 'red')), 'red', ['<b>2</b> pass', '<b>1</b> fails', '<b>Show</b> source', '<b>Code</b> check'], "Synthetic filings."),
       ('Finance Specifics', MX([('Response', 'purple')], [('Numbers dominate', ['Structured extraction']), ('MNPI walls', ['Entitlements at retrieval']), ('Point in time', ['As-of dates']), ('Research rules', ['Analyst authors; review'])], 170, ('LICENSED DATA HAS TERMS', 'Respect vendor limits on storage and display.', 'purple')), 'purple', ['<b>Extract</b>', '<b>Walls</b>', '<b>Dates</b>', '<b>Rules</b>'], "16.1.2 table.")],
      [('Trusting fluency', 'Wrong figures', 'Verify numbers'), ('Ignoring walls', 'MNPI leaks', 'Entitlements'), ('No as-of date', 'Mixed data', 'Stamp dates'), ('No golden set', 'Unknown quality', 'Analyst evals'), ('Copilot as author', 'Rule breaches', 'Analyst signs')],
      ['<b>Cite</b>', '<b>Verify</b>', '<b>Entitle</b>', '<b>Evaluate</b>'], "Ask: how would you catch a wrong number today?"),
    M(3, 'Underwriting', 'blue', 'Finance', 'Where should agents help in credit decisions, and where should they not?',
      [('Roles', 'gather to decide', 'blue'), ('Bands', 'review the middle', 'amber'), ('Fairness', 'monitor groups', 'red')],
      ['Agents <b>prepare</b>', 'Validated model <b>scores</b>', '<b>Reasons</b> from drivers', '<b>Monitor</b> groups'], "Most delay is documents, not decisions.",
      [('Agent Roles', MX([('Agent', 'blue'), ('Control', 'purple')], [('Gather', ['Chase documents', 'Consent']), ('Extract', ['Ratios', 'Spot checks']), ('Score', ['Call the model', 'Validated']), ('Decide', ['Clear cases', 'Review band'])], 120, ('PREPARE, DON’T DECIDE', 'Credit decisions stay explainable and validated.', 'blue')), 'blue', ['<b>Gather</b>', '<b>Extract</b>', '<b>Score</b>', '<b>Band</b>'], "16.1.3 table."),
       ('Bands on 10,000 Applications', BARS('DECISIONS · 16.1.3 NOTEBOOK', [('approve', 6644, 'green', '6,644'), ('human review', 1565, 'amber', '1,565'), ('decline (with reasons)', 1791, 'red', '1,791')], 7000, ('TYPICAL DECLINE REASONS', 'Late payments and debt-to-income, from the model’s drivers.', 'amber')), 'amber', ['<b>Approve</b>', '<b>Review</b>', '<b>Decline</b>', '<b>Reasons</b>'], "Synthetic applications."),
       ('Outcomes by Group', MX([('Approved', 'green'), ('Review', 'amber')], [('Group A', ['67%', '16%']), ('Group B', ['66%', '16%'])], 140, ('MONITOR EVEN IF GROUP IS NOT AN INPUT', 'Proxies can create gaps in real data; compare errors too.', 'red')), 'red', ['<b>Similar</b> here', '<b>Proxies</b>', '<b>Errors</b> too', '<b>Document</b>'], "Fair lending.")],
      [('LLM decides credit', 'Unexplainable', 'Validated model'), ('Generic reasons', 'Bad notices', 'Model drivers'), ('No group monitoring', 'Hidden disparity', 'Monitor'), ('Unchecked extraction', 'Bad inputs', 'Sample audits'), ('No review band', 'Edge-case errors', 'Human middle')],
      ['<b>Prepare</b>', '<b>Explain</b>', '<b>Monitor</b>', '<b>Review</b>'], "Ask: where does your underwriting time really go?"),
    M(4, 'Fraud Investigation', 'blue', 'Finance', 'How can an agent speed investigations without taking actions?',
      [('Graph', 'link entities', 'blue'), ('Evidence', 'cited narrative', 'teal'), ('Guardrails', 'no tipping off', 'red')],
      ['<b>Link</b> accounts', '<b>Gather</b> evidence', '<b>Cite</b> every sentence', 'Investigators <b>decide</b>'], "Most time goes to evidence, not judgment.",
      [('The Loop', FL([('Alert', 'transfer', 'blue'), ('Link', 'graph', 'blue'), ('Evidence', 'systems', 'teal'), ('Narrative', 'cited', 'amber'), ('Investigator', 'decides', 'red')], [['One', 'suspicious'], ['Devices,', 'IPs, payees'], ['Activity', 'per entity'], ['Every line', 'cites'], ['Files', 'reports']], ('THE AGENT NEVER ACTS ON ACCOUNTS', 'No freezes, no customer contact.', 'red')), 'blue', ['<b>Alert</b>', '<b>Graph</b>', '<b>Evidence</b>', '<b>Hand over</b>'], "16.1.4."),
       ('Finding the Ring', MX([('Links', 'teal')], [('Device D9', ['acc1, acc2, acc3']), ('Payee P77', ['acc3, acc4']), ('IP 10.0.0.8', ['acc1, acc4'])], 170, ('FOUR ACCOUNTS, THREE EVIDENCE ITEMS', 'Draft narrative recommends escalation. 16.1.4 notebook.', 'teal')), 'teal', ['<b>Shared</b> device', '<b>Shared</b> payee', '<b>Shared</b> IP', '<b>Ring</b>'], "Synthetic events."),
       ('Guardrails', CA([('NO ACTIONS', 'Agent reads only', ['Investigators act'], 'red'), ('CITATIONS', 'Every sentence', ['Evidence items'], 'teal'), ('LINK STRENGTH', 'Shown', ['Investigators prune'], 'amber'), ('ACCESS', 'Case-scoped', ['Logged'], 'purple')], 2, ('SARS STAY WITH PEOPLE', 'Confidentiality and record retention apply.', 'red')), 'red', ['<b>Read</b> only', '<b>Cite</b>', '<b>Prune</b>', '<b>Log</b>'], "16.1.4 table.")],
      [('Agent freezes accounts', 'Harm, tip-off', 'People act'), ('Uncited narratives', 'Bad reports', 'Cite evidence'), ('Weak links', 'Innocents swept in', 'Weight links'), ('Broad access', 'Privacy', 'Case scope'), ('No feedback', 'No learning', 'Track confirmations')],
      ['<b>Graph</b>', '<b>Cite</b>', '<b>People</b> act', '<b>Scope</b>'], "Ask: how long does evidence gathering take per alert?"),
    M(5, 'Compliance Monitoring', 'blue', 'Finance', 'How do you find real misconduct without drowning reviewers?',
      [('Risks', 'off-channel to pressure', 'blue'), ('Detect', 'rules + model', 'teal'), ('Measure', 'precision, recall', 'amber')],
      ['Know the <b>risks</b>', 'Layer <b>rules and models</b>', 'Measure <b>both</b> rates', '<b>Reviewers</b> decide'], "Broad lexicons create noise.",
      [('Risk Categories', MX([('Example', 'blue')], [('Off-channel', ['Move to personal messaging']), ('Promissory', ['Guaranteed returns']), ('Concealment', ['Delete this chat']), ('Pressure', ['No time to think'])], 170, ('OFF-CHANNEL FINES HAVE BEEN LARGE', 'Capture all approved channels first.', 'blue')), 'blue', ['<b>Channel</b>', '<b>Promise</b>', '<b>Conceal</b>', '<b>Pressure</b>'], "16.1.5 table."),
       ('Rules on Nine Messages', MX([('Result', 'teal')], [('Flagged', ['5 (all real issues)']), ('Precision', ['100%']), ('Recall', ['100% on this tiny set']), ('“ping me on my other number”', ['Missed by every rule'])], 230, ('NARROW RULES, MEASURED', '“Not guaranteed” correctly left alone. 16.1.5 notebook.', 'teal')), 'teal', ['<b>Precise</b>', '<b>Measured</b>', '<b>Paraphrase</b> gap', '<b>Classifier</b>'], "Synthetic messages."),
       ('The Layered Queue', FL([('Capture', 'all channels', 'blue'), ('Rules', 'precise', 'teal'), ('Classifier', 'paraphrase', 'amber'), ('Prioritize', 'explain', 'purple'), ('Review', 'labels', 'green')], [['Incl. approved', 'apps'], ['High', 'precision'], ['Catches', 'variants'], ['Group into', 'cases'], ['Feed back', 'to model']], ('REVIEW A SAMPLE OF UNFLAGGED', 'Recall needs testing too.', 'amber')), 'amber', ['<b>Capture</b>', '<b>Layer</b>', '<b>Prioritize</b>', '<b>Learn</b>'], "Rules plus models.")],
      [('Broad lexicons', 'False positives', 'Precise + model'), ('Precision only', 'Misses hidden', 'Measure recall'), ('One language', 'Gaps', 'Test by language'), ('No change control', 'Drift', 'Model inventory'), ('Agent decides', 'No accountability', 'Reviewers')],
      ['<b>Layer</b>', '<b>Recall</b>', '<b>Languages</b>', '<b>Review</b>'], "Ask: what is your surveillance false-positive rate?"),
    M(6, 'Quant & Execution', 'blue', 'Finance', 'How do you use agents in trading without fooling yourself or blowing up?',
      [('Hygiene', 'backtest traps', 'red'), ('Research', 'review, holdout', 'teal'), ('Execution', 'pre-trade checks', 'purple')],
      ['Spot <b>look-ahead</b>', 'Count <b>trials</b>', '<b>Pre-trade</b> checks', '<b>Kill switch</b>'], "Fast code means fast bad backtests.",
      [('A Bug That Looks Like Genius', MX([('Return', 'gray'), ('Sharpe', 'amber')], [('Momentum, 5 bps costs', ['−56%', '−0.45']), ('Look-ahead bug, no costs', ['+1,588%', '21'])], 200, ('TOO GOOD TO BE TRUE', 'Random-walk prices; suspicious results are bugs. 16.1.6 notebook.', 'red')), 'red', ['<b>Costs</b>', '<b>Look-ahead</b>', '<b>Holdouts</b>', '<b>Doubt</b>'], "Synthetic prices."),
       ('Pre-Trade Checks', MX([('Result', 'purple')], [('ACME 500k', ['ACCEPT']), ('ACME 1.5m', ['REJECT: position limit']), ('BETA 600k', ['RESIZE: over 10% ADV']), ('XYZ 10k', ['REJECT: restricted list'])], 140, ('LIMITS LIVE OUTSIDE THE MODEL', 'Deterministic, firm-controlled. 16.1.6 notebook.', 'purple')), 'purple', ['<b>Accept</b>', '<b>Resize</b>', '<b>Reject</b>', '<b>Outside</b>'], "Market access."),
       ('Research vs Execution', CP([dict(t='Agent in research', s='false discoveries', c='teal', items=['→ hygiene checklist', '→ holdouts, trial counts', '→ human approval'], foot=('HARM', 'slow')), dict(t='Agent in execution', s='fast loss', c='red', items=['⚠ pre-trade checks', '⚠ kill switch', '✓ firm-controlled limits'], foot=('HARM', 'minutes'))]), 'amber', ['<b>Rigor</b>', '<b>Limits</b>', '<b>Approval</b>', '<b>Stop</b>'], "Rule 15c3-5; MiFID RTS 6.")],
      [('Believing high Sharpe', 'Bug goes live', 'Out-of-sample'), ('Limits in prompts', 'Bypassed', 'Deterministic checks'), ('No kill switch', 'Runaway', 'Auto + manual'), ('Ignoring costs', 'Paper profits', 'Fees, impact'), ('Uncounted trials', 'Overfit', 'Research log')],
      ['<b>Doubt</b>', '<b>Limits</b>', '<b>Stop</b>', '<b>Log</b>'], "Ask: where do your trading limits live?"),
    # ---------------- HEALTHCARE ----------------
    M(7, 'Health Regulation', 'teal', 'Healthcare', 'Which three questions decide how a healthcare agent is built?',
      [('PHI', 'HIPAA', 'teal'), ('Device?', 'four CDS criteria', 'purple'), ('Safety', 'hazard log', 'red')],
      ['Ask <b>PHI?</b>', 'Ask <b>device?</b>', 'Build a <b>safety case</b>', 'Then <b>controls</b>'], "Answer these before building.",
      [('The Regimes', MX([('Scope', 'teal')], [('HIPAA', ['PHI privacy, security, BAAs']), ('FDA device rules', ['AI-enabled device software; PCCP']), ('CMS-0057-F', ['Prior-auth APIs and timelines']), ('EU AI Act + MDR', ['AI devices high-risk (Aug 2028)'])], 170, ('OVER 1,600 AI-ENABLED DEVICES AUTHORIZED', 'FDA public list.', 'teal')), 'teal', ['<b>HIPAA</b>', '<b>FDA</b>', '<b>CMS</b>', '<b>EU</b>'], "16.2.1 table."),
       ('Is It a Device?', MX([('Lab summary', 'green'), ('ECG analyzer', 'red')], [('No images or signals', ['✓', '✗']), ('Uses medical info', ['✓', '✓']), ('Supports a clinician', ['✓', '✓']), ('Basis reviewable', ['✓', '✗'])], 190, ('ALL FOUR → LIKELY NON-DEVICE CDS', 'FDA updated CDS guidance in January 2026. 16.2.1 notebook.', 'purple')), 'purple', ['<b>Criterion 1</b>', '<b>Criterion 4</b>', '<b>Review</b>', '<b>Early</b>'], "Screen early."),
       ('De-identify', CA([('BEFORE', 'Pt John Carter, DOB 03/14/1961, MRN 448812…', [], 'red'), ('AFTER', 'Pt [NAME], DOB [DATE], MRN [ID]…', [], 'green')], 2, ('SAFE HARBOR: 18 IDENTIFIER TYPES', 'Patterns miss free text; add detectors and review.', 'teal')), 'teal', ['<b>Redact</b>', '<b>Detect</b>', '<b>Review</b>', '<b>BAA</b>'], "16.2.1 notebook.")],
      [('PHI without a BAA', 'Violation', 'Agreements'), ('“Just a summary”', 'Unreviewed device', 'CDS screen'), ('Regex only', 'Leaks', 'Detectors + review'), ('No safety case', 'Unmanaged hazards', 'Hazard log'), ('Changing a device freely', 'Non-compliance', 'PCCP')],
      ['<b>PHI</b>', '<b>Device</b>', '<b>Safety</b>', '<b>PCCP</b>'], "Ask: which of your tools might be devices?"),
    M(8, 'Clinical Documentation', 'teal', 'Healthcare', 'How do you stop an ambient scribe from inventing things?',
      [('Pipeline', 'capture to sign', 'teal'), ('Faithfulness', 'entities vs transcript', 'red'), ('Measure', 'edits, flags', 'amber')],
      ['<b>Consent</b> first', 'Check every <b>entity</b>', '<b>Flags</b> first', 'Clinician <b>signs</b>'], "Unsupported content is the main risk.",
      [('The Pipeline', FL([('Consent', 'notice', 'gray'), ('Transcribe', 'speakers', 'blue'), ('Draft', 'SOAP', 'amber'), ('Check', 'entities', 'red'), ('Sign', 'clinician', 'teal')], [['Patient', 'knows'], ['Who said', 'what'], ['Clinic', 'template'], ['Meds, doses,', 'vitals'], ['Author', 'of record']], ('THE CLINICIAN IS THE AUTHOR', 'Draft notes are suggestions until signed.', 'teal')), 'teal', ['<b>Consent</b>', '<b>Draft</b>', '<b>Check</b>', '<b>Sign</b>'], "16.2.2."),
       ('An Invented Statin', MX([('In transcript?', 'teal')], [('Lisinopril (stop)', ['✓']), ('Losartan 50 mg (start)', ['✓']), ('Aspirin 81 mg (continue)', ['✓']), ('Atorvastatin 20 mg (start)', ['✗ flagged'])], 220, ('NOBODY MENTIONED A STATIN', 'The clinician confirms or deletes. 16.2.2 notebook.', 'red')), 'red', ['<b>3</b> supported', '<b>1</b> flagged', '<b>Doses</b> next', '<b>Vitals</b> ✓'], "Synthetic visit."),
       ('Measure Errors', CA([('HALLUCINATION', 'By entity type', ['Meds, doses, findings'], 'red'), ('OMISSION', 'Missed content', ['vs final note'], 'amber'), ('EDITS', 'Edit rate', ['by clinic'], 'blue'), ('AUDIT', 'Signed notes', ['random sample'], 'purple')], 2, ('NOT JUST MINUTES SAVED', 'Track the error you fear.', 'amber')), 'amber', ['<b>Hallucination</b>', '<b>Omission</b>', '<b>Edits</b>', '<b>Audit</b>'], "Evaluation.")],
      [('Signing unread', 'Errors in record', 'Flags first'), ('No consent', 'Trust, legal', 'Notice, opt-out'), ('Time saved only', 'Errors unseen', 'Error metrics'), ('Upcoding', 'Billing risk', 'Tie to discussion'), ('No BAA', 'PHI exposure', 'Agreement')],
      ['<b>Entities</b>', '<b>Flags</b>', '<b>Consent</b>', '<b>Measure</b>'], "Ask: how would you know your scribe invented something?"),
    M(9, 'Prior Authorization', 'teal', 'Healthcare', 'How do agents cut prior-authorization delays safely?',
      [('Workflow', 'criteria to submit', 'teal'), ('Rules', 'CMS-0057-F', 'purple'), ('Two sides', 'provider, payer', 'amber')],
      ['Evidence per <b>criterion</b>', 'Track <b>deadlines</b>', 'Use <b>FHIR APIs</b>', 'Clinicians <b>decide</b>'], "Paperwork is the bottleneck.",
      [('The Packet', MX([('Evidence', 'teal')], [('Knee osteoarthritis', ['✓ dx M17.11']), ('12+ weeks conservative therapy', ['✓ 14 weeks']), ('Severe imaging', ['✓ x-ray']), ('BMI under 40', ['✓ 33'])], 230, ('READY FOR CLINICIAN SIGN-OFF', 'Total knee arthroplasty request. 16.2.3 notebook.', 'teal')), 'teal', ['<b>Criteria</b>', '<b>Evidence</b>', '<b>Gaps</b>', '<b>Sign</b>'], "Synthetic patient."),
       ('CMS-0057-F Timelines', MX([('Requirement', 'purple')], [('Expedited decision', ['72 hours (from 2026)']), ('Standard decision', ['7 calendar days (from 2026)']), ('Prior Authorization API', ['FHIR, from January 2027']), ('Provider and Payer-to-Payer APIs', ['From January 2027'])], 220, ('SENT 28 DEC 09:00', 'Expedited due 31 Dec 09:00; standard due 4 Jan 2027.', 'purple')), 'purple', ['<b>72 h</b>', '<b>7 days</b>', '<b>FHIR</b>', '<b>2027</b>'], "Impacted payers."),
       ('Two Sides', CP([dict(t='Provider side', s='assemble packet', c='teal', items=['→ fetch criteria', '→ match evidence, fill gaps', '✓ clinician confirms necessity'], foot=('GAIN', 'fewer RFIs')), dict(t='Payer side', s='review requests', c='amber', items=['→ auto-approve clear cases', '⚠ denials need clinical review', '⚠ state rules on AI denials'], foot=('GAIN', 'faster approvals'))]), 'amber', ['<b>Assemble</b>', '<b>Approve</b>', '<b>Review</b> denials', '<b>State</b> rules'], "16.2.3 table.")],
      [('Incomplete packets', 'RFIs, delays', 'Check criteria'), ('Automated denials', 'Harm', 'Clinical review'), ('Ignoring deadlines', 'Escalations', 'Track windows'), ('Portal scraping', 'Fragile', 'FHIR APIs'), ('One payer’s rules everywhere', 'Errors', 'Per-plan criteria')],
      ['<b>Criteria</b>', '<b>Deadlines</b>', '<b>APIs</b>', '<b>Review</b>'], "Ask: how many hours does one authorization take your staff?"),
    M(10, 'Care Coordination', 'teal', 'Healthcare', 'How do agents keep patients from falling through the cracks after discharge?',
      [('Tasks', 'owner, due, risk', 'teal'), ('Gaps', 'overdue, unowned', 'red'), ('Escalate', 'by risk', 'amber')],
      ['Every task an <b>owner</b>', '<b>Watch</b> signals', 'Escalate by <b>risk</b>', 'Share the <b>minimum</b>'], "The agent watches; people care.",
      [('From Plan to Tasks', FL([('Discharge', 'plan', 'blue'), ('Tasks', 'owned', 'teal'), ('Watch', 'signals', 'blue'), ('Gap?', 'check', 'amber'), ('Act', 'by risk', 'red')], [['Visits, labs,', 'calls'], ['Owner, date,', 'risk'], ['Schedules,', 'results'], ['Overdue or', 'unowned'], ['Escalate or', 'remind']], ('MOST GAPS ARE TASKS NOBODY OWNS', 'Assign owners at creation.', 'teal')), 'teal', ['<b>Plan</b>', '<b>Own</b>', '<b>Watch</b>', '<b>Act</b>'], "16.2.4."),
       ('Two Gaps on 28 December', MX([('Issue', 'red'), ('Action', 'amber')], [('Repeat potassium lab', ['2 days overdue, no owner', 'Escalate now']), ('Medication reconciliation', ['1 day overdue', 'Remind owner'])], 200, ('HIGH RISK ESCALATES; MEDIUM REMINDS', 'Five tasks checked. 16.2.4 notebook.', 'red')), 'red', ['<b>Unowned</b>', '<b>Overdue</b>', '<b>Escalate</b>', '<b>Remind</b>'], "Synthetic plan."),
       ('Across Organizations', CA([('STANDARDS', 'FHIR, Direct, HIE', [], 'blue'), ('MINIMUM', 'Necessary data only', [], 'teal'), ('LOG', 'Every message', [], 'purple'), ('MEASURE', 'vs matched controls', [], 'amber')], 2, ('READMISSIONS, NOT ALERTS', 'Claim impact only against controls (15.11).', 'amber')), 'amber', ['<b>Standards</b>', '<b>Minimum</b>', '<b>Log</b>', '<b>Measure</b>'], "16.2.4.")],
      [('Tasks without owners', 'Dropped care', 'Owner at creation'), ('Alert everyone', 'Fatigue', 'Risk-based'), ('Full records shared', 'Privacy', 'Minimum necessary'), ('Agent does clinical work', 'Unsafe', 'People act'), ('Impact without controls', 'Unproven', 'Matched controls')],
      ['<b>Own</b>', '<b>Risk</b>', '<b>Minimum</b>', '<b>Measure</b>'], "Ask: who owns each post-discharge task today?"),
    M(11, 'Trial Matching', 'teal', 'Healthcare', 'How do agents speed trial recruitment and keep people in charge?',
      [('Parse', 'criteria to checks', 'teal'), ('Explain', 'met, missed, unknown', 'amber'), ('People', 'confirm, contact', 'purple')],
      ['<b>Parse</b> criteria once', '<b>Review</b> the checks', '<b>Explain</b> misses', 'People <b>confirm</b>'], "Explanations save coordinator time.",
      [('Criteria to Checks', FL([('Criteria', 'free text', 'blue'), ('Parse', 'checks', 'amber'), ('Review', 'coordinator', 'purple'), ('Screen', 'records', 'teal'), ('Explain', 'misses', 'green')], [['Eligibility', 'text'], ['Fields,', 'windows'], ['Approve', 'once'], ['Run over', 'patients'], ['What to', 'check']], ('RECENCY WINDOWS MATTER', 'An old HbA1c can make a wrong match.', 'teal')), 'teal', ['<b>Parse</b>', '<b>Review</b>', '<b>Screen</b>', '<b>Explain</b>'], "16.2.5."),
       ('Five Patients, One Trial', MX([('Result', 'amber')], [('P1, P5', ['Eligible']), ('P2', ['Misses HbA1c 7.0–10.5']), ('P3', ['Misses eGFR ≥ 45']), ('P4', ['Misses no insulin use'])], 150, ('5 OF 5 AGREE WITH COORDINATORS', 'Each miss says what to check. 16.2.5 notebook.', 'amber')), 'amber', ['<b>2</b> eligible', '<b>3</b> explained', '<b>5/5</b> agree', '<b>Fix</b> data'], "Synthetic patients."),
       ('Privacy and Fairness', CA([('HIPAA', 'Authorizations or waivers', [], 'teal'), ('IRB', 'Approved outreach', [], 'purple'), ('CARE TEAM', 'Makes contact', [], 'blue'), ('FAIRNESS', 'Missing data by group', [], 'red')], 2, ('THE AGENT NEVER CONTACTS PATIENTS', 'Outreach through the care team.', 'purple')), 'purple', ['<b>HIPAA</b>', '<b>IRB</b>', '<b>Care team</b>', '<b>Fairness</b>'], "16.2.5.")],
      [('Unreviewed parsing', 'Wrong screens', 'Review checks'), ('Ignoring recency', 'Wrong matches', 'Windows'), ('Direct contact', 'Trust, consent', 'Care team'), ('No explanations', 'Re-screening', 'List misses'), ('Ignoring fairness', 'Narrow recruitment', 'Check groups')],
      ['<b>Parse</b>', '<b>Explain</b>', '<b>Consent</b>', '<b>Fairness</b>'], "Ask: how many charts do your coordinators read per enrollee?"),
    # ---------------- TELECOM ----------------
    M(12, 'Network Ops & AIOps', 'purple', 'Telecom', 'How do operators move toward autonomous networks safely?',
      [('Correlate', 'topology', 'blue'), ('Gate', 'by risk', 'purple'), ('Levels', 'L2 to L4', 'amber')],
      ['<b>Correlate</b> with topology', '<b>Gate</b> actions by risk', '<b>Verify</b> and roll back', 'Climb <b>levels</b>'], "Level 4 comes domain by domain.",
      [('Five Alarms, Two Causes', MX([('Explains', 'blue')], [('agg-sw-3 (root cause)', ['cell-101, 102, 103 + itself']), ('cell-201', ['its own latency alarm'])], 220, ('ONE TICKET INSTEAD OF FOUR', 'Topology turns a storm into causes. 16.3.1 notebook.', 'blue')), 'blue', ['<b>Topology</b>', '<b>Parents</b>', '<b>Suppress</b>', '<b>One</b> ticket'], "Synthetic topology."),
       ('Gate by Risk', MX([('Example', 'gray'), ('Autonomy', 'purple')], [('Low, in runbook', ['Restart a port', 'L4: act, notify']), ('Medium', ['Rebalance traffic', 'L3: approve first']), ('High or novel', ['Reroute core', 'L2: recommend'])], 150, ('TM FORUM AUTONOMOUS NETWORKS: L0–L5', 'Agentic AI drives the 2026 push to Level 4.', 'purple')), 'purple', ['<b>Low</b> acts', '<b>Medium</b> asks', '<b>High</b> advises', '<b>Verify</b>'], "16.3.1 table."),
       ('Measure Outcomes', CA([('MTTR', 'Detect and repair', [], 'blue'), ('TICKETS', 'Per incident', [], 'teal'), ('AUTO', 'Share closed automatically', [], 'amber'), ('ROLLBACK', 'False-action rate', [], 'red')], 2, ('L4 NEEDS GOOD DATA', 'Accurate topology, runbooks, verification and rollback.', 'amber')), 'amber', ['<b>MTTR</b>', '<b>Tickets</b>', '<b>Auto</b>', '<b>Rollback</b>'], "16.3.1.")],
      [('Automate every fix', 'Bigger outages', 'Gate by risk'), ('No topology', 'Symptoms fixed', 'Accurate inventory'), ('No verification', 'Fake success', 'Verify recovery'), ('No rollback', 'Stuck changes', 'Rollback plans'), ('L4 everywhere at once', 'Failures', 'Domain by domain')],
      ['<b>Correlate</b>', '<b>Gate</b>', '<b>Verify</b>', '<b>Domains</b>'], "Ask: which runbook actions are safe to automate?"),
    M(13, 'Customer Care', 'purple', 'Telecom', 'Which care requests can an agent resolve, and which must go to people?',
      [('Route', 'by intent', 'blue'), ('Act', 'APIs, verified', 'teal'), ('Escalate', 'always-human list', 'red')],
      ['<b>Verify</b> then act', 'Keep an <b>always-human</b> list', 'Check <b>outages</b> first', 'Measure <b>satisfaction</b>'], "Containment alone is the wrong goal.",
      [('A Care Contact', FL([('Customer', 'chat, voice', 'blue'), ('Intent', 'classify', 'amber'), ('Verify', 'identity', 'purple'), ('High risk?', 'list', 'red'), ('Tools', 'act', 'teal')], [['Bill, add-on,', 'outage'], ['What they', 'want'], ['Before any', 'change'], ['SIM swap,', 'cancel'], ['Billing, orders,', 'network']], ('NETWORK-AWARE ANSWERS', 'Confirm outages before troubleshooting scripts.', 'teal')), 'teal', ['<b>Intent</b>', '<b>Verify</b>', '<b>List</b>', '<b>Tools</b>'], "16.3.2."),
       ('5,000 Simulated Contacts', BARS('OUTCOMES · 16.3.2 NOTEBOOK', [('resolved by agent', 63, 'green', '63%'), ('escalated', 35, 'amber', '35%'), ('asked for verification', 2, 'gray', '2%')], 100, ('SIM SWAPS ALWAYS GO TO PEOPLE', 'Cancellations to retention; unclear intents escalate.', 'amber')), 'amber', ['<b>63%</b> resolved', '<b>Escalate</b> risk', '<b>Verify</b>', '<b>Satisfaction</b>'], "Simulation."),
       ('The Always-Human List', MX([('Why', 'red')], [('SIM swap, port-out', ['Account takeover route']), ('Cancellation', ['Retention, consent']), ('Vulnerable customers', ['Duty of care']), ('Unclear after two tries', ['Avoid loops'])], 200, ('DISCLOSE THE AI (EU ART. 50)', 'Hand off with context; never make customers repeat.', 'red')), 'red', ['<b>Fraud</b>', '<b>Consent</b>', '<b>Care</b>', '<b>Loops</b>'], "16.3.2 table.")],
      [('Containment only', 'Churn', 'Satisfaction too'), ('Agent SIM swaps', 'Fraud', 'Trained staff'), ('Ignoring outages', 'Useless scripts', 'Network data'), ('No context handoff', 'Repeat contacts', 'Pass context'), ('No disclosure', 'Non-compliance', 'Tell customers')],
      ['<b>Verify</b>', '<b>List</b>', '<b>Network</b>', '<b>Satisfaction</b>'], "Ask: what share of your contacts are routine?"),
    M(14, 'Churn Prevention', 'purple', 'Telecom', 'Who should get a retention offer?',
      [('Types', 'persuadable to lost', 'blue'), ('Uplift', 'offer effect', 'teal'), ('Holdouts', 'measure', 'amber')],
      ['Target <b>uplift</b>', 'Not <b>churn risk</b>', 'Keep <b>holdouts</b>', 'Fix <b>root causes</b>'], "Who will leave is not who you can keep.",
      [('Four Kinds of Customer', MX([('Target?', 'teal')], [('Persuadable', ['Yes: offer changes outcome']), ('Sure thing', ['No: stays anyway']), ('Lost cause', ['No: leaves anyway']), ('Do not disturb', ['No: offer triggers churn'])], 170, ('ONLY ONE GROUP IS WORTH AN OFFER', 'Uplift modeling finds it.', 'teal')), 'teal', ['<b>Persuadable</b>', '<b>Sure</b>', '<b>Lost</b>', '<b>Disturb</b>'], "16.3.3 table."),
       ('Risk vs Uplift', MX([('Net value', 'green')], [('Top 2,000 by churn risk', ['−42,009 (loss)']), ('Top 2,000 by estimated uplift', ['+69,475'])], 250, ('SAME BUDGET, OPPOSITE RESULT', '20,000 customers; 400 value, 30 per offer. 16.3.3 notebook.', 'green')), 'green', ['<b>Risk</b> loses', '<b>Uplift</b> earns', '<b>Same</b> budget', '<b>Cost</b> counts'], "Simulation."),
       ('Learn Uplift Honestly', FL([('Randomize', 'offers', 'blue'), ('Learn', 'effect', 'teal'), ('Target', 'value − cost', 'amber'), ('Offer', 'agent', 'purple'), ('Holdout', 'measure', 'green')], [['Sample of', 'customers'], ['By segment', 'or model'], ['Within', 'budget'], ['Channel,', 'timing'], ['Keep', 'measuring']], ('INCREMENTAL, NOT RAW RETENTION', 'Report against a holdout (15.11).', 'amber')), 'amber', ['<b>Randomize</b>', '<b>Learn</b>', '<b>Target</b>', '<b>Holdout</b>'], "16.3.3.")],
      [('Target by risk', 'Wasted offers', 'Uplift'), ('No holdout', 'Unproven', 'Controls'), ('Ignoring negative uplift', 'Triggered churn', 'Watch segments'), ('Discount over fix', 'Repeat issues', 'Fix root cause'), ('Unfair offers', 'Complaints', 'Review allocation')],
      ['<b>Uplift</b>', '<b>Holdout</b>', '<b>Fix</b>', '<b>Fair</b>'], "Ask: does your campaign report incremental retention?"),
    M(15, 'Field Dispatch', 'purple', 'Telecom', 'How do optimizers, agents and dispatchers share the work?',
      [('Problem', 'skill, SLA, travel', 'blue'), ('Roles', 'optimizer, agent', 'teal'), ('Overrides', 'feedback', 'amber')],
      ['Try <b>remote fix</b>', '<b>Optimize</b> with a solver', '<b>Explain</b> with an agent', 'Learn from <b>overrides</b>'], "LLMs explain; solvers compute.",
      [('Ordering by SLA', MX([('SLA misses', 'red'), ('Travel', 'gray')], [('First come, first served', ['6', '394 km']), ('Tightest SLA first', ['0', '424 km'])], 210, ('18 JOBS, 6 TECHNICIANS', 'A small change removed all misses. 16.3.4 notebook.', 'teal')), 'teal', ['<b>6</b> → <b>0</b>', '<b>+30 km</b>', '<b>Trade-off</b>', '<b>Explain</b>'], "Simulation."),
       ('Who Does What', MX([('Tool', 'teal')], [('Assignment and routing', ['Optimizer (heuristics, solvers)']), ('Explanations, changes', ['LLM agent calling the optimizer']), ('Customer updates', ['Agent messages, windows']), ('Judgment', ['Dispatcher overrides'])], 200, ('NOT AN LLM DOING THE MATH', 'Plausible schedules are not good schedules.', 'teal')), 'teal', ['<b>Solver</b>', '<b>Agent</b>', '<b>Customer</b>', '<b>Dispatcher</b>'], "16.3.4 table."),
       ('Before the Truck Rolls', CA([('REMOTE', 'Diagnostics first', ['16.3.1'], 'blue'), ('SKILLS', 'Right technician', [], 'teal'), ('WINDOWS', 'Honest arrival times', [], 'amber'), ('OVERRIDES', 'Captured as feedback', [], 'purple')], 2, ('TRUCK ROLLS ARE A TOP COST', 'Avoid visits that a remote fix can solve.', 'amber')), 'amber', ['<b>Remote</b>', '<b>Skills</b>', '<b>Windows</b>', '<b>Feedback</b>'], "16.3.4.")],
      [('LLM does the math', 'Poor plans', 'Solver as tool'), ('Ignoring overrides', 'Lost trust', 'Capture feedback'), ('Dispatching fixable issues', 'Wasted rolls', 'Remote first'), ('Vague windows', 'Complaints', 'Honest windows'), ('Static plans', 'Missed SLAs', 'Replan on changes')],
      ['<b>Solver</b>', '<b>Explain</b>', '<b>Remote</b>', '<b>Replan</b>'], "Ask: how many truck rolls could have been remote fixes?"),
    M(16, 'TM Forum & CAMARA', 'purple', 'Telecom', 'Why should telecom agents speak standard APIs?',
      [('TMF APIs', 'catalog to service', 'blue'), ('CAMARA', 'network APIs', 'teal'), ('As tools', 'MCP, audit', 'purple')],
      ['Know <b>TMF</b> APIs', 'Use <b>CAMARA</b> signals', 'Wrap as <b>MCP tools</b>', '<b>Audit</b> every call'], "Standards make agents portable.",
      [('Core Open APIs', MX([('Does', 'blue')], [('TMF620 Product Catalog', ['Offerings and prices']), ('TMF622 Product Ordering', ['Create, track orders']), ('TMF621 Trouble Ticket', ['Open, update tickets']), ('TMF641 Service Ordering', ['Orders → service changes'])], 220, ('PART OF THE OPEN DIGITAL ARCHITECTURE', 'ODA components expose these APIs.', 'blue')), 'blue', ['<b>Catalog</b>', '<b>Order</b>', '<b>Ticket</b>', '<b>Service</b>'], "16.3.5 table."),
       ('An Order With a Fraud Check', MX([('Result', 'teal')], [('+15550001: SIM swap 6 h ago', ['Blocked → fraud team']), ('+15550002: no recent swap', ['Fiber order acknowledged']), ('Trouble ticket', ['Submitted']), ('Audit log', ['5 calls recorded'])], 220, ('CAMARA SIM SWAP BEFORE RISKY CHANGES', 'Banks use the same signal (16.1.4). 16.3.5 notebook.', 'teal')), 'teal', ['<b>Check</b>', '<b>Block</b>', '<b>Order</b>', '<b>Audit</b>'], "Synthetic tools."),
       ('Proprietary vs Open', CP([dict(t='Proprietary integrations', s='per vendor', c='gray', items=['✗ breaks on vendor change', '✗ custom tools per system', '⚠ varied security'], foot=('RESULT', 'lock-in')), dict(t='Open APIs as tools', s='standard', c='purple', items=['✓ portable across vendors', '✓ reusable schemas', '✓ scoped, audited per call'], foot=('RESULT', 'portable agents'))]), 'purple', ['<b>Portable</b>', '<b>Reusable</b>', '<b>Scoped</b>', '<b>Audited</b>'], "16.3.5.")],
      [('Custom APIs per vendor', 'Breakage', 'Open APIs'), ('Broad credentials', 'Any account changed', 'Scoped tools'), ('Skipping SIM-swap checks', 'Takeovers', 'CAMARA first'), ('Unpinned versions', 'Surprises', 'Pin schemas'), ('Location without consent', 'Privacy breach', 'Explicit consent')],
      ['<b>Open</b>', '<b>Scoped</b>', '<b>Signals</b>', '<b>Consent</b>'], "Ask: which of your BSS calls follow TMF specs?"),
    M(17, 'Slices & SLAs', 'purple', 'Telecom', 'How does an agent keep a network slice inside its SLA?',
      [('Intent', 'SLA target', 'blue'), ('Forecast', 'act early', 'teal'), ('Guardrails', 'caps, escalate', 'red')],
      ['Turn <b>intent</b> into targets', '<b>Forecast</b> breaches', 'Act within <b>caps</b>', '<b>Escalate</b> at limits'], "Queues make latency jump near capacity.",
      [('Forecast, Then Act', FL([('Intent', '< 20 ms', 'blue'), ('Monitor', 'metrics', 'blue'), ('Forecast', '10 min', 'amber'), ('Within cap?', 'check', 'purple'), ('Add', 'capacity', 'teal')], [['Customer', 'goal'], ['Latency,', 'load'], ['Trend', 'ahead'], ['Max +30%', 'borrowing'], ['Or escalate', 'to operator']], ('PROTECTED SLICES ARE NEVER BORROWED FROM', 'Emergency services get the strictest guardrails.', 'red')), 'teal', ['<b>Intent</b>', '<b>Forecast</b>', '<b>Cap</b>', '<b>Escalate</b>'], "16.3.6."),
       ('A Stadium Event', BARS('MINUTES OVER THE 20 MS SLA (OF 120) · 16.3.6 NOTEBOOK', [('no agent', 98, 'red', '98'), ('forecast-and-act agent', 43, 'green', '43')], 120, ('CAP REACHED AT MINUTE 34', 'Remaining breaches are where the agent must escalate.', 'amber')), 'amber', ['<b>98</b> → <b>43</b>', '<b>Early</b> action', '<b>Cap</b> holds', '<b>Escalate</b>'], "Simulation."),
       ('Static vs Agent', CP([dict(t='Static provisioning', s='fixed capacity', c='gray', items=['✗ over-provision or breach', '→ simple', '→ penalties likely'], foot=('COST', 'high either way')), dict(t='Forecast-and-act agent', s='capacity when needed', c='teal', items=['✓ early scaling', '✓ caps protect others', '⚠ needs trusted measurement'], foot=('COST', 'matched to demand'))]), 'teal', ['<b>Static</b>', '<b>Dynamic</b>', '<b>Caps</b>', '<b>Measure</b>'], "16.3.6.")],
      [('React after breach', 'Spikes', 'Forecast'), ('Unlimited borrowing', 'Starved slices', 'Caps'), ('Silent at cap', 'Customer finds out', 'Escalate'), ('Untrusted measurement', 'SLA disputes', 'Agreed method'), ('Auto-changes to critical slices', 'Safety risk', 'Human approval')],
      ['<b>Forecast</b>', '<b>Cap</b>', '<b>Escalate</b>', '<b>Measure</b>'], "Ask: what is your slice SLA measurement method?"),
    # ---------------- CROSS-DOMAIN ----------------
    M(18, 'Cross-Domain Patterns', 'amber', 'Patterns', 'What do finance, healthcare and telecom agents have in common?',
      [('Patterns', 'counted', 'amber'), ('Platform', 'build once', 'green'), ('Lessons', 'five rules', 'purple')],
      ['<b>Count</b> the patterns', 'Build <b>once</b>', 'Keep <b>domain</b> logic', 'Apply the <b>lessons</b>'], "Patterns repeat; rules do not.",
      [('Patterns Across 15 Agents', BARS('AGENTS USING EACH PATTERN · 16.4 NOTEBOOK', [('evidence trail', 15, 'amber', '15'), ('human review', 12, 'purple', '12'), ('deterministic limits', 8, 'red', '8'), ('standard APIs', 7, 'blue', '7'), ('citations / monitors / forecast', 5, 'teal', '5 each')], 15, ('FIVE PATTERNS IN ALL THREE DOMAINS', 'Limits, review, evidence, standard APIs, monitors.', 'amber')), 'amber', ['<b>Evidence</b> 15/15', '<b>Review</b> 12', '<b>Limits</b> 8', '<b>APIs</b> 7'], "16.4 notebook."),
       ('Build Once', MX([('Platform service', 'green')], [('Evidence trail', ['Tracing and audit store (15.3)']), ('Human review', ['Review queues (10.6)']), ('Limits', ['Policy engine (15.5)']), ('Monitors', ['Evals and drift (18.1)']), ('Standard APIs', ['MCP tool registry (12.6)'])], 170, ('DOMAIN TEAMS WRITE DOMAIN LOGIC', 'The second agent ships much faster.', 'green')), 'green', ['<b>Trail</b>', '<b>Queue</b>', '<b>Policy</b>', '<b>Registry</b>'], "15.10 architecture."),
       ('Five Lessons', CA([('1', 'Agents prepare; people decide', [], 'purple'), ('2', 'Limits outside the model', [], 'red'), ('3', 'Measure the error you fear', [], 'amber'), ('4', 'Map rules by activity', [], 'blue'), ('5', 'Start narrow, widen with evidence', [], 'green')], 3, ('THE SAME IN EVERY INDUSTRY', 'Bank, hospital or operator.', 'purple')), 'purple', list(AN), "16.4.")],
      [('Rebuild controls per agent', 'Slow, inconsistent', 'Platform'), ('Copy rules across domains', 'Wrong obligations', 'Re-map'), ('Full autonomy first', 'Early failures', 'Start narrow'), ('Time saved only', 'Hidden harm', 'Error metrics'), ('No shared registry', 'Tool sprawl', 'One registry')],
      ['<b>Platform</b>', '<b>Re-map</b>', '<b>Narrow</b>', '<b>Measure</b>'], "Ask: which controls have you built more than once?"),
    dict(id=19, name='Wrap-up', c='gray', slides=[
        S(title='Phase 16 in One Slide', svg=lambda: t_cards([('FINANCE', 'Map by activity; verify numbers; limits outside', '', 'blue'), ('HEALTHCARE', 'PHI, device, safety; check every entity', '', 'teal'), ('TELECOM', 'Gate by risk; standard APIs; forecast then act', '', 'purple'), ('PATTERNS', 'Evidence, review, limits: build once', '', 'amber')], cols=2, cls='ts'), acc='amber', bullets=['Three <b>industries</b>', '<b>15</b> agents', '<b>18</b> notebooks', 'Next: <b>Phase 17</b>'], notes="One idea per domain."),
        S(title='Mini Project: A Domain Agent Blueprint', svg=lambda: t_flow([('1 · Pick', 'one agent', 'blue'), ('2 · Rules', 'map', 'purple'), ('3 · Flow', 'prepare, decide', 'teal'), ('4 · Controls', 'limits, review', 'red'), ('5 · Measure', 'the error', 'amber')], details=[['From your', 'industry'], ['16.x.1', 'mapper'], ['Who decides', 'what'], ['Outside', 'the model'], ['You fear', 'most']], banner=('MINI PROJECT · ABOUT 4 HOURS', 'Write a two-page blueprint for one domain agent and adapt its notebook.', 'amber')), acc='amber', bullets=['<b>Agent</b>', '<b>Rules</b>', '<b>Controls</b>', '<b>Metrics</b>'], notes="A strong portfolio piece."),
        S(title='What’s Next', svg=lambda: t_cards([('PRACTICE', 'Run the 18 notebooks', ['Synthetic data'], 'teal'), ('NEXT', 'Phase 17 frontier topics', ['Where agents are heading'], 'purple'), ('BUILD', 'Phase 18 capstones', ['Production ready'], 'amber')], cols=3, banner=('YOU CAN NOW', 'Design agents for regulated industries with the right controls.', 'green')), acc='green', bullets=['Run the <b>notebooks</b>', 'Read <b>Phase 17</b>', 'Build in <b>Phase 18</b>', 'Press <b>M</b>'], notes="Not legal advice; confirm with your teams."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

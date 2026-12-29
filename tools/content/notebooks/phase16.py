import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-16/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/domain-deep-dives/'


def intro(ch, path, title, does, minutes):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 16 · [Chapter {ch}]({SITE}{path})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Plain Python with synthetic data, no API key. Nothing here is legal, clinical or investment advice.""")


md = lambda t: ('md', t)
code = lambda t: ('code', t)
which = sys.argv[1:] or ['all']
A = lambda k: 'all' in which or k in which

# ---------------- FINANCE ----------------
if A('f1'):
    build(OUT + '16-1-1-finance-obligation-mapper.ipynb', [
        intro('16.1.1', 'finance/16-1-1-financial-services-regulatory-landscape-for-agentic-ai', 'Map an agent to its obligations',
              ['Describe a financial agent by what it does', 'Map it to the regimes that apply (US, EU, Singapore)', 'Produce a control checklist'], 10),
        code('''agent = {'name': 'small-business credit assistant', 'jurisdictions': ['US', 'EU', 'SG'], 'decides_credit': True,
         'customer_facing': True, 'uses_third_party_model': True, 'touches_aml': False, 'gives_investment_advice': False}
REGIMES = [
  ('US', lambda a: True, 'Model risk guidance SR 26-2 / OCC 2026-13 (replaced SR 11-7, Apr 2026); GenAI/agentic AI covered by your own governance pending an RFI'),
  ('US', lambda a: a['decides_credit'], 'Fair lending (ECOA / Reg B): adverse-action reasons, no prohibited bases'),
  ('US', lambda a: a['gives_investment_advice'], 'SEC / FINRA conduct, recordkeeping and supervision rules'),
  ('EU', lambda a: a['decides_credit'], 'EU AI Act: creditworthiness assessment is Annex III high-risk (obligations from 2 Dec 2027)'),
  ('EU', lambda a: a['customer_facing'], 'EU AI Act Art. 50: tell people they are interacting with AI'),
  ('EU', lambda a: True, 'DORA: ICT third-party risk, resilience testing, incident reporting'),
  ('SG', lambda a: True, 'MAS Guidelines on AI Risk Management (Oct 2026; effective after 12-month transition)'),
  ('ANY', lambda a: a['uses_third_party_model'], 'Third-party risk: accountability stays with the institution'),
  ('ANY', lambda a: a['touches_aml'], 'AML/CFT program and BSA model validation expectations'),
]
applies = [(j, r) for j, test, r in REGIMES if (j in agent['jurisdictions'] or j == 'ANY') and test(agent)]
for j, r in applies: print(f'[{j}] {r}')'''),
        md("## A control checklist from the obligations"),
        code('''controls = ['Inventory entry with owner and risk tier', 'Independent validation before use', 'Explainable adverse-action reasons',
            'Fairness testing by protected group', 'AI disclosure in the customer channel', 'Human review for declines',
            'Vendor due diligence and exit plan', 'Logging and record retention', 'Ongoing monitoring and periodic revalidation']
for c in controls: print('[ ]', c)'''),
        md("One control set covers several regimes (15.7). Legal and compliance confirm what applies; this is a starting map, not advice."),
        md("## Try it yourself\n\nSet `touches_aml=True` and `gives_investment_advice=True`. Which regimes and controls are added?"),
    ])

if A('f2'):
    build(OUT + '16-1-2-research-copilot-grounding.ipynb', [
        intro('16.1.2', 'finance/16-1-2-research-copilot-agent', 'A research copilot that checks its numbers',
              ['Retrieve passages from (synthetic) filings', 'Draft an answer with citations', 'Reject any figure not found in the cited source'], 10),
        code('''import re
filings = {
 'ACME-10K-2026 p.41': 'Revenue for fiscal 2026 was 12.4 billion, up 8 percent. Operating margin was 18.2 percent.',
 'ACME-10K-2026 p.57': 'Net debt at year end was 3.1 billion. The company repurchased 0.9 billion of shares.',
 'ACME-Q3-2026 call': 'Management guided fiscal 2027 revenue growth of 5 to 7 percent.',
}
def retrieve(q, k=2):
    words = set(re.findall(r'[a-z]+', q.lower()))
    return sorted(filings, key=lambda d: -len(words & set(re.findall(r'[a-z]+', filings[d].lower()))))[:k]
def draft(q):  # stands in for the model: one claim is unsupported, as models sometimes do
    return [('Revenue was 12.4 billion in fiscal 2026', 'ACME-10K-2026 p.41'), ('operating margin was 18.2 percent', 'ACME-10K-2026 p.41'),
            ('net debt fell to 2.4 billion', 'ACME-10K-2026 p.57')]
def numbers(s): return set(re.findall(r'\\d+(?:\\.\\d+)?', s))
q = 'What were ACME revenue, margin and net debt in fiscal 2026?'
print('retrieved:', retrieve(q))
for claim, src in draft(q):
    ok = numbers(claim) <= numbers(filings[src])
    print(f'{"OK  " if ok else "FAIL"} {claim}  [{src}]' + ('' if ok else f'  -> not in source; source says: {filings[src]}'))'''),
        md("The number check caught a figure the source does not support (net debt was 3.1 billion). Research copilots must cite, and every figure must trace to its citation; failures go back to the model or to the analyst."),
        md("## Try it yourself\n\nAdd a claim about guidance (“5 to 7 percent growth”) citing the call transcript, and check it."),
    ])

if A('f3'):
    build(OUT + '16-1-3-underwriting-with-reasons.ipynb', [
        intro('16.1.3', 'finance/16-1-3-underwriting-agent', 'Underwriting with reasons and a review band',
              ['Score applications with transparent factors', 'Generate the principal reasons for declines', 'Send borderline cases to a human and check outcomes by group'], 15),
        code('''import random
random.seed(1)
W = {'debt_to_income': -4.0, 'months_in_business': 0.02, 'late_payments': -0.6, 'cash_buffer_months': 0.35}
def score(a): return 1.5 + sum(W[k] * a[k] for k in W)
def reasons(a):   # factors that pulled the score down most, as adverse-action reasons
    contrib = {k: W[k] * a[k] - W[k] * BASE[k] for k in W}
    return [k for k, v in sorted(contrib.items(), key=lambda x: x[1]) if v < 0][:2]
BASE = {'debt_to_income': 0.30, 'months_in_business': 36, 'late_payments': 0, 'cash_buffer_months': 3}
apps = [{'id': i, 'group': random.choice('AB'), 'debt_to_income': random.uniform(0.1, 0.7), 'months_in_business': random.randint(3, 120),
         'late_payments': random.choice([0, 0, 0, 1, 2, 4]), 'cash_buffer_months': random.uniform(0, 8)} for i in range(10000)]
for a in apps:
    s = score(a); a['decision'] = 'approve' if s > 1.2 else 'decline' if s < 0.4 else 'human review'
from collections import Counter
print(Counter(a['decision'] for a in apps))
d = next(a for a in apps if a['decision'] == 'decline'); print('example decline reasons:', reasons(d))'''),
        md("## Outcomes by group"),
        code('''for g in 'AB':
    grp = [a for a in apps if a['group'] == g]
    print(g, f"approve {sum(a['decision']=='approve' for a in grp)/len(grp):.0%}  review {sum(a['decision']=='human review' for a in grp)/len(grp):.0%}")'''),
        md("Group is not a model input here, so rates are close, and small gaps are sampling noise. In real data, proxies can create gaps; monitor approvals and errors by group (15.9) and validate reasons with compliance."),
        md("## Try it yourself\n\nWiden the human-review band (decline below 0.2, approve above 1.5). How many more cases need people?"),
    ])

if A('f4'):
    build(OUT + '16-1-4-fraud-investigation-links.ipynb', [
        intro('16.1.4', 'finance/16-1-4-fraud-investigation-agent', 'Fraud investigation: links, evidence and a case narrative',
              ['Find accounts linked by shared devices and payees', 'Rank a fraud ring by evidence', 'Draft a case narrative that cites every fact'], 15),
        code('''from collections import defaultdict
events = [('acc1', 'device', 'D9'), ('acc2', 'device', 'D9'), ('acc3', 'device', 'D9'), ('acc3', 'payee', 'P77'), ('acc4', 'payee', 'P77'),
          ('acc5', 'device', 'D2'), ('acc1', 'ip', '10.0.0.8'), ('acc4', 'ip', '10.0.0.8'), ('acc6', 'device', 'D5')]
by_attr = defaultdict(set)
for acc, kind, val in events: by_attr[(kind, val)].add(acc)
adj = defaultdict(set)
for (kind, val), accs in by_attr.items():
    for a in accs: adj[a] |= accs - {a}
def component(start):
    seen, stack = set(), [start]
    while stack:
        x = stack.pop()
        if x not in seen: seen.add(x); stack += adj[x]
    return seen
ring = component('acc1'); print('linked to acc1:', sorted(ring))
evidence = [f'{kind} {val} shared by {sorted(accs)}' for (kind, val), accs in by_attr.items() if len(accs) > 1 and accs & ring]
for e in evidence: print(' -', e)'''),
        md("## A case narrative with citations"),
        code('''print(f"""CASE DRAFT (for investigator review)
Subject accounts: {', '.join(sorted(ring))}
Summary: {len(ring)} accounts are linked through shared devices, IP addresses and payees.
Evidence:
""" + '\\n'.join(f'  [{i+1}] {e}' for i, e in enumerate(evidence)) + """
Recommendation: escalate to investigator; no account action taken by the agent.""")'''),
        md("The agent assembles evidence and drafts; an investigator decides and files any report. Every sentence in the narrative points to an evidence item."),
        md("## Try it yourself\n\nAdd an event linking acc6 to device D9. How does the ring change?"),
    ])

if A('f5'):
    build(OUT + '16-1-5-communications-surveillance.ipynb', [
        intro('16.1.5', 'finance/16-1-5-compliance-monitoring-agent', 'Communications surveillance with a review queue',
              ['Flag messages for risky patterns (off-channel moves, guarantees, pressure)', 'Measure precision and recall against labels', 'Prioritize a reviewer queue'], 10),
        code('''import re
msgs = [("let's move this to my personal whatsapp", 1), ("this fund is guaranteed to return 12%", 1), ("send me the deck by friday", 0),
        ("delete this chat after reading", 1), ("returns are not guaranteed, see the risk section", 0), ("text me on signal, not here", 1),
        ("lunch at 12?", 0), ("you must buy before the close, no time to think", 1), ("guaranteed parking at the office", 0)]
RULES = {'off-channel': r'whatsapp|signal|personal (phone|email)|text me', 'guarantee': r'guaranteed? to return|guaranteed returns?',
         'concealment': r'delete this|destroy', 'pressure': r'no time to think|must buy before'}
def flag(m): return [k for k, p in RULES.items() if re.search(p, m)]
tp = fp = fn = 0
for m, label in msgs:
    f = flag(m); pred = bool(f)
    tp += pred and label; fp += pred and not label; fn += (not pred) and label
    print(f'{"FLAG" if pred else "    "} {str(f):<28} {m}')
print(f'precision {tp/(tp+fp):.0%}  recall {tp/(tp+fn):.0%}')'''),
        md("Simple rules miss paraphrases and over-flag innocent phrases; production systems add a model classifier, then people review. Note “returns are not guaranteed” was correctly not flagged by the narrower pattern."),
        md("## Try it yourself\n\nAdd a message “ping me on my other number”. Does any rule catch it? Write one that does without flagging the lunch message."),
    ])

if A('f6'):
    build(OUT + '16-1-6-backtest-and-pre-trade-checks.ipynb', [
        intro('16.1.6', 'finance/16-1-6-quantitative-backtesting-and-algorithmic-execution-agent', 'Backtesting honestly, then pre-trade checks',
              ['Backtest a simple strategy on synthetic prices', 'See how look-ahead bias and ignored costs inflate results', 'Run agent-proposed orders through pre-trade risk checks'], 15),
        code('''import numpy as np
rng = np.random.default_rng(3)
r = rng.normal(0.0002, 0.01, 2000); p = 100 * np.exp(np.cumsum(r))
mom = np.r_[np.zeros(20), (p[20:] / p[:-20] - 1)]
def backtest(signal, cost_bps=0):
    pos = np.sign(signal); pnl = pos[:-1] * r[1:]
    turnover = np.abs(np.diff(pos)); pnl = pnl - turnover * cost_bps / 1e4
    return pnl.sum(), pnl.mean() / pnl.std() * np.sqrt(252)
honest = backtest(mom, cost_bps=5)
lookahead = backtest(np.r_[r[1:], 0], cost_bps=0)     # uses tomorrow's return today: a bug, not a strategy
print(f'momentum, with costs:     return {honest[0]:+.1%}  Sharpe {honest[1]:.2f}')
print(f'look-ahead bug, no costs: return {lookahead[0]:+.1%}  Sharpe {lookahead[1]:.2f}  <- too good to be true')'''),
        md("On these random-walk prices momentum loses money once costs are counted, while the look-ahead bug looks spectacular. Suspiciously good backtests are usually bugs.\n\n## Pre-trade checks on agent-proposed orders\n\nAn execution agent may propose orders; deterministic checks approve, resize or reject them before they reach the market."),
        code('''LIMITS = {'max_order_notional': 2_000_000, 'max_position': 5_000_000, 'restricted': {'XYZ'}, 'max_pct_adv': 0.10}
position = {'ACME': 4_200_000}; adv = {'ACME': 15_000_000, 'BETA': 3_000_000}
def check(o):
    if o['symbol'] in LIMITS['restricted']: return 'REJECT: restricted list'
    if o['notional'] > LIMITS['max_order_notional']: return 'REJECT: order too large'
    if position.get(o['symbol'], 0) + o['notional'] > LIMITS['max_position']: return 'REJECT: position limit'
    if o['notional'] > LIMITS['max_pct_adv'] * adv.get(o['symbol'], 0): return 'RESIZE: over 10% of average daily volume'
    return 'ACCEPT'
for o in [{'symbol': 'ACME', 'notional': 500_000}, {'symbol': 'ACME', 'notional': 1_500_000}, {'symbol': 'BETA', 'notional': 600_000}, {'symbol': 'XYZ', 'notional': 10_000}]:
    print(o, '->', check(o))'''),
        md("Agents can research and propose; limits, restricted lists and kill switches stay deterministic and outside the model, as market-access rules require."),
        md("## Try it yourself\n\nRaise transaction costs to 20 basis points. Is the momentum strategy still worth trading?"),
    ])

# ---------------- HEALTHCARE ----------------
if A('h1'):
    build(OUT + '16-2-1-deidentify-and-cds-check.ipynb', [
        intro('16.2.1', 'healthcare/16-2-1-healthcare-regulatory-landscape-hipaa-fda-samd-clinical-safety', 'De-identification and a decision-support screen',
              ['Remove identifiers from a clinical note (Safe Harbor style)', 'Screen a software function against the four non-device CDS criteria', 'Record why'], 10),
        code('''import re
note = "Pt John Carter, DOB 03/14/1961, MRN 448812, seen 2026-11-02 at 12 Elm St, Springfield. Phone 555-201-8899. A1c 8.1, start metformin."
PATTERNS = [(r'\\b[A-Z][a-z]+ [A-Z][a-z]+\\b(?=, DOB)', '[NAME]'), (r'\\b\\d{2}/\\d{2}/\\d{4}\\b', '[DATE]'), (r'MRN \\d+', 'MRN [ID]'),
            (r'\\b\\d{4}-\\d{2}-\\d{2}\\b', '[DATE]'), (r'\\d+ [A-Z][a-z]+ St, [A-Z][a-z]+', '[ADDRESS]'), (r'\\b\\d{3}-\\d{3}-\\d{4}\\b', '[PHONE]')]
out = note
for p, r in PATTERNS: out = re.sub(p, r, out)
print(out)'''),
        md("HIPAA’s Safe Harbor method removes 18 identifier types (names, most dates, contact details, record numbers and more); patterns alone miss free-text identifiers, so real pipelines add trained detectors and review, or use expert determination."),
        md("## Is it a device? The four CDS criteria\n\nUnder the FD&C Act, clinical decision support is excluded from device regulation only if all four criteria hold (FDA updated its CDS guidance in January 2026)."),
        code('''def cds_screen(f):
    c = {'1. does not analyze images, signals or patterns from devices': not f['analyzes_signals'],
         '2. displays or analyzes medical information': f['uses_medical_info'],
         '3. supports (not replaces) a clinician’s recommendation': f['supports_clinician'],
         '4. clinician can independently review the basis': f['basis_reviewable']}
    for k, v in c.items(): print(('PASS ' if v else 'FAIL ') + k)
    print('-> likely non-device CDS' if all(c.values()) else '-> may be a device: regulatory review needed')
cds_screen({'analyzes_signals': False, 'uses_medical_info': True, 'supports_clinician': True, 'basis_reviewable': True}); print()
cds_screen({'analyzes_signals': True, 'uses_medical_info': True, 'supports_clinician': True, 'basis_reviewable': False})'''),
        md("## Try it yourself\n\nAdd a pattern for email addresses and a test note containing one."),
    ])

if A('h2'):
    build(OUT + '16-2-2-scribe-faithfulness-check.ipynb', [
        intro('16.2.2', 'healthcare/16-2-2-clinical-documentation-agent', 'An ambient scribe with a faithfulness check',
              ['Turn a visit transcript into a structured note', 'Check every medication and finding in the note against the transcript', 'Route unsupported statements to the clinician'], 10),
        code('''import re
transcript = """Doctor: How have you been since we started lisinopril?
Patient: Better, but I get a dry cough at night.
Doctor: Blood pressure today is 132 over 84. Let's switch lisinopril to losartan 50 milligrams daily.
Patient: Should I keep the aspirin?
Doctor: Yes, continue aspirin 81 milligrams. Follow up in six weeks."""
note = {'Subjective': 'Dry cough at night since starting lisinopril.',
        'Objective': 'BP 132/84.',
        'Assessment': 'ACE-inhibitor cough. Hypertension improving.',
        'Plan': 'Stop lisinopril; start losartan 50 mg daily; continue aspirin 81 mg; start atorvastatin 20 mg; follow up 6 weeks.'}
MEDS = ['lisinopril', 'losartan', 'aspirin', 'atorvastatin', 'metformin']
t = transcript.lower()
for sec, text in note.items():
    for m in MEDS:
        if m in text.lower(): print(f'{"OK  " if m in t else "FLAG"} {sec}: {m}' + ('' if m in t else '  -> not in transcript: clinician must confirm or delete'))
for n in re.findall(r'\\d+', note['Objective']): print(f'{"OK  " if n in transcript else "FLAG"} Objective number {n}')'''),
        md("The draft added atorvastatin, which nobody mentioned. Scribes must never invent orders; unsupported content is highlighted, and the clinician signs the note."),
        md("## Try it yourself\n\nAdd a dose check: the note’s losartan dose must match the transcript’s."),
    ])

if A('h3'):
    build(OUT + '16-2-3-prior-auth-packet.ipynb', [
        intro('16.2.3', 'healthcare/16-2-3-prior-authorization-agent', 'Assemble a prior-authorization packet',
              ['Check a request against a payer’s coverage criteria', 'Assemble the evidence that meets each criterion', 'Track decision deadlines'], 10),
        code('''from datetime import datetime, timedelta
patient = {'dx': ['M17.11'], 'failed_conservative_tx_weeks': 14, 'bmi': 33, 'imaging': 'xray severe joint space narrowing', 'pt_sessions': 8}
policy = {'service': 'Total knee arthroplasty', 'criteria': [
  ('Diagnosis of knee osteoarthritis', lambda p: any(d.startswith('M17') for d in p['dx']), 'dx'),
  ('At least 12 weeks of conservative therapy', lambda p: p['failed_conservative_tx_weeks'] >= 12, 'failed_conservative_tx_weeks'),
  ('Imaging showing severe disease', lambda p: 'severe' in p['imaging'], 'imaging'),
  ('BMI under 40', lambda p: p['bmi'] < 40, 'bmi')]}
met = True
for name, test, field in policy['criteria']:
    ok = test(patient); met &= ok
    print(f'{"MET    " if ok else "NOT MET"} {name:<42} evidence: {field} = {patient[field]}')
print('\\nPacket ready for clinician sign-off' if met else '\\nMissing criteria: request documents before submitting')'''),
        md("## Deadlines\n\nUnder the CMS Interoperability and Prior Authorization rule, impacted payers must decide expedited requests within 72 hours and standard requests within 7 calendar days (from 2026), and offer a FHIR Prior Authorization API (from 2027)."),
        code('''sent = datetime(2026, 12, 28, 9, 0)
for kind, delta in [('expedited', timedelta(hours=72)), ('standard', timedelta(days=7))]:
    print(f'{kind:<10} decision due by {sent + delta:%Y-%m-%d %H:%M}')'''),
        md("The agent assembles and tracks; a clinician confirms medical necessity, and the payer decides. Check current rules for your payer type."),
        md("## Try it yourself\n\nSet conservative therapy to 8 weeks. What does the agent ask for?"),
    ])

if A('h4'):
    build(OUT + '16-2-4-care-coordination-gaps.ipynb', [
        intro('16.2.4', 'healthcare/16-2-4-care-coordination-agent', 'Care coordination: find the gaps after discharge',
              ['Turn discharge instructions into tasks with owners and due dates', 'Detect overdue or unowned tasks', 'Escalate by risk'], 10),
        code('''from datetime import date
today = date(2026, 12, 28)
tasks = [
  {'task': 'Cardiology follow-up visit', 'owner': 'scheduling', 'due': date(2026, 12, 30), 'done': False, 'risk': 'high'},
  {'task': 'Repeat potassium lab', 'owner': None, 'due': date(2026, 12, 26), 'done': False, 'risk': 'high'},
  {'task': 'Home-health intake call', 'owner': 'home health', 'due': date(2026, 12, 24), 'done': True, 'risk': 'medium'},
  {'task': 'Medication reconciliation call', 'owner': 'pharmacist', 'due': date(2026, 12, 27), 'done': False, 'risk': 'medium'},
  {'task': 'Send discharge summary to PCP', 'owner': 'hospitalist', 'due': date(2026, 12, 25), 'done': True, 'risk': 'low'},
]
for t in tasks:
    issues = []
    if not t['done'] and t['due'] < today: issues.append(f'overdue {(today - t["due"]).days}d')
    if t['owner'] is None: issues.append('no owner')
    if issues:
        action = 'ESCALATE to care manager now' if t['risk'] == 'high' else 'remind owner'
        print(f'{t["task"]:<34} {", ".join(issues):<22} -> {action}')'''),
        md("Most readmission risk hides in tasks nobody owns. The agent watches the plan across teams; people do the clinical work."),
        md("## Try it yourself\n\nAdd a task for a wound check due tomorrow with no owner. What does the agent do?"),
    ])

if A('h5'):
    build(OUT + '16-2-5-trial-matching.ipynb', [
        intro('16.2.5', 'healthcare/16-2-5-clinical-trial-matching-agent', 'Match patients to a trial and explain why',
              ['Encode eligibility criteria as checks', 'Match patients and list the criteria they miss', 'Measure recall against coordinator review'], 10),
        code('''trial = {'name': 'T2D-CARDIO-01', 'criteria': [
  ('age 40-75', lambda p: 40 <= p['age'] <= 75), ('type 2 diabetes', lambda p: 'E11' in p['dx']),
  ('HbA1c 7.0-10.5', lambda p: 7.0 <= p['a1c'] <= 10.5), ('eGFR >= 45', lambda p: p['egfr'] >= 45),
  ('no insulin use', lambda p: 'insulin' not in p['meds'])]}
patients = [
  {'id': 'P1', 'age': 58, 'dx': ['E11', 'I10'], 'a1c': 8.2, 'egfr': 70, 'meds': ['metformin'], 'coordinator': True},
  {'id': 'P2', 'age': 66, 'dx': ['E11'], 'a1c': 11.2, 'egfr': 60, 'meds': ['metformin'], 'coordinator': False},
  {'id': 'P3', 'age': 49, 'dx': ['E11'], 'a1c': 7.4, 'egfr': 40, 'meds': ['metformin', 'sglt2'], 'coordinator': False},
  {'id': 'P4', 'age': 71, 'dx': ['E11', 'N18'], 'a1c': 9.0, 'egfr': 52, 'meds': ['insulin'], 'coordinator': False},
  {'id': 'P5', 'age': 44, 'dx': ['E11'], 'a1c': 7.1, 'egfr': 88, 'meds': [], 'coordinator': True},
]
hits = 0
for p in patients:
    miss = [n for n, t in trial['criteria'] if not t(p)]
    eligible = not miss; hits += eligible == p['coordinator']
    print(f'{p["id"]}: {"ELIGIBLE" if eligible else "not eligible":<12} {("misses: " + ", ".join(miss)) if miss else ""}')
print(f'agreement with coordinator review: {hits}/{len(patients)}')'''),
        md("Explaining which criteria fail lets coordinators fix data gaps (a stale HbA1c) instead of re-screening from scratch. Real criteria are free text; agents parse them into checks that coordinators verify."),
        md("## Try it yourself\n\nAdd a criterion “no recent cardiac event” and a patient field for it."),
    ])

# ---------------- TELECOM ----------------
if A('t1'):
    build(OUT + '16-3-1-alarm-correlation-closed-loop.ipynb', [
        intro('16.3.1', 'telecom/16-3-1-network-operations-and-aiops-agent', 'Alarm correlation and a governed closed loop',
              ['Correlate a storm of alarms to a root cause using topology', 'Propose a fix and decide whether it may run automatically', 'Map actions to autonomy levels'], 15),
        code('''topology = {'core-rtr-1': ['agg-sw-3', 'agg-sw-4'], 'agg-sw-3': ['cell-101', 'cell-102', 'cell-103'], 'agg-sw-4': ['cell-201', 'cell-202']}
alarms = ['cell-101 down', 'cell-102 down', 'cell-103 down', 'agg-sw-3 link loss', 'cell-201 high latency']
def ancestors(n):
    for parent, kids in topology.items():
        if n in kids: return [parent] + ancestors(parent)
    return []
nodes = [a.split()[0] for a in alarms]
roots = {}
for n in nodes:
    cand = next((a for a in ancestors(n) if a in nodes), n)
    roots.setdefault(cand, []).append(n)
for r, ns in roots.items(): print(f'root cause candidate {r}: explains {ns}')'''),
        md("## Should the fix run automatically?"),
        code('''RUNBOOK = {'agg-sw-3': ('restart port ge-0/0/12', 'low', True), 'cell-201': ('rebalance traffic to cell-202', 'medium', True)}
LEVEL = {'low': 'L4: act autonomously, notify', 'medium': 'L3: act after operator approval', 'high': 'L2: recommend only'}
for r in roots:
    action, risk, in_runbook = RUNBOOK.get(r, ('investigate', 'high', False))
    level = LEVEL[risk] if in_runbook else LEVEL['high']
    print(f'{r:<10} -> {action:<32} {level}')'''),
        md("One root cause explained four of five alarms. Low-risk, approved runbook actions can close the loop on their own; anything else waits for an operator. That is how operators climb TM Forum’s autonomy levels safely."),
        md("## Try it yourself\n\nAdd an alarm “core-rtr-1 cpu high”. What does correlation now point to?"),
    ])

if A('t2'):
    build(OUT + '16-3-2-care-agent-containment.ipynb', [
        intro('16.3.2', 'telecom/16-3-2-customer-care-agent', 'A customer-care agent: route, act, escalate',
              ['Route requests by intent', 'Perform account actions through APIs with checks', 'Measure containment and escalation'], 10),
        code('''import random
random.seed(4)
INTENTS = {'bill_explain': 0.30, 'data_add_on': 0.20, 'outage': 0.15, 'cancel': 0.10, 'sim_swap': 0.05, 'other': 0.20}
def handle(intent, verified):
    if intent == 'sim_swap': return 'escalate: high-risk action, strong verification by a person'
    if intent == 'cancel': return 'escalate: retention specialist'
    if intent == 'other': return 'escalate: unclear intent'
    if intent == 'data_add_on' and not verified: return 'ask for verification'
    return 'resolved by agent'
results = [handle(random.choices(list(INTENTS), list(INTENTS.values()))[0], random.random() < 0.9) for _ in range(5000)]
from collections import Counter
c = Counter(r.split(':')[0] for r in results)
print(c); print(f'containment {c["resolved by agent"]/len(results):.0%}')'''),
        md("Containment is only good if customers are satisfied; SIM swaps stay with people because they are a common fraud route (16.3.5 checks SIM-swap risk through network APIs)."),
        md("## Try it yourself\n\nLet the agent handle outages only when it can confirm the outage from network data. How would you model that?"),
    ])

if A('t3'):
    build(OUT + '16-3-3-churn-uplift-targeting.ipynb', [
        intro('16.3.3', 'telecom/16-3-3-churn-prevention-agent', 'Churn prevention: target who an offer will change',
              ['Compare targeting by churn risk with targeting by uplift', 'Account for offer costs', 'See why “likely to churn” is not the same as “persuadable”'], 15),
        code('''import numpy as np
rng = np.random.default_rng(5)
N = 20000
risk = rng.beta(2, 6, N)                                  # baseline churn probability
persuadable = rng.random(N) < np.clip(0.6 - risk, 0.05, 0.6)   # very high-risk customers often leave anyway
uplift = np.where(persuadable, 0.5 * risk, 0.0)            # churn reduction if offered
VALUE, COST, BUDGET = 400, 30, 2000
def saved(idx): return uplift[idx].sum() * VALUE - len(idx) * COST
by_risk = np.argsort(-risk)[:BUDGET]
est_uplift = uplift + rng.normal(0, 0.03, N)               # an uplift model's noisy estimate
by_uplift = np.argsort(-est_uplift)[:BUDGET]
print(f'target top {BUDGET} by churn risk:  net value {saved(by_risk):>9,.0f}')
print(f'target top {BUDGET} by uplift:      net value {saved(by_uplift):>9,.0f}')'''),
        md("Offers to customers who would leave anyway, or stay anyway, waste money. Uplift (the effect of the offer) is what to rank by, and it must be measured with control groups (15.11)."),
        md("## Try it yourself\n\nDouble the offer cost. Is the risk-based campaign still worth running?"),
    ])

if A('t4'):
    build(OUT + '16-3-4-field-dispatch.ipynb', [
        intro('16.3.4', 'telecom/16-3-4-field-service-dispatch-agent', 'Field dispatch: assign jobs by skill, distance and SLA',
              ['Assign jobs greedily, then improve with a smarter rule', 'Count SLA misses and travel', 'Let a dispatcher override'], 15),
        code('''import math, random
random.seed(6)
techs = [{'id': f'T{i}', 'x': random.uniform(0, 50), 'y': random.uniform(0, 50), 'skills': set(random.sample(['fiber', 'radio', 'copper'], 2)), 'free_at': 0} for i in range(6)]
jobs = [{'id': f'J{i}', 'x': random.uniform(0, 50), 'y': random.uniform(0, 50), 'skill': random.choice(['fiber', 'radio', 'copper']),
         'sla': random.choice([2, 4, 8]), 'dur': random.choice([1, 1.5, 2])} for i in range(18)]
def dist(a, b): return math.hypot(a['x'] - b['x'], a['y'] - b['y'])
def dispatch(order):
    T = [dict(t) for t in techs]; miss = travel = 0
    for j in order:
        ok = [t for t in T if j['skill'] in t['skills']]
        t = min(ok, key=lambda t: t['free_at'] + dist(t, j) / 30)
        arrive = t['free_at'] + dist(t, j) / 30; travel += dist(t, j)
        miss += arrive > j['sla']; t['free_at'] = arrive + j['dur']; t['x'], t['y'] = j['x'], j['y']
    return miss, travel
print('first come, first served: SLA misses %d, travel %.0f km' % dispatch(jobs))
print('tightest SLA first:       SLA misses %d, travel %.0f km' % dispatch(sorted(jobs, key=lambda j: j['sla'])))'''),
        md("Ordering by SLA removed the misses at the cost of a little more travel. Real dispatch agents use optimizers, explain plans in plain language and let dispatchers override, because local knowledge (road works, customer access) matters."),
        md("## Try it yourself\n\nAdd a seventh technician with all three skills. How many misses remain?"),
    ])

if A('t5'):
    build(OUT + '16-3-5-tmf-and-camara-tools.ipynb', [
        intro('16.3.5', 'telecom/16-3-5-tm-forum-open-api-integration', 'TM Forum Open APIs and CAMARA as agent tools',
              ['Wrap TM Forum-style APIs (catalog, ordering, trouble tickets) as tools', 'Call a CAMARA-style SIM-swap check before a risky action', 'Keep a clean audit trail'], 15),
        code('''import json, itertools
_ids = itertools.count(1)
new_id = lambda prefix: f'{prefix}-{next(_ids):04d}'  # fixed IDs so every run prints the same output
DB = {'products': [{'id': 'P-5G-100', 'name': '5G 100 GB'}, {'id': 'P-FIBER-1G', 'name': 'Fiber 1 Gbps'}], 'orders': [], 'tickets': []}
last_sim_swap_hours = {'+15550001': 6, '+15550002': 2000}
audit = []
def tool(name):
    def deco(f):
        def wrapped(**kw):
            r = f(**kw); audit.append({'tool': name, 'args': kw, 'result': r}); return r
        wrapped.tool_name = name; return wrapped
    return deco
@tool('TMF620 listProductOffering')
def list_offers(): return DB['products']
@tool('TMF622 createProductOrder')
def create_order(customer, product_id): o = {'id': new_id('ORD'), 'customer': customer, 'product': product_id, 'state': 'acknowledged'}; DB['orders'].append(o); return o
@tool('TMF621 createTroubleTicket')
def create_ticket(customer, issue): t = {'id': new_id('TT'), 'customer': customer, 'issue': issue, 'status': 'submitted'}; DB['tickets'].append(t); return t
@tool('CAMARA SIM Swap check')
def sim_swap_check(phone, max_age_hours): return {'swapped': last_sim_swap_hours[phone] <= max_age_hours}
print(list_offers())
for phone in ['+15550001', '+15550002']:
    risk = sim_swap_check(phone=phone, max_age_hours=24)
    if risk['swapped']: print(phone, '-> recent SIM swap: block high-value change, route to fraud team')
    else: print(phone, '->', create_order(customer=phone, product_id='P-FIBER-1G'))
print(create_ticket(customer='+15550002', issue='slow fiber in evenings'))'''),
        code('''for a in audit: print(json.dumps(a)[:110])'''),
        md("Standard APIs make agents portable across vendors; wrapping them as MCP tools (12.6) gives every call an identity and an audit record. CAMARA network APIs (such as SIM swap) also help banks (16.1.4) fight account takeover."),
        md("## Try it yourself\n\nAdd a `TMF641 createServiceOrder` tool that the product order triggers."),
    ])

if A('t6'):
    build(OUT + '16-3-6-slice-sla-guard.ipynb', [
        intro('16.3.6', 'telecom/16-3-6-network-slice-management-and-sla-optimization', 'Network slices: predict SLA breaches and act within limits',
              ['Monitor a slice’s latency against its SLA', 'Forecast a breach before it happens', 'Reallocate capacity within guardrails'], 15),
        code('''import numpy as np
rng = np.random.default_rng(7)
SLA_MS = 20.0; minutes = 120
load = 0.55 + 0.003 * np.arange(minutes) + rng.normal(0, 0.02, minutes)     # demand rising (an event starts)
def latency(load, capacity): return 8 / max(0.05, 1 - load / capacity)
cap, actions, lat_log = 1.0, [], []
for t in range(minutes):
    lat = latency(load[t], cap); lat_log.append(lat)
    if t >= 10:
        trend = np.polyfit(range(10), load[t-10:t], 1)[0]
        forecast = latency(load[t] + trend * 10, cap)            # 10 minutes ahead
        if forecast > 0.9 * SLA_MS and cap < 1.3:               # guardrail: at most +30% from the shared pool
            cap = round(cap + 0.05, 2); actions.append((t, cap))
breaches = sum(l > SLA_MS for l in lat_log)
print(f'capacity steps: {actions[:6]}{" ..." if len(actions) > 6 else ""}')
print(f'minutes over the {SLA_MS:.0f} ms SLA: {breaches} of {minutes}; final capacity {cap}')'''),
        code('''cap2 = 1.0; b2 = sum(latency(l, cap2) > SLA_MS for l in load)
print(f'without the agent: {b2} minutes over SLA')'''),
        md("Forecasting the breach and adding capacity early cut breach minutes from 98 to 43. The cap on borrowing (+30%) protects other slices, so the remaining breaches come after the cap is hit; there the agent must escalate instead of taking more."),
        md("## Try it yourself\n\nLower the cap to 1.1. How many breach minutes now, and what should the agent tell the operator?"),
    ])

# ---------------- CROSS-DOMAIN ----------------
if A('x'):
    build(OUT + '16-4-cross-domain-patterns.ipynb', [
        intro('16.4', '16-4-cross-domain-patterns-and-lessons-learned', 'Patterns that repeat across finance, healthcare and telecom',
              ['List the 17 domain agents in this phase by the patterns they use', 'Find the patterns every domain shares', 'Decide what to build once and reuse'], 10),
        code('''import pandas as pd
P = ['grounded citations', 'deterministic limits', 'human review', 'evidence trail', 'standard APIs', 'fairness or safety monitor', 'forecast then act']
agents = {
 'Finance: research copilot': [1,0,1,1,0,0,0], 'Finance: underwriting': [0,1,1,1,0,1,0], 'Finance: fraud investigation': [1,0,1,1,1,0,0],
 'Finance: compliance monitoring': [0,0,1,1,0,1,0], 'Finance: quant execution': [0,1,1,1,0,0,1],
 'Health: documentation': [1,0,1,1,0,1,0], 'Health: prior auth': [1,1,1,1,1,0,0], 'Health: care coordination': [0,0,1,1,1,1,0], 'Health: trial matching': [1,0,1,1,0,0,0],
 'Telecom: AIOps': [0,1,1,1,1,0,1], 'Telecom: customer care': [0,1,1,1,1,0,0], 'Telecom: churn': [0,0,0,1,0,1,1], 'Telecom: dispatch': [0,1,1,1,0,0,1],
 'Telecom: TMF/CAMARA tools': [0,1,0,1,1,0,0], 'Telecom: slice SLA': [0,1,0,1,1,0,1],
}
m = pd.DataFrame(agents, index=P).T
print(m.sum().sort_values(ascending=False).to_string())'''),
        code('''shared = [p for p in P if all(m[m.index.str.startswith(d)][p].any() for d in ['Finance', 'Health', 'Telecom'])]
print('used in all three domains:', shared)'''),
        md("Evidence trails and human review appear almost everywhere, and deterministic limits, standard APIs and fairness or safety monitors show up in all three domains. Grounded citations matter most where agents read documents (finance and health). Build these once as platform capabilities (15.10), and let domain teams focus on domain logic."),
        md("## Try it yourself\n\nAdd a pattern “simulated users” and mark which agents should use it."),
    ])

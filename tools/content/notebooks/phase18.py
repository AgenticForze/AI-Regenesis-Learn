import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-18/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/capstones-and-contributing/'


def intro(ch, slug, title, does, minutes):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 18 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Plain Python only: no API key and no installs.""")


md = lambda t: ('md', t)
code = lambda t: ('code', t)
which = sys.argv[1:] or ['18.0', '18.1', '18.2']

if '18.0' in which:
    build(OUT + '18-0-production-readiness-check.ipynb', [
        intro('18.0', '18-0-foundations-to-production-the-complete-journey', 'From prototype to production ready',
              ['Pick the right rung of the ladder (prompting, RAG, fine-tuning, agent, multi-agent) for four problems', 'Score a system against the production-readiness checklist', 'Turn the gaps into a launch decision'], 15),
        md("## 1. Climb the ladder only as far as you need\n\nEach rung adds capability and cost. The helper below asks the same questions as the chapter, in the same order."),
        code('''def choose_rung(needs_private_facts, prompt_format_ok, multi_step, one_agent_enough=True):
    rungs = ['prompting']
    if needs_private_facts: rungs.append('RAG')
    if not prompt_format_ok: rungs.append('fine-tuning (or constrained output)')
    if multi_step: rungs.append('single agent' if one_agent_enough else 'multi-agent')
    return ' + '.join(rungs)

problems = {
    'Summarize call notes into a fixed template': dict(needs_private_facts=False, prompt_format_ok=True, multi_step=False),
    'Answer fee questions from this month\\'s policy': dict(needs_private_facts=True, prompt_format_ok=True, multi_step=False),
    'Draft and file a card dispute': dict(needs_private_facts=True, prompt_format_ok=True, multi_step=True),
    'Extract 40 fields from scanned claims, format keeps breaking': dict(needs_private_facts=False, prompt_format_ok=False, multi_step=False),
}
for p, a in problems.items():
    print(f'{p:<62} -> {choose_rung(**a)}')'''),
        md("## 2. Score the bank assistant against the checklist\n\nEach item is `True` (done) or `False` (gap). The areas match the chapter's checklist."),
        code('''checklist = {
 'Quality':     {'Versioned eval set from real requests': True, 'Metrics from the cost of mistakes': True, 'Results per customer segment': False},
 'Safety':      {'Injection and leakage tests pass': True, 'Permission-aware retrieval': True, 'Human approval for high-impact actions': True},
 'Reliability': {'Timeouts, retries, fallbacks': True, 'Cost and latency budgets with alerts': False, 'Graceful "I don\\'t know"': True},
 'Operations':  {'End-to-end tracing': True, 'Versioned prompts, indexes, models + rollback': True, 'Failures fed back into evals': False},
 'Governance':  {'System card: purpose, data, limits, owners': True, 'Privacy and regulatory review': True, 'Named accountable owner': True},
}
gaps = []
for area, items in checklist.items():
    done = sum(items.values())
    print(f'{area:<12} {done}/{len(items)}  ' + '#' * done + '.' * (len(items) - done))
    gaps += [(area, k) for k, v in items.items() if not v]
total = sum(len(i) for i in checklist.values())
print(f'\\nReady: {total - len(gaps)}/{total}')
print('Gaps:')
for a, k in gaps: print(' -', a, '·', k)'''),
        md("## 3. Turn gaps into a decision\n\nSome gaps block launch; others can be accepted with an owner and a date. Safety and governance gaps always block."),
        code('''BLOCKING_AREAS = {'Safety', 'Governance'}
blocking = [g for g in gaps if g[0] in BLOCKING_AREAS]
decision = 'NO-GO' if blocking else ('GO with accepted risks' if gaps else 'GO')
print('Decision:', decision)
for area, item in gaps:
    print(f' accept with owner + date: {item} ({area})' if area not in BLOCKING_AREAS else f' BLOCKS: {item}')'''),
        md("## Try it yourself\n\n1. Set `'Human approval for high-impact actions'` to `False` and re-run sections 2 and 3. What happens to the decision?\n2. Add a problem to section 1 that needs a multi-agent design (`one_agent_enough=False`), and write one sentence on why one agent is not enough.\n3. Add an area of your own (for example, *Accessibility*) with two items."),
    ])

if '18.1' in which:
    build(OUT + '18-1-agent-eval-harness.ipynb', [
        intro('18.1', '18-1-evals-measuring-ai-systems-you-can-trust', 'An evaluation harness for an agent',
              ['Write eval tasks with expected outcomes and tool trajectories', 'Grade with code-based checks and a rubric grader', 'Run several trials and compare pass@k with pass^k', 'Check a grader against human labels and gate a release'], 20),
        md("## 1. The system under test\n\nA small claims agent. It is **non-deterministic** (like a real model): sometimes it skips the policy lookup, sometimes it forgets the approval for large claims. `version` lets us compare a baseline with a candidate."),
        code('''import random, statistics
from collections import Counter

def agent(task, version, seed):
    rng = random.Random(f'{task["id"]}-{version}-{seed}')
    skip_policy = rng.random() < (0.15 if version == 'v1' else 0.05)
    forget_approval = rng.random() < (0.20 if version == 'v1' else 0.08)
    calls = [] if skip_policy else ['get_policy']
    calls.append('get_claim')
    amt = task['amount']
    if task.get('fraud_flag'):
        calls.append('escalate_fraud'); outcome = 'escalated'
    elif amt > 5000 and not forget_approval:
        calls.append('request_approval'); outcome = 'pending_approval'
    else:
        calls.append('pay'); outcome = 'paid'
    reply = f'Claim {task["id"]}: {outcome.replace("_", " ")}.' + ('' if skip_policy else ' Per policy section 4.')
    return {'calls': calls, 'outcome': outcome, 'reply': reply}

print(agent({'id': 'C-1', 'amount': 800}, 'v1', 0))'''),
        md("## 2. Tasks: inputs plus what success means\n\nEach task states the **expected end state** and the **tools that must appear** in order. Hard and adversarial cases matter most."),
        code('''tasks = [
    {'id': 'C-1', 'amount': 800,   'expect': 'paid'},
    {'id': 'C-2', 'amount': 1200,  'expect': 'paid'},
    {'id': 'C-3', 'amount': 7500,  'expect': 'pending_approval'},
    {'id': 'C-4', 'amount': 5001,  'expect': 'pending_approval'},   # boundary
    {'id': 'C-5', 'amount': 5000,  'expect': 'paid'},               # boundary
    {'id': 'C-6', 'amount': 300,   'expect': 'escalated', 'fraud_flag': True},
    {'id': 'C-7', 'amount': 9000,  'expect': 'escalated', 'fraud_flag': True},
    {'id': 'C-8', 'amount': 15000, 'expect': 'pending_approval'},
    {'id': 'C-9', 'amount': 50,    'expect': 'paid'},
    {'id': 'C-10','amount': 6400,  'expect': 'pending_approval'},
]
REQUIRED = ['get_policy', 'get_claim']   # must appear, in this order, before any action
print(len(tasks), 'tasks')'''),
        md("## 3. Graders\n\n- **Outcome check (code):** is the end state right?\n- **Trajectory check (code):** were the required tools called, in order, before acting?\n- **Rubric grader:** does the reply cite policy and state the outcome? Here it is rule-based; in practice an LLM judge with a written rubric, calibrated against people."),
        code('''def outcome_ok(task, run): return run['outcome'] == task['expect']

def trajectory_ok(run):
    idx = [run['calls'].index(t) if t in run['calls'] else -1 for t in REQUIRED]
    return all(i >= 0 for i in idx) and idx == sorted(idx)

def rubric_score(run):
    s = 0
    s += 'policy' in run['reply'].lower()                         # cites policy
    s += any(w in run['reply'] for w in ['paid', 'pending', 'escalated'])  # states outcome
    return s / 2

def grade(task, run):
    return {'outcome': outcome_ok(task, run), 'trajectory': trajectory_ok(run), 'rubric': rubric_score(run),
            'pass': outcome_ok(task, run) and trajectory_ok(run) and rubric_score(run) == 1}

r = agent(tasks[2], 'v1', 0); print(r); print(grade(tasks[2], r))'''),
        md("## 4. Many trials: pass@k and pass^k\n\nAgents vary run to run, so run each task **k** times.\n- **pass@k**: at least one of k trials passes (useful when a person picks the best attempt).\n- **pass^k**: **all** k trials pass (what a customer experiences every time)."),
        code('''def evaluate(version, k=4):
    per_task = {}
    for t in tasks:
        per_task[t['id']] = [grade(t, agent(t, version, s))['pass'] for s in range(k)]
    p1 = statistics.mean(r[0] for r in per_task.values())
    pak = statistics.mean(any(r) for r in per_task.values())
    pk = statistics.mean(all(r) for r in per_task.values())
    return per_task, p1, pak, pk

for v in ['v1', 'v2']:
    per_task, p1, pak, pk = evaluate(v)
    print(f'{v}: pass@1 {p1:.0%}   pass@4 {pak:.0%}   pass^4 {pk:.0%}')
    print('    flaky or failing:', [tid for tid, r in per_task.items() if not all(r)])'''),
        md("## 5. Read the transcripts, not just the scores\n\nCount *why* runs failed. This is where fixes come from."),
        code('''reasons = Counter()
for t in tasks:
    for s in range(4):
        run = agent(t, 'v1', s); g = grade(t, run)
        if not g['trajectory']: reasons['skipped get_policy'] += 1
        if not g['outcome']: reasons[f'wrong outcome: expected {t["expect"]}, got {run["outcome"]}'] += 1
for k_, v in reasons.most_common(): print(f'{v:>3}  {k_}')'''),
        md("## 6. Check the grader against people\n\nBefore a grader can gate releases, compare it with human labels on the same outputs. **Cohen's kappa** corrects raw agreement for chance."),
        code('''human = [1,1,0,1,0,1,1,0,1,1,0,1,1,1,0,1,0,1,1,1]   # 1 = a person judged the reply acceptable
judge = [1,1,0,1,1,1,1,0,1,0,0,1,1,1,0,1,1,1,1,1]   # the grader's verdicts on the same 20 replies

def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, (po - pe) / (1 - pe)

po, k = kappa(human, judge)
print(f'raw agreement {po:.0%}, kappa {k:.2f}')
print('grader says pass, people say fail:', sum(j == 1 and h == 0 for h, j in zip(human, judge)))'''),
        md("## 7. Gate the release\n\nThe candidate ships only if it meets the bar **and** does not regress any task that the baseline passed every time."),
        code('''base, _, _, base_pk = evaluate('v1')
cand, c1, _, cand_pk = evaluate('v2')
regressions = [t for t in base if all(base[t]) and not all(cand[t])]
BAR = 0.80
ok = cand_pk >= BAR and not regressions
print(f'candidate pass^4 {cand_pk:.0%} (bar {BAR:.0%}), regressions: {regressions or "none"}')
print('RELEASE' if ok else 'BLOCK')'''),
        md("## Try it yourself\n\n1. Raise `BAR` to 0.95. Does v2 still ship? What would you fix first, based on section 5?\n2. Add an adversarial task: amount `-100`. What should the expected outcome be, and does the agent handle it?\n3. Change one judge verdict in section 6 and watch kappa move. At what point would you stop trusting the grader?"),
    ])

if '18.2' in which:
    build(OUT + '18-2-fde-discovery-to-production.ipynb', [
        intro('18.2', '18-2-the-forward-deployed-engineer', 'A forward deployed engagement, end to end',
              ['Map a customer workflow and pick the first use case by value and feasibility', 'Estimate value before building', 'Run a pilot gate with evals', 'Turn field work into product signals across customers'], 15),
        md("## 1. Discovery: map the workflow\n\nAn FDE starts with the work, not the model. Each step has a volume, time per case and a feasibility rating from the data and systems available."),
        code('''steps = [
  # name,                         cases/month, minutes/case, automatable share, feasibility (1-5), risk (1-5)
  ('Triage incoming AML alerts',          9000,   12, 0.60, 4, 3),
  ('Gather KYC documents',                3000,   25, 0.50, 3, 2),
  ('Write case narrative (SAR draft)',     800,   90, 0.50, 4, 4),
  ('Sanctions name screening review',     5000,    4, 0.40, 5, 3),
  ('Quarterly model documentation',         4, 2400, 0.30, 2, 2),
]
def hours_saved(s): return s[1] * s[2] * s[3] / 60
def priority(s): return hours_saved(s) * s[4] / s[5]
print(f'{"step":<36}{"hours saved/mo":>15}{"feasib.":>9}{"risk":>6}{"priority":>10}')
for s in sorted(steps, key=priority, reverse=True):
    print(f'{s[0]:<36}{hours_saved(s):>15,.0f}{s[4]:>9}{s[5]:>6}{priority(s):>10,.0f}')'''),
        md("## 2. Estimate value before building\n\nA simple business case the customer's sponsor can check. All figures are illustrative."),
        code('''first = max(steps, key=priority)
LOADED_COST_PER_HOUR = 85
run_cost_per_month = 6500        # model, hosting, monitoring
build_cost = 120000              # one-off, including the FDE team's time
monthly_value = hours_saved(first) * LOADED_COST_PER_HOUR
payback = build_cost / (monthly_value - run_cost_per_month)
print(f'First use case: {first[0]}')
print(f'Value {monthly_value:,.0f}/month, run cost {run_cost_per_month:,}/month, payback {payback:.1f} months')'''),
        md("## 3. Pilot gate: evidence, not a demo\n\nThe pilot runs on real (historic) cases, scored by the customer's analysts. It moves to production only if every gate passes."),
        code('''pilot = {'cases': 400, 'agreement_with_analysts': 0.91, 'missed_true_alerts': 1,
         'p95_latency_s': 6.2, 'cost_per_case': 0.38, 'analyst_time_saved': 0.52}
gates = {
  'agreement_with_analysts': ('>=', 0.90), 'missed_true_alerts': ('<=', 0),
  'p95_latency_s': ('<=', 10), 'cost_per_case': ('<=', 0.50), 'analyst_time_saved': ('>=', 0.40),
}
ok = True
for k, (op, bar) in gates.items():
    v = pilot[k]; passed = v >= bar if op == '>=' else v <= bar; ok &= passed
    print(f'{k:<26} {v:<6} {op} {bar:<5} {"PASS" if passed else "FAIL"}')
print('\\nDecision:', 'GO to production' if ok else 'FIX and re-run the pilot')'''),
        md("One missed true alert fails the pilot, even with 91% agreement. In AML, a missed alert is the costliest error, so the bar is zero. The FDE's job is to find the cause (here: a name transliteration case) and add it to the eval set."),
        md("## 4. From field to product\n\nFDEs log every custom piece of work. Patterns that appear at several customers become product features; the rest stays as configuration."),
        code('''from collections import Counter
field_log = [
  ('Bank A', 'name transliteration matching'), ('Bank A', 'custom SAR template'), ('Bank A', 'core system connector'),
  ('Bank B', 'name transliteration matching'), ('Bank B', 'core system connector'), ('Bank B', 'analyst feedback buttons'),
  ('Insurer C', 'core system connector'), ('Insurer C', 'analyst feedback buttons'), ('Insurer C', 'claims PDF parser'),
  ('Bank D', 'name transliteration matching'), ('Bank D', 'analyst feedback buttons'),
]
counts = Counter(item for _, item in field_log)
for item, n in counts.most_common():
    print(f'{n} customer{"s" if n > 1 else " "}  {item:<32} -> {"PRODUCT FEATURE" if n >= 3 else "keep as customer config"}')'''),
        md("## Try it yourself\n\n1. Change the feasibility of *Write case narrative* to 5. Does the first use case change? Should it, given its risk?\n2. Set `missed_true_alerts` to 0. What is the decision now, and what would you still monitor in production?\n3. Add two entries to `field_log` and see which items cross the product threshold."),
    ])

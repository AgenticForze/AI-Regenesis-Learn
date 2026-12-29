import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-10/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/agentic-architectures/'


def intro(ch, slug, title, does, minutes):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 10 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Plain Python only: no keys, no installs. Where an LLM would be called, a small stand-in with stated error rates plays its part, so results are repeatable and the architecture is what you see.""")


md = lambda t: ('md', t)
which = sys.argv[1:] or [f'10.{i}' for i in range(1, 11)]

if '10.1' in which:
    build(OUT + '10-1-four-patterns-compound.ipynb', [
        intro('10.1', '10-1-the-four-core-agentic-design-patterns', 'The four patterns, and how they compound',
              ['Answer 1,000 multi-step fee questions with one pass', 'Add tool use, reflection and planning one at a time', 'See which errors each pattern removes'], 15),
        md("## 1. The task and the stand-in model\nEach question needs 3 to 6 arithmetic steps (fees, rates, totals). The stand-in model makes a **reasoning slip** on 4% of steps, an **arithmetic slip** on 6% of steps, and on long tasks (5+ steps) it **skips a step** 25% of the time."),
        ('code', """import random
R = random.Random(7)
TASKS = [R.randint(3, 6) for _ in range(1000)]
def attempt(steps, tool=False, plan=False, r=R):
    if steps >= 5 and not plan and r.random() < 0.25: return False                 # skipped a step
    for _ in range(steps):
        if r.random() < 0.04: return False                                         # reasoning slip
        if not tool and r.random() < 0.06: return False                            # arithmetic slip
    return True
def check(ok, r=R):            # reflection: a critic catches 70% of wrong answers
    return ok or r.random() > 0.70
def run(tool=False, reflect=False, plan=False, seed=1):
    r = random.Random(seed); right = 0
    for s in TASKS:
        ok = attempt(s, tool, plan, r)
        if reflect and not check(ok, r):  # caught a wrong answer: try once more
            ok = attempt(s, tool, plan, r)
        right += ok
    return right / len(TASKS)"""),
        md("## 2. Add the patterns one at a time"),
        ('code', """rows = [('one pass', {}), ('+ tool use (calculator)', dict(tool=True)), ('+ reflection', dict(tool=True, reflect=True)),
        ('+ planning', dict(tool=True, reflect=True, plan=True))]
for name, kw in rows: print(f'{name:26s} {run(**kw):6.1%}')"""),
        md("Each pattern removes a **different** kind of error: tools remove arithmetic slips, planning removes skipped steps, reflection catches and retries what remains. That is why they compound. The fourth pattern, **multi-agent collaboration**, is Phase 11."),
        md("## Try it\n1. Make the critic catch only 30% of wrong answers. How much does reflection still add?\n2. Which pattern would help most in a process you know?"),
    ])

if '10.2' in which:
    build(OUT + '10-2-reactive-deliberative-hybrid.ipynb', [
        intro('10.2', '10-2-reactive-vs-deliberative-vs-hybrid-agent-architectures', 'Reactive, deliberative and hybrid control',
              ['Feed an agent a stream of urgent alerts and complex cases', 'Compare a reactive-only, a deliberative-only and a hybrid design', 'Count deadlines met and cases solved'], 12),
        md("## 1. The workload\n1,000 events: 70% are **card-fraud alerts** that must be acted on within 0.2 s; 15% of those are ambiguous. 30% are **complex disputes** that need a multi-step plan (2 to 6 s of reasoning)."),
        ('code', """import random
r = random.Random(3)
EVENTS = []
for _ in range(1000):
    if r.random() < 0.7: EVENTS.append(('alert', 'ambiguous' if r.random() < 0.15 else 'clear'))
    else: EVENTS.append(('dispute', r.randint(2, 6)))
def reactive(ev):        # fast rules, no world model -> (seconds to first action, final outcome correct?)
    kind, x = ev
    if kind == 'alert': return 0.01, r.random() < (0.97 if x == 'clear' else 0.60)
    return 0.01, False                                     # one rule cannot resolve a dispute
def deliberative(ev):    # plans everything, slowly
    kind, x = ev
    if kind == 'alert': return 1.5, r.random() < 0.99
    return float(x), True
def hybrid(ev):          # reflex now, deliberation where it is needed
    kind, x = ev
    if kind == 'dispute': return deliberative(ev)
    if x == 'clear': return reactive(ev)
    return 0.01, r.random() < 0.99                         # safe reflex (hold the card) at once, then a planned review
for name, f in [('reactive only', reactive), ('deliberative only', deliberative), ('hybrid', hybrid)]:
    alerts = [f(e) for e in EVENTS if e[0] == 'alert']; disputes = [f(e) for e in EVENTS if e[0] == 'dispute']
    fast = sum(t <= 0.2 for t, _ in alerts) / len(alerts); right = sum(ok for _, ok in alerts) / len(alerts)
    solved = sum(ok for _, ok in disputes) / len(disputes)
    print(f'{name:18s} alerts acted on within 0.2 s: {fast:6.1%}   alerts handled correctly: {right:6.1%}   disputes solved: {solved:6.1%}')"""),
        md("Robotics reached the same answer in the 1990s: a fast reactive layer for what must never wait, a slow planning layer for what needs thought, and a sequencer between them. In LLM agents, the reactive layer is often **plain code or a small classifier**, and the deliberative layer is the **LLM loop**."),
        md("## Try it\n1. Make 20% of alerts ambiguous so the rule is unsure. Where should those go?\n2. Map your own agent's steps onto the three layers."),
    ])

if '10.3' in which:
    build(OUT + '10-3-claims-graph-checkpoint.ipynb', [
        intro('10.3', '10-3-state-machine-and-graph-based-agent-orchestration', 'A claims graph that loops, pauses and resumes',
              ['Build a claims process as nodes, conditional edges and a cycle', 'Enumerate every path through it before running a single case', 'Pause for approval, save a checkpoint, and resume exactly where it stopped'], 15),
        md("## 1. The graph"),
        ('code', """import json
def intake(s):   return {**s, 'docs_ok': set(s['required']) <= set(s['docs'])}
def request(s):  return {**s, 'docs': s['docs'] + [d for d in s['required'] if d not in s['docs']][:1], 'requests': s.get('requests', 0) + 1}
def assess(s):   return {**s, 'payout': min(s['claimed'], 10_000)}
def approve(s):  return {**s, 'status': 'awaiting approval'}
def pay(s):      return {**s, 'status': 'paid'}
NODES = {'intake': intake, 'request_docs': request, 'assess': assess, 'approval': approve, 'pay': pay}
def route(node, s):
    if node == 'intake':       return 'assess' if s['docs_ok'] else 'request_docs'
    if node == 'request_docs': return 'intake'                            # the cycle
    if node == 'assess':       return 'approval' if s['payout'] > 5_000 else 'pay'
    if node == 'approval':     return None                                # pause here
    if node == 'pay':          return 'END'
EDGES = {'intake': ['assess', 'request_docs'], 'request_docs': ['intake'], 'assess': ['approval', 'pay'], 'approval': ['pay'], 'pay': ['END']}"""),
        md("## 2. Every path, before any case runs\nBecause the possible moves are drawn in advance, you can list and test them all (the cycle is bounded to one repeat here)."),
        ('code', """def paths(node='intake', seen=(), out=None):
    out = [] if out is None else out
    if node == 'END': out.append(seen + ('END',)); return out
    if seen.count(node) >= 2: return out
    for nxt in EDGES[node]: paths(nxt, seen + (node,), out)
    return out
for p in paths(): print(' -> '.join(p))"""),
        md("## 3. Run a case, pause for approval, checkpoint"),
        ('code', """def run(state, node='intake', store='checkpoint.json'):
    while node not in (None, 'END'):
        state = NODES[node](state); nxt = route(node, state)
        print(f'  {node:13s} -> {nxt}')
        if nxt is None:
            json.dump({'node': node, 'state': state}, open(store, 'w')); print('  paused; checkpoint saved'); return state
        node = nxt
    return state
case = {'id': 'C-88', 'claimed': 7_500, 'required': ['form', 'invoice', 'photo'], 'docs': ['form']}
s = run(case)"""),
        md("## 4. Resume after a person approves\nA new process (or a restart) loads the checkpoint and continues from the approval node."),
        ('code', """cp = json.load(open('checkpoint.json'))
print('resuming', cp['state']['id'], 'at', cp['node'], 'after', cp['state']['requests'], 'document requests')
state = {**cp['state'], 'approved_by': 'claims.manager'}
state = NODES['pay'](state); print('  pay           -> END'); print('final status:', state['status'])"""),
        md("## Try it\n1. Add a `fraud_check` node between `assess` and `approval`. How many paths are there now?\n2. Cap the document loop at two requests, then route to a person."),
    ])

if '10.4' in which:
    build(OUT + '10-4-hybrid-orchestration.ipynb', [
        intro('10.4', '10-4-hybrid-deterministic-non-deterministic-orchestration', 'Hard-code it or hand it to the model?',
              ['Run 2,000 payment-exception cases through an all-LLM design and a hybrid design', 'Count errors on steps that rules could have handled', 'Count how many steps can be unit-tested'], 12),
        md("## 1. Five steps per case\n- validate amount format · check limit · route by amount: **rule-able** (clear inputs, clear outputs)\n- read the free-text reason · draft a note: **open-ended** (needs the model)\n\nThe stand-in model is wrong 3% of the time on any step; code is never wrong on rule-able steps (we test it)."),
        ('code', """import random
r = random.Random(11)
STEPS = [('validate_format', 'rule'), ('check_limit', 'rule'), ('route_by_amount', 'rule'), ('read_reason', 'open'), ('draft_note', 'open')]
def run(design, n=2000):
    errors_rule = errors_open = 0
    for _ in range(n):
        for name, kind in STEPS:
            by_model = design == 'all-LLM' or kind == 'open'
            if by_model and r.random() < 0.03:
                if kind == 'rule': errors_rule += 1
                else: errors_open += 1
    testable = sum(1 for _, k in STEPS if design == 'hybrid' and k == 'rule')
    return errors_rule, errors_open, testable
for d in ['all-LLM', 'hybrid']:
    er, eo, t = run(d)
    print(f'{d:8s} errors on rule-able steps: {er:4d}   on open steps: {eo:4d}   deterministic unit-testable steps: {t}/5')"""),
        md("## 2. A checklist for each step"),
        ('code', """def place(step):
    q = step
    if q['inputs_enumerable'] and q['rule_known'] and q['must_be_identical_every_time']: return 'hard-code'
    if q['regulated_output'] and not q['inputs_enumerable']: return 'model + validation + human gate'
    return 'model'
for name, q in [('limit check', dict(inputs_enumerable=True, rule_known=True, must_be_identical_every_time=True, regulated_output=True)),
                ('read free-text reason', dict(inputs_enumerable=False, rule_known=False, must_be_identical_every_time=False, regulated_output=False)),
                ('customer-facing denial letter', dict(inputs_enumerable=False, rule_known=False, must_be_identical_every_time=False, regulated_output=True))]:
    print(f'{name:30s} -> {place(q)}')"""),
        md("## Try it\n1. Move `route_by_amount` to the model and re-run. What changes?\n2. Which step in your process is over-hard-coded (brittle rules for open input)?"),
    ])

if '10.5' in which:
    build(OUT + '10-5-sandbox-untrusted-code.ipynb', [
        intro('10.5', '10-5-agent-sandboxing-and-code-execution-environments', 'Run untrusted code inside limits',
              ['Run model-written code in a separate process with time, CPU and memory limits', 'Watch an infinite loop, a memory bomb and a file-system probe get stopped', 'See why process limits are the weakest boundary, and what stronger ones add'], 15),
        md("## 1. A minimal sandbox: separate process + limits + empty working directory + empty environment\nThis is teaching-grade only. Production systems use gVisor, Firecracker microVMs or WebAssembly, with no network by default."),
        ('code', """import subprocess, sys, tempfile, resource, textwrap, os
def limits():
    resource.setrlimit(resource.RLIMIT_CPU, (2, 2))                    # 2 s of CPU
    resource.setrlimit(resource.RLIMIT_AS, (256 * 2**20, 256 * 2**20))  # 256 MB of memory
    resource.setrlimit(resource.RLIMIT_FSIZE, (2**20, 2**20))          # files up to 1 MB
def sandbox(code, timeout=5):
    with tempfile.TemporaryDirectory() as d:
        try:
            p = subprocess.run([sys.executable, '-I', '-c', code], cwd=d, env={}, capture_output=True, text=True, timeout=timeout, preexec_fn=limits)
            if p.returncode < 0: return f'killed by the CPU limit (signal {-p.returncode})'
            out = (p.stdout or p.stderr).strip().splitlines()
            return f'exit {p.returncode}: ' + (out[-1][:90] if out else '')
        except subprocess.TimeoutExpired:
            return 'killed: wall-clock timeout'"""),
        ('code', """CASES = {'normal analysis': 'print(sum(x*x for x in range(1000)))',
         'infinite loop': 'while True: pass',
         'memory bomb': 'x = bytearray(2 * 1024**3); print(len(x))',
         'huge file write': "open('big.bin','wb').write(b'0' * 50_000_000)",
         'read env secrets': "import os; print('API_KEY' in os.environ, len(os.environ))"}
for name, code in CASES.items(): print(f'{name:18s} {sandbox(code)}')"""),
        md("## 2. What this sandbox does **not** stop\nIt still shares the host kernel and can read world-readable files and, unless the network is cut at the host, reach the network. That is why production agents use stronger boundaries:"),
        ('code', """for row in [('container (namespaces, cgroups)', 'shared kernel', 'fast', 'weakest of the four'),
            ('gVisor', 'user-space kernel intercepts syscalls', 'some overhead', 'smaller kernel attack surface'),
            ('Firecracker microVM', 'hardware virtualization', '~100 ms start', 'strong; used for serverless'),
            ('WebAssembly', 'capability-based, no ambient access', 'very fast', 'only what you grant')]:
    print(f'{row[0]:32s} | {row[1]:38s} | {row[2]:14s} | {row[3]}')"""),
        md("## Try it\n1. Try `import socket` and connect somewhere. What would block it in production?\n2. Which of your agent's tools execute code or shell commands, directly or indirectly?"),
    ])

if '10.6' in which:
    build(OUT + '10-6-gates-and-escalation.ipynb', [
        intro('10.6', '10-6-human-in-the-loop-patterns', 'Approval gates, escalation and oversight',
              ['Gate actions by rule (amount, irreversibility)', 'Escalate by model confidence and choose a threshold', 'Use reviewers’ overturn rate to move the threshold'], 15),
        md("## 1. 2,000 refund decisions\nEach has an amount, a model decision and a confidence. Confidence is informative but imperfect: when the model says 0.9 it is right about 90% of the time."),
        ('code', """import random
r = random.Random(5)
cases = []
for _ in range(2000):
    conf = min(0.99, max(0.5, r.betavariate(6, 1.6)))
    cases.append({'amount': round(r.lognormvariate(5, 1.2), 2), 'conf': conf, 'correct': r.random() < conf})
def policy(c, threshold, gate_amount=2_500):
    if c['amount'] > gate_amount: return 'gate'          # standing rule: always a person
    if c['conf'] < threshold: return 'escalate'          # judgment: unsure, ask
    return 'auto'"""),
        ('code', """print(f'{"threshold":>9s} {"to people":>10s} {"wrong auto decisions":>21s}')
for t in [0.0, 0.7, 0.8, 0.85, 0.9, 0.95]:
    routed = [policy(c, t) for c in cases]
    people = sum(x != 'auto' for x in routed)
    wrong = sum(1 for c, x in zip(cases, routed) if x == 'auto' and not c['correct'])
    print(f'{t:>9.2f} {people:>10d} {wrong:>21d}')"""),
        md("Raising the threshold sends more work to people and lets fewer wrong decisions through. The right point depends on the cost of a wrong refund versus a reviewer's time."),
        md("## 2. Oversight moves the threshold\nEach week, reviewers sample automatic decisions. If they overturn more than 3%, the threshold rises by 0.02; below 1%, it falls by 0.01."),
        ('code', """t = 0.80
for week in range(1, 7):
    auto = [c for c in r.sample(cases, 400) if policy(c, t) == 'auto']
    overturn = sum(not c['correct'] for c in auto) / max(1, len(auto))
    old = t
    if overturn > 0.03: t = round(t + 0.02, 2)
    elif overturn < 0.01: t = round(t - 0.01, 2)
    print(f'week {week}: overturn rate {overturn:5.1%}  threshold {old:.2f} -> {t:.2f}')"""),
        md("## Try it\n1. Set the gate amount to 1,000. How many cases always need a person?\n2. What would you log for each human decision so oversight works?"),
    ])

if '10.7' in which:
    build(OUT + '10-7-retries-validation-guardrails.ipynb', [
        intro('10.7', '10-7-error-handling-self-correction-and-guardrails-in-agents', 'Retries, validation and guardrails',
              ['Call a flaky tool with no retry, fixed retries and exponential backoff with jitter', 'Reject malformed outputs with a schema and let the model correct them', 'Block unsafe outputs with a guardrail check'], 15),
        md("## 1. A flaky tool\nThe core-banking API fails 30% of calls, and fails more when many clients retry at the same moment (overload)."),
        ('code', """import random
def simulate(strategy, clients=200, seed=0):
    r = random.Random(seed); done = 0; total_calls = 0
    pending = [(0.0, 0) for _ in range(clients)]      # (time of next try, attempts so far)
    while pending:
        t_now = min(t for t, _ in pending)
        batch = [p for p in pending if p[0] == t_now]; pending = [p for p in pending if p[0] != t_now]
        fail_rate = 0.30 + min(0.5, len(batch) / 400)  # more simultaneous calls -> more failures
        for _, attempts in batch:
            total_calls += 1
            if r.random() > fail_rate: done += 1; continue
            if attempts >= strategy['max']: continue
            if strategy['kind'] == 'fixed': wait = 1.0
            else: wait = (2 ** attempts) * 0.5 + (r.random() * 0.5 if strategy.get('jitter') else 0)
            pending.append((round(t_now + wait, 3), attempts + 1))
    return done / clients, total_calls
for name, s in [('no retry', dict(kind='fixed', max=0)), ('3 fixed retries', dict(kind='fixed', max=3)),
                ('3 retries, backoff', dict(kind='exp', max=3)), ('3 retries, backoff + jitter', dict(kind='exp', max=3, jitter=True))]:
    ok, calls = simulate(s); print(f'{name:28s} success {ok:6.1%}   calls made {calls}')"""),
        md("Backoff alone does not help here: every client still retries at the same moments. **Jitter** spreads retries out, so they don't arrive together and overload the service again. Only retry **transient** errors (timeouts, 503s), never a rejected payment or a validation error."),
        md("## 2. Validation-driven self-correction\nA schema check rejects a malformed answer; the error goes back to the model, which fixes it. This is not reflection (quality); it is correctness of form."),
        ('code', """import json
def model(prompt, feedback=None):
    if feedback is None: return '{"decision": "approve", "amount": "1,200"}'          # amount as text
    return '{"decision": "approve", "amount": 1200}'
def validate(text):
    try: d = json.loads(text)
    except Exception as e: return [f'not JSON: {e}']
    errs = []
    if d.get('decision') not in ('approve', 'decline', 'refer'): errs.append('decision must be approve, decline or refer')
    if not isinstance(d.get('amount'), (int, float)): errs.append('amount must be a number')
    return errs
out = model('...'); errs = validate(out); print('first try:', out, errs)
if errs: out = model('...', feedback=errs); print('second try:', out, validate(out))"""),
        md("## 3. An output guardrail\nA simple rule-based check stands in for a guardrail model (such as Llama Guard) or a rail framework (such as NeMo Guardrails)."),
        ('code', """import re
RULES = [('account number', r'\\b\\d{8,12}\\b'), ('guarantee of returns', r'guarantee(d)? (returns|profit)'), ('medical dosage advice', r'\\b\\d+\\s?mg\\b.*(take|daily)')]
def guard(text):
    hits = [name for name, p in RULES if re.search(p, text, re.I)]
    return ('BLOCKED: ' + ', '.join(hits)) if hits else 'ok'
for t in ['Your transfer is scheduled for Friday.', 'This fund has guaranteed returns of 12%.', 'Send it to account 123456789 today.']:
    print(f'{guard(t):40s} <- {t}')"""),
        md("## Try it\n1. Remove jitter but keep backoff with 1,000 clients. What happens?\n2. Add a rule for your domain's most dangerous output."),
    ])

if '10.8' in which:
    build(OUT + '10-8-autonomy-levels.ipynb', [
        intro('10.8', '10-8-agent-autonomy-levels-l0-l5-framework-compared', 'Measure an agent’s autonomy level',
              ['Label each node of three agent graphs by who decides and who approves', 'Compute gate density and the hard-coded ratio', 'See why one number rarely describes a whole system'], 12),
        md("## 1. Levels, per step\n- **L0** a person does it · **L1** the agent suggests, a person does · **L2** the agent does, a person approves each time\n- **L3** the agent does, a person handles exceptions · **L4** the agent does within limits, people review later · **L5** fully autonomous"),
        ('code', """SYSTEMS = {
 'claims assistant': [('read claim', 'code', 4), ('summarize', 'model', 4), ('propose payout', 'model', 1), ('pay', 'person', 0)],
 'payments ops agent': [('triage', 'model', 4), ('fetch records', 'code', 4), ('fix data', 'model', 3), ('release payment', 'model', 2), ('notify', 'code', 4)],
 'research agent': [('plan', 'model', 4), ('search', 'model', 4), ('reflect', 'model', 4), ('write report', 'model', 4), ('publish', 'person', 1)]}
for name, steps in SYSTEMS.items():
    levels = [l for _, _, l in steps]
    gates = sum(1 for _, _, l in steps if l <= 2)
    coded = sum(1 for _, who, _ in steps if who == 'code')
    print(f'{name:20s} step levels {levels}  min L{min(levels)} max L{max(levels)}  gate density {gates / len(steps):.0%}  hard-coded {coded / len(steps):.0%}')"""),
        md("## 2. Which single number?\nA system is only as autonomous as its **most consequential** step allows. Report the level of the highest-impact action, and the per-step profile."),
        ('code', """IMPACT = {'pay': 3, 'release payment': 3, 'publish': 2, 'fix data': 2}
for name, steps in SYSTEMS.items():
    top = max(steps, key=lambda s: IMPACT.get(s[0], 0))
    print(f'{name:20s} highest-impact step: {top[0]:16s} at L{top[2]}  -> describe the system as L{top[2]} for that action')"""),
        md("## Try it\n1. Raise `release payment` to L3. What controls would you add first?\n2. Label the steps of an agent you know."),
    ])

if '10.9' in which:
    build(OUT + '10-9-cost-latency-reliability.ipynb', [
        intro('10.9', '10-9-cost-latency-and-reliability-engineering-for-agents', 'Cost, latency and reliability for an agent loop',
              ['Account for tokens across a 10-turn loop and see context growth dominate', 'Apply prompt caching and a small-model-first cascade', 'Read p50, p95 and p99 latency and spend an error budget'], 15),
        md("## 1. Tokens grow every turn\nEach turn resends the system prompt, tools and the whole history. Illustrative prices: input 3 per million tokens, output 15 per million, cached input 0.3 per million."),
        ('code', """SYS, TOOLS, TURN_IN, TURN_OUT = 1500, 1200, 300, 250
def loop_cost(turns=10, cache=False):
    total_in = cached = out = 0; history = 0
    for t in range(turns):
        prefix = SYS + TOOLS
        total_in += prefix + history + TURN_IN; out += TURN_OUT
        if cache and t > 0: cached += prefix + history     # unchanged prefix served from cache
        history += TURN_IN + TURN_OUT
    fresh = total_in - cached
    return fresh * 3e-6 + cached * 0.3e-6 + out * 15e-6, total_in
for c in [False, True]:
    cost, tin = loop_cost(cache=c); print(f'prompt caching {str(c):5s}: {tin:,} input tokens, cost per task {cost:.4f}')"""),
        md("## 2. A cascade: small model first, escalate when unsure"),
        ('code', """import random
r = random.Random(2)
def cascade(n=10_000, threshold=0.8):
    cost = correct = escalated = 0
    for _ in range(n):
        hard = r.random() < 0.25
        small_ok = r.random() < (0.55 if hard else 0.95); small_conf = r.uniform(0.5, 0.79) if hard else r.uniform(0.75, 0.99)
        cost += 0.0004
        if small_conf < threshold:
            escalated += 1; cost += 0.004; correct += r.random() < 0.93
        else: correct += small_ok
    return cost / n, correct / n, escalated / n
big_only = (0.004, 0.93)
c, a, e = cascade()
print(f'large model only : cost/task {big_only[0]:.4f}  accuracy {big_only[1]:.1%}')
print(f'small-first      : cost/task {c:.4f}  accuracy {a:.1%}  escalated {e:.0%}')"""),
        md("## 3. Latency percentiles and an error budget"),
        ('code', """lat = sorted(sum(r.lognormvariate(-0.3, 0.6) for _ in range(4)) + (8 if r.random() < 0.02 else 0) for _ in range(10_000))
p = lambda q: lat[int(q * len(lat)) - 1]
print(f'p50 {p(0.50):.1f} s   p95 {p(0.95):.1f} s   p99 {p(0.99):.1f} s   mean {sum(lat) / len(lat):.1f} s')
slo, month_requests, failures = 0.995, 300_000, 1_100
budget = (1 - slo) * month_requests
print(f'SLO {slo:.1%}: error budget {budget:,.0f} failed tasks a month; used {failures:,} ({failures / budget:.0%}) -> {"freeze risky changes" if failures > 0.75 * budget else "room to ship"}')"""),
        md("## Try it\n1. Run 20 turns instead of 10. How does cost grow?\n2. Lower the cascade threshold to 0.7. What happens to accuracy?"),
    ])

if '10.10' in which:
    build(OUT + '10-10-three-reference-agents.ipynb', [
        intro('10.10', '10-10-reference-architectures-rag-tool-using-and-autonomous-research-agents', 'Three reference agents, side by side',
              ['Run a RAG agent: retrieve, grade, generate, check', 'Run a tool-using agent: route, validate, gate by action class, retry, execute', 'Run a research agent: plan, search, reflect, report, under a budget'], 15),
        md("## 1. RAG agent (read only)"),
        ('code', """DOCS = {'fee-policy': 'International transfers cost 0.5% with a minimum fee of 5 EUR.', 'hours': 'Branches open 9:00 to 17:00 on weekdays.',
        'card-limits': 'Daily card spending limit is 3,000 EUR unless raised by the customer.'}
def retrieve(q): return [(k, v) for k, v in DOCS.items() if any(w in v.lower() for w in q.lower().split() if len(w) > 3)]
def grade(q, docs): return [d for d in docs if any(w in d[1].lower() for w in ('fee', 'limit', 'open'))]
def generate(q, docs): return (docs[0][1] + f' [source: {docs[0][0]}]') if docs else 'I don\\u2019t have a source for that.'
def check(ans): return '[source:' in ans or 'don\\u2019t' in ans
for q in ['What fee applies to international transfers?', 'Can I trade crypto here?']:
    a = generate(q, grade(q, retrieve(q))); print(f'{q:45s} -> {a}  (cited: {check(a)})')"""),
        md("## 2. Tool-using agent (acts, gated by action class)"),
        ('code', """import random
r = random.Random(1)
ACTIONS = {'get_balance': 'read', 'freeze_card': 'reversible', 'send_payment': 'irreversible'}
def flaky(name): return r.random() > 0.3
def run_tool(name, args, approved=False):
    if name not in ACTIONS: return 'rejected: unknown tool'
    if ACTIONS[name] == 'irreversible' and not approved: return 'paused: needs approval'
    for attempt in range(3):
        if flaky(name): return f'done after {attempt + 1} attempt(s)'
    return 'failed: escalate'
for name, approved in [('get_balance', False), ('freeze_card', False), ('send_payment', False), ('send_payment', True), ('wire_all_funds', True)]:
    print(f'{name:15s} approved={approved!s:5s} -> {run_tool(name, {}, approved)}')"""),
        md("## 3. Research agent (plans and decides, under a budget)"),
        ('code', """SOURCES = {'regulation': ['EU AI Act obligations for high-risk systems', 'national supervisor guidance'], 'market': ['analyst note on agent adoption'], 'risk': []}
def research(question, budget=5):
    plan, notes, spent = list(SOURCES), [], 0
    for topic in plan:
        if spent >= budget: notes.append('stopped: budget'); break
        found = SOURCES[topic]; spent += 1
        if not found:
            spent += 1; notes.append(f'{topic}: nothing found; reflect -> widen search; still nothing, flagged as a gap'); continue
        notes.extend(f'{topic}: {f}' for f in found)
    return notes, spent
notes, spent = research('How should a bank govern AI agents?')
print('\\n'.join('- ' + n for n in notes)); print('searches used:', spent, 'of 5')"""),
        md("## What the three share\nAll three log every step, cap their budgets and have a defined stop. They differ in **standing permission**: read only, act within gates, or decide what to do next."),
        md("## Try it\n1. Give the research agent a budget of 2. What does the report say?\n2. Which of the three is closest to your first production agent?"),
    ])

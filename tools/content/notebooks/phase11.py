import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-11/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/multi-agent-systems/'


def intro(ch, slug, title, does, minutes):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 11 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Plain Python only: no keys, no installs. Stand-in agents with stated error rates and timings play the LLMs, so the multi-agent mechanics are visible and repeatable.""")


md = lambda t: ('md', t)
which = sys.argv[1:] or [f'11.{i}' for i in range(1, 9)]

if '11.1' in which:
    build(OUT + '11-1-one-agent-or-several.ipynb', [
        intro('11.1', '11-1-why-multi-agent-decomposition-specialization-parallelism', 'One agent or several?',
              ['Run a due-diligence task with one generalist agent and with an orchestrator plus three specialists', 'Measure wall-clock time, tokens and accuracy', 'Apply the three-condition check before splitting'], 15),
        md("## 1. The task\nA counterparty review has three independent parts: **sanctions screening**, **financial statements** and **adverse media**. Each part needs its own tools and instructions."),
        ('code', """import random
PARTS = {'sanctions': dict(tools=4, seconds=20, tokens=6_000), 'financials': dict(tools=5, seconds=35, tokens=12_000), 'media': dict(tools=3, seconds=25, tokens=9_000)}
def accuracy(tools_in_context):         # more tools and instructions in one context -> more confusion (illustrative)
    return max(0.5, 0.97 - 0.012 * tools_in_context)
r = random.Random(4)
def single(n=500):
    all_tools = sum(p['tools'] for p in PARTS.values())
    secs = sum(p['seconds'] for p in PARTS.values()); toks = sum(p['tokens'] for p in PARTS.values()) * 1.3   # one long, growing context
    ok = sum(all(r.random() < accuracy(all_tools) for _ in PARTS) for _ in range(n)) / n
    return secs, toks, ok
def multi(n=500):
    secs = max(p['seconds'] for p in PARTS.values()) + 10                # parallel + orchestration overhead
    toks = sum(p['tokens'] + 3_000 for p in PARTS.values()) + 5_000       # each worker re-reads a brief; lead synthesizes
    ok = sum(all(r.random() < accuracy(p['tools']) for p in PARTS.values()) and r.random() < 0.98 for _ in range(n)) / n   # synthesis can slip too
    return secs, toks, ok
for name, f in [('one generalist agent', single), ('orchestrator + 3 specialists', multi)]:
    s, t, a = f(); print(f'{name:30s} wall clock {s:4.0f} s   tokens {t:7,.0f}   all three parts right {a:6.1%}')"""),
        md("Faster and more accurate here, but with more tokens: the classic multi-agent trade. Anthropic reported its multi-agent research system used roughly 15 times the tokens of a chat interaction."),
        md("## 2. Check the three conditions first"),
        ('code', """def should_split(task):
    reasons = []
    if task['separable']: reasons.append('decomposition: parts are genuinely separable')
    if task['different_tools_or_skills']: reasons.append('specialization: parts need different tools or instructions')
    if task['latency_matters'] and task['separable']: reasons.append('parallelism: wall-clock time matters')
    verdict = 'split' if task['separable'] and len(reasons) >= 2 and task['value_covers_tokens'] else 'keep one agent'
    return verdict, reasons
for name, t in [('counterparty review', dict(separable=True, different_tools_or_skills=True, latency_matters=True, value_covers_tokens=True)),
                ('write one client email', dict(separable=False, different_tools_or_skills=False, latency_matters=False, value_covers_tokens=False)),
                ('tightly coupled code refactor', dict(separable=False, different_tools_or_skills=True, latency_matters=True, value_covers_tokens=True))]:
    v, rs = should_split(t); print(f'{name:30s} -> {v:15s} {rs}')"""),
        md("## Try it\n1. Make the parts depend on each other (financials needs the sanctions result). What happens to the parallel speed-up?\n2. Which of your tasks pass all three conditions?"),
    ])

if '11.2' in which:
    build(OUT + '11-2-topologies.ipynb', [
        intro('11.2', '11-2-multi-agent-topologies-compared', 'Five topologies, counted and tested',
              ['Count communication links for five topologies as agents grow', 'See how a pipeline propagates an early error', 'See how voting helps when agents err independently'], 12),
        md("## 1. Links grow differently"),
        ('code', """def links(top, n):
    return {'hierarchical': n - 1, 'pipeline': n - 1, 'mesh': n * (n - 1) // 2, 'debate (peer round)': n * (n - 1) // 2, 'blackboard': n}[top]
tops = ['hierarchical', 'pipeline', 'mesh', 'debate (peer round)', 'blackboard']
print(f'{"agents":>6s} ' + ' '.join(f'{t:>20s}' for t in tops))
for n in [3, 4, 6, 10, 20]: print(f'{n:>6d} ' + ' '.join(f'{links(t, n):>20d}' for t in tops))"""),
        md("## 2. Pipelines propagate early errors\nFour stages, each 95% reliable on its own. A wrong early stage poisons everything after it."),
        ('code', """import random
r = random.Random(1)
def pipeline(stages=4, p=0.95, n=10_000):
    return sum(all(r.random() < p for _ in range(stages)) for _ in range(n)) / n
for s in [1, 2, 4, 6, 8]: print(f'{s} stages: end-to-end {pipeline(s):6.1%}')"""),
        md("## 3. Voting helps only when errors are independent\nFive agents, each 70% right. Majority vote with independent errors vs errors that are 80% shared (same model, same prompt)."),
        ('code', """def vote(n_agents=5, p=0.7, shared=0.0, n=20_000):
    right = 0
    for _ in range(n):
        common = r.random() < p
        votes = [common if r.random() < shared else (r.random() < p) for _ in range(n_agents)]
        right += sum(votes) > n_agents // 2
    return right / n
print(f'one agent:                 {0.7:6.1%}')
print(f'5 agents, independent:     {vote(shared=0.0):6.1%}')
print(f'5 agents, 80% shared view: {vote(shared=0.8):6.1%}')"""),
        md("## Try it\n1. At what number of agents does a mesh need more than 100 links?\n2. Make the five voters different models (lower `shared`). How much does accuracy improve?"),
    ])

if '11.3' in which:
    build(OUT + '11-3-messages-and-envelopes.ipynb', [
        intro('11.3', '11-3-agent-communication-protocols-and-message-passing', 'Payloads, timing and envelopes',
              ['Compare structured and natural-language payloads on 1,000 hand-offs', 'Compare synchronous and asynchronous hand-offs on wall-clock time', 'Use an envelope (correlation ID, deadline, idempotency key) to drop duplicate deliveries'], 12),
        md("## 1. Structured vs natural-language payloads\nA screening agent hands a result to a decision agent. With prose, the reader must extract fields; with a schema, they are already fields. Illustrative error rates."),
        ('code', """import random, json, uuid, time
r = random.Random(2)
def handoff(kind, n=1000):
    misread = 0
    for _ in range(n):
        if kind == 'prose' and r.random() < 0.06: misread += 1      # wrong field extracted from a paragraph
        if kind == 'schema' and r.random() < 0.003: misread += 1    # rare: schema-valid but semantically wrong
    return misread
print('natural-language payload, misread hand-offs:', handoff('prose'))
print('structured payload, misread hand-offs:      ', handoff('schema'))
print('(prose still wins for nuance: add a free-text "notes" field alongside the schema)')"""),
        md("## 2. Synchronous vs asynchronous\nFive sub-tasks taking 2 to 9 seconds. Synchronous: wait for each reply before sending the next. Asynchronous: send all, collect replies as they arrive."),
        ('code', """import asyncio
DUR = [2, 9, 4, 3, 6]
sync_total = sum(DUR); async_total = max(DUR)
print(f'synchronous: {sync_total} s   asynchronous: {async_total} s   (but async needs correlation IDs to match replies)')"""),
        md("## 3. Envelopes: match replies and drop duplicates\nMessage queues can deliver the same message twice. An idempotency key lets the receiver ignore repeats."),
        ('code', """def envelope(sender, recipient, body, corr):
    return {'id': str(uuid.uuid4()), 'correlation_id': corr, 'sender': sender, 'recipient': recipient,
            'sent_at': time.time(), 'deadline_s': 30, 'idempotency_key': f"{corr}:{body['action']}", 'body': body}
seen, actions = set(), []
corr = 'case-7781'
msgs = [envelope('screener', 'decider', {'action': 'flag', 'hit': 'possible match'}, corr)]
msgs.append(dict(msgs[0]))            # the queue delivers it twice
for m in msgs:
    if m['idempotency_key'] in seen: print('duplicate dropped:', m['idempotency_key']); continue
    seen.add(m['idempotency_key']); actions.append(m['body']['action'])
print('actions taken:', actions)
print(json.dumps({k: v for k, v in msgs[0].items() if k != 'sent_at'}, indent=1))"""),
        md("## Try it\n1. Add a `schema_version` field. Why would a receiver need it?\n2. What should happen when a reply arrives after its deadline?"),
    ])

if '11.4' in which:
    build(OUT + '11-4-role-design.ipynb', [
        intro('11.4', '11-4-role-design-and-prompt-specialization-for-sub-agents', 'Write roles that don\u2019t overlap',
              ['Build role prompts from four parts: scope, tools, output format, boundaries', 'Route 300 work items to three sub-agents with vague and with explicit roles', 'Count duplicated work and dropped items'], 12),
        md("## 1. A role is a system prompt with four parts"),
        ('code', """def role_prompt(name, scope, tools, fmt, not_mine):
    return (f"You are the {name}.\\nYour scope: {scope}.\\nTools you may use: {', '.join(tools)}.\\n"
            f"Return: {fmt}.\\nNot yours (hand back to the orchestrator): {'; '.join(not_mine)}.")
print(role_prompt('Sanctions Screener', 'screen named parties against sanctions lists', ['sanctions_search'],
                  'JSON {party, list, match_score, evidence}', ['adverse media', 'credit risk', 'final decisions']))"""),
        md("## 2. Vague roles overlap; explicit boundaries don't\nEach work item has a topic. With vague roles, an agent takes any item that *sounds* related; with explicit scopes and \"not mine\" lists, each item has exactly one owner."),
        ('code', """import random
r = random.Random(6)
TOPICS = ['sanctions', 'pep', 'adverse media', 'financials', 'ownership', 'litigation']
items = [r.choice(TOPICS) for _ in range(300)]
VAGUE = {'Screener': {'sanctions', 'pep', 'adverse media', 'litigation'}, 'Analyst': {'financials', 'ownership', 'litigation'}, 'Media': {'adverse media', 'litigation'}}
EXPLICIT = {'Screener': {'sanctions', 'pep'}, 'Analyst': {'financials', 'ownership'}, 'Media': {'adverse media', 'litigation'}}
def route(roles):
    dup = drop = 0
    for t in items:
        owners = [a for a, s in roles.items() if t in s and r.random() < 0.9]   # agents occasionally miss items
        if len(owners) > 1: dup += 1
        if not owners: drop += 1
    return dup, drop
for name, roles in [('vague roles', VAGUE), ('explicit scopes + boundaries', EXPLICIT)]:
    d, x = route(roles); print(f'{name:30s} duplicated items {d:3d}   dropped items {x:3d}')"""),
        md("Explicit roles end duplication, but drops remain when an agent misses an item: the **orchestrator** must check that every item came back owned. That is why the orchestrator's prompt is a different kind of prompt."),
        md("## Try it\n1. Add a fourth agent for 'litigation' only. What happens to duplicates?\n2. Write the 'not mine' list for a role in your own work."),
    ])

if '11.5' in which:
    build(OUT + '11-5-voting-judges-leases.ipynb', [
        intro('11.5', '11-5-coordination-consensus-and-conflict-resolution-among-agents', 'Votes, judges and leases',
              ['Claim work with a lease so two agents never process the same case', 'Vote on 1,000 adverse-media matches and see agreement without correctness', 'Add a judge and an escalation rule for split decisions'], 15),
        md("## 1. Coordination: a lease on each case\nTwo agents poll the same queue. A lease says who owns a case until it expires."),
        ('code', """import random, time
LEASES = {}
def claim(case, agent, now, ttl=30):
    holder = LEASES.get(case)
    if holder and holder[1] > now and holder[0] != agent: return False
    LEASES[case] = (agent, now + ttl); return True
now = 0
print('A claims C-1:', claim('C-1', 'A', now)); print('B claims C-1:', claim('C-1', 'B', now + 5))
print('B claims C-1 after A\\'s lease expires:', claim('C-1', 'B', now + 40))"""),
        md("## 2. Agreement is not correctness\nThree reviewers decide whether a news article is about the client. When they share the same blind spot (same model, same prompt), they agree confidently and wrongly."),
        ('code', """r = random.Random(9)
def review(n=1000, shared=0.0):
    unanimous_wrong = majority_right = 0
    for _ in range(n):
        truth = r.random() < 0.3
        blind = r.random() < 0.15                            # a hard case: a shared blind spot
        votes = []
        for _ in range(3):
            if blind and r.random() < shared: votes.append(not truth)
            else: votes.append(truth if r.random() < 0.85 else not truth)
        majority = sum(votes) >= 2
        majority_right += majority == truth
        unanimous_wrong += len(set(votes)) == 1 and votes[0] != truth
    return majority_right / n, unanimous_wrong
for name, s in [('diverse reviewers', 0.0), ('same model, same prompt', 0.9)]:
    acc, uw = review(shared=s); print(f'{name:26s} majority accuracy {acc:6.1%}   unanimous but wrong: {uw}')"""),
        md("## 3. Resolve splits: judge, then escalate"),
        ('code', """def resolve(votes, judge_conf):
    if len(set(votes)) == 1: return 'accept unanimous'
    if judge_conf >= 0.8: return 'judge decides'
    return 'escalate to analyst'
for votes, jc in [([True, True, True], None), ([True, False, True], 0.9), ([True, False, False], 0.6)]:
    print(votes, '->', resolve(votes, jc or 0))"""),
        md("## Try it\n1. Sample 10% of unanimous decisions for human review. Why?\n2. Make the lease too short (2 s) for a 10 s task. What goes wrong?"),
    ])

if '11.6' in which:
    build(OUT + '11-6-lost-updates.ipynb', [
        intro('11.6', '11-6-shared-memory-and-state-management-across-agents', 'Lost updates, and three ways to prevent them',
              ['Let 8 agents update a shared case-capacity counter at once and lose updates', 'Fix it with a lock, with optimistic version checks, and with a reducer', 'Compare correctness and retries'], 12),
        md("## 1. The default is a lost update\nEach agent reads the counter, thinks for a moment, then writes back its value + 1. Read-think-write without coordination loses work."),
        ('code', """import threading, time, random
class Store:
    def __init__(self): self.value, self.version, self.lock = 0, 0, threading.Lock()
def naive(store, k):
    for _ in range(k):
        v = store.value; time.sleep(random.uniform(0, 0.001)); store.value = v + 1
def run(worker, agents=8, k=50):
    s = Store(); ts = [threading.Thread(target=worker, args=(s, k)) for _ in range(agents)]
    [t.start() for t in ts]; [t.join() for t in ts]; return s
s = run(naive); print(f'expected 400, got {s.value}  ({400 - s.value} updates lost)')"""),
        md("## 2. Pessimistic: take a lock first"),
        ('code', """def locked(store, k):
    for _ in range(k):
        with store.lock:
            v = store.value; time.sleep(random.uniform(0, 0.001)); store.value = v + 1
t0 = time.time(); s = run(locked); print(f'lock:       got {s.value}   time {time.time() - t0:.2f} s (agents wait for each other)')"""),
        md("## 3. Optimistic: write only if nobody else did, else retry"),
        ('code', """retries = [0]
def optimistic(store, k):
    for _ in range(k):
        while True:
            v, ver = store.value, store.version; time.sleep(random.uniform(0, 0.001))
            with store.lock:                                  # the compare-and-set itself is atomic
                if store.version == ver: store.value, store.version = v + 1, ver + 1; break
            retries[0] += 1
t0 = time.time(); s = run(optimistic); print(f'optimistic: got {s.value}   time {time.time() - t0:.2f} s   retries {retries[0]}')"""),
        md("## 4. Reducer: agents send changes, one function merges them\nInstead of overwriting the value, each agent appends a change; a reducer (like LangGraph's per-key reducers) combines them."),
        ('code', """changes = []
def reducer_worker(store, k):
    for _ in range(k): changes.append(+1)                    # append is the only shared operation
run(reducer_worker); print('reducer:    got', sum(changes))"""),
        md("## Try it\n1. When is a stale read fine (for example, a dashboard)?\n2. Which shared fields in your agents need a lock, and which can use a reducer?"),
    ])

if '11.7' in which:
    build(OUT + '11-7-frameworks-five-dimensions.ipynb', [
        intro('11.7', '11-7-multi-agent-orchestration-frameworks-compared', 'Four frameworks on five dimensions',
              ['Load what four frameworks ship for topology, messages, roles, consensus and shared state', 'Filter for your requirements', 'See the gap all four share'], 10),
        ('code', """import pandas as pd
rows = {
 'LangGraph': ['general graph: any topology, nested subgraphs', 'structured shared state', 'implicit (prompt text and code)', 'supervisor routing; no voting primitive', 'per-key reducers (built in)'],
 'CrewAI': ['sequential and hierarchical processes', 'task outputs passed as context', 'explicit role/goal/backstory', 'manager reviews; no voting primitive', 'memory scopes; no documented lock or merge'],
 'Microsoft Agent Framework': ['named patterns: group chat, handoff, Magentic', 'conversation broadcast', 'implicit (name, description, instructions)', 'speaker selection; no voting primitive', 'broadcast and resync; no field-level lock'],
 'OpenAI Agents SDK': ['handoffs and agents-as-tools', 'conversation history + typed handoff input', 'implicit (instructions, handoff description)', 'guardrails, not consensus', 'shared context object; no concurrency control']}
df = pd.DataFrame(rows, index=['topology', 'communication', 'roles', 'consensus', 'shared state']).T
df"""),
        ('code', "df[df['shared state'].str.contains('reducer')][['shared state']]"),
        ('code', """print('Frameworks shipping a voting or quorum primitive:', [f for f in df.index if 'no voting' not in df.loc[f, 'consensus'] and 'not consensus' not in df.loc[f, 'consensus']] or 'none')"""),
        md("Every framework leaves **consensus** to you, and three of four leave **concurrent writes** to you. Plan to build those pieces (11.5, 11.6) whichever you choose. Framework features change: check current docs."),
        md("## Try it\nAdd a column for your top requirement and score each framework 0 to 2."),
    ])

if '11.8' in which:
    build(OUT + '11-8-three-blueprints.ipynb', [
        intro('11.8', '11-8-multi-agent-reference-architecture-blueprints', 'Three multi-agent blueprints',
              ['Run a hierarchical filing compiler with a synchronous join', 'Run an adverse-media adjudicator with three reviewers and a judge', 'Run a case-capacity ledger with optimistic concurrency'], 15),
        md("## Blueprint 1: quarterly filing compiler (hierarchical, synchronous join)\nAn orchestrator fans out sections to specialists and waits for **all** of them before assembling; a missing section blocks filing."),
        ('code', """import random, asyncio
r = random.Random(3)
async def section(name):
    await asyncio.sleep(r.uniform(0.05, 0.2)); return name, (None if name == 'liquidity' and r.random() < 0.5 else f'{name} draft')
async def compile_filing():
    results = dict(await asyncio.gather(*(section(s) for s in ['capital', 'liquidity', 'credit risk', 'market risk'])))
    missing = [k for k, v in results.items() if v is None]
    return ('BLOCKED, missing: ' + ', '.join(missing)) if missing else 'assembled: ' + '; '.join(results.values())
for attempt in range(1, 4): print(f'attempt {attempt}:', await compile_filing())"""),
        md("## Blueprint 2: adverse-media adjudicator (debate + judge)"),
        ('code', """def reviewers(article_about_client):
    return [article_about_client if r.random() < 0.85 else not article_about_client for _ in range(3)]
def adjudicate(votes):
    if len(set(votes)) == 1: return 'MATCH' if votes[0] else 'NO MATCH'
    judge_conf = r.uniform(0.5, 1.0)
    return ('judge: ' + ('MATCH' if sum(votes) >= 2 else 'NO MATCH')) if judge_conf > 0.8 else 'escalate to analyst'
outcomes = [adjudicate(reviewers(r.random() < 0.3)) for _ in range(200)]
from collections import Counter
print(Counter(o.split(':')[0] if ':' in o else o for o in outcomes))"""),
        md("## Blueprint 3: case-capacity ledger (shared state with optimistic writes)"),
        ('code', """ledger = {'capacity': 20, 'version': 0}
def assign(agent):
    for attempt in range(5):
        snap = dict(ledger)
        if snap['capacity'] == 0: return f'{agent}: no capacity'
        if r.random() < 0.3: ledger['version'] += 1          # someone else wrote first
        if ledger['version'] == snap['version']:
            ledger.update(capacity=snap['capacity'] - 1, version=snap['version'] + 1); return f'{agent}: assigned after {attempt + 1} attempt(s)'
    return f'{agent}: gave up, escalate'
print('\\n'.join(assign(f'agent-{i}') for i in range(6))); print('ledger:', ledger)"""),
        md("## Try it\n1. Let the filing compiler retry a missing section once. How often does it still block?\n2. Which blueprint is closest to a multi-agent idea in your organization?"),
    ])

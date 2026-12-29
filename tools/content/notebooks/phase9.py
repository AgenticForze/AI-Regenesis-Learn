import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-9/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/agentic-frameworks-landscape/'


def intro(ch, slug, title, does, minutes):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 9 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Plain Python only: no frameworks to install, no keys. The point is to see the *ideas* behind each product family, so you can recognize them in any framework you meet later. Product details reflect mid-2026 and change often.""")


md = lambda t: ('md', t)
which = sys.argv[1:] or [f'9.{i}' for i in range(1, 8)]

if '9.1' in which:
    build(OUT + '9-1-map-your-stack.ipynb', [
        intro('9.1', '9-1-why-an-ecosystem-landscape-chapter-how-to-read-this-phase', 'Map the ecosystem onto the blueprint',
              ['Sort named products into frameworks, cloud platforms and protocols', 'Map each family to the 8.10 blueprint layers it covers', 'See which layers you still own whatever you choose'], 8),
        md("## 1. Three families\nA **framework** is a library you import. A **cloud platform** is infrastructure someone else runs. A **protocol** is a specification that lets parts talk to each other."),
        ('code', """PRODUCTS = {'LangGraph': 'framework', 'CrewAI': 'framework', 'Microsoft Agent Framework': 'framework', 'OpenAI Agents SDK': 'framework',
            'Amazon Bedrock AgentCore': 'platform', 'Microsoft Foundry Agent Service': 'platform', 'Gemini Enterprise Agent Platform': 'platform',
            'Model Context Protocol (MCP)': 'protocol', 'Agent2Agent (A2A)': 'protocol'}
for fam in ['framework', 'platform', 'protocol']:
    print(f'{fam:9s}:', ', '.join(p for p, f in PRODUCTS.items() if f == fam))"""),
        md("## 2. Which blueprint layers does each family help with?"),
        ('code', """LAYERS = ['input guard', 'context + memory', 'planning loop', 'tool validation', 'confirmation', 'tools', 'output guard', 'logging']
HELPS = {'framework': {'context + memory', 'planning loop', 'tool validation', 'tools', 'logging'},
         'platform':  {'context + memory', 'tools', 'logging', 'input guard', 'output guard'},
         'protocol':  {'tools'}}
print(f'{"layer":18s} framework platform protocol')
for l in LAYERS:
    print(f'{l:18s}', '   ✓    ' if l in HELPS['framework'] else '   -    ', '   ✓    ' if l in HELPS['platform'] else '   -    ', '   ✓' if l in HELPS['protocol'] else '   -')
owned = [l for l in LAYERS if not any(l in h for h in HELPS.values())]
print('\\nalways yours to design:', owned)"""),
        md("Coverage varies by product and changes often, so treat this as a starting map. What never moves to a vendor: **your policy** (what needs confirmation, what is blocked) and **accountability**."),
        md("## Try it\n1. Add two tools your organization already uses and classify them.\n2. Which layer would you want a vendor to own, and which never?"),
    ])

if '9.2' in which:
    build(OUT + '9-2-three-orchestration-styles.ipynb', [
        intro('9.2', '9-2-orchestration-frameworks-at-a-glance', 'One task, three orchestration styles',
              ['Build the same small task as an explicit graph, as role-based "crew" agents, and as minimal primitives with a handoff', 'Compare where control flow lives in each', 'Count the decisions you make vs the framework makes'], 12),
        md("## The task\nA customer email arrives. Classify it; if it is a complaint, draft an apology; if it is a refund request, check the payment; then write a reply. A rule-based stand-in plays the LLM."),
        ('code', """def llm_classify(text): return 'refund' if 'refund' in text else 'complaint' if 'unhappy' in text else 'question'
def check_payment(pid): return {'P-1001': 'settled'}.get(pid, 'unknown')
EMAIL = 'Hi, I would like a refund for P-1001.'"""),
        md("## Style 1: explicit graph (LangGraph-like)\nYou declare nodes and edges, including the branch. Control flow is visible in code."),
        ('code', """graph = {'classify': lambda s: {**s, 'kind': llm_classify(s['email'])},
         'refund':   lambda s: {**s, 'facts': 'payment ' + check_payment('P-1001')},
         'apology':  lambda s: {**s, 'facts': 'apology drafted'},
         'reply':    lambda s: {**s, 'reply': f"Reply ({s['kind']}): {s.get('facts', 'answered')}"}}
edges = {'classify': lambda s: {'refund': 'refund', 'complaint': 'apology'}.get(s['kind'], 'reply'), 'refund': lambda s: 'reply', 'apology': lambda s: 'reply', 'reply': lambda s: None}
state, node, path = {'email': EMAIL}, 'classify', []
while node:
    path.append(node); state = graph[node](state); node = edges[node](state)
print(' -> '.join(path)); print(state['reply'])"""),
        md("## Style 2: role-based crew (CrewAI-like)\nYou define agents by role and goal and give a list of tasks; the framework's process decides hand-offs (here, sequential)."),
        ('code', """class RoleAgent:
    def __init__(self, role, goal, work): self.role, self.goal, self.work = role, goal, work
triage  = RoleAgent('Triage analyst', 'Classify the email', lambda ctx: {'kind': llm_classify(ctx['email'])})
ops     = RoleAgent('Payments ops', 'Check facts if needed', lambda ctx: {'facts': 'payment ' + check_payment('P-1001')} if ctx['kind'] == 'refund' else {})
writer  = RoleAgent('Customer writer', 'Write the reply', lambda ctx: {'reply': f"Reply ({ctx['kind']}): {ctx.get('facts', 'answered')}"})
ctx = {'email': EMAIL}
for agent in [triage, ops, writer]:              # the 'process': sequential
    ctx.update(agent.work(ctx)); print(f'{agent.role:16s} done')
print(ctx['reply'])"""),
        md("## Style 3: minimal primitives with handoff (Agents SDK-like)\nOne agent with tools; it can hand the conversation to a specialist agent. The model decides when."),
        ('code', """def refund_agent(msg): return f"Reply (refund): payment {check_payment('P-1001')}"
def front_agent(msg):
    if llm_classify(msg) == 'refund': return ('handoff', refund_agent)   # the model chooses to hand off
    return ('final', f'Reply ({llm_classify(msg)}): answered')
kind, out = front_agent(EMAIL)
print('front agent ->', kind)
print(out(EMAIL) if kind == 'handoff' else out)"""),
        md("## Where does control flow live?"),
        ('code', """rows = [('Explicit graph', 'your code: nodes + edges', 'high', 'most upfront work'),
        ('Role-based crew', 'framework process over roles', 'medium', 'fast to describe teams'),
        ('Primitives + handoff', 'the model, via handoffs', 'lower', 'least code to start')]
print(f'{"style":22s} {"control flow decided by":32s} {"predictability":15s} note')
for r in rows: print(f'{r[0]:22s} {r[1]:32s} {r[2]:15s} {r[3]}')"""),
        md("## Try it\n1. Add an escalation branch for angry emails in each style. Which style made it easiest to see?\n2. Which style would your risk team find easiest to review?"),
    ])

if '9.3' in which:
    build(OUT + '9-3-managed-vs-self-run-cost.ipynb', [
        intro('9.3', '9-3-cloud-native-agent-builders-at-a-glance', 'Managed platform or self-run: where costs cross',
              ['Model monthly cost of a managed agent platform vs running a framework yourself', 'Find the volume where the lines cross', 'List what the managed side includes that you would otherwise build'], 10),
        md("## 1. An illustrative cost model\nAll prices are made up for teaching; real pricing varies by vendor and changes often. The **shape** is what matters."),
        ('code', """def managed(req_per_month):
    return 0.004 * req_per_month + 500            # per-request runtime + platform fee
def self_run(req_per_month):
    infra = 2_000 + 0.0008 * req_per_month         # servers, observability stack
    people = 0.25 * 15_000                          # a quarter of an engineer to operate it
    return infra + people
print(f'{"requests/month":>15s} {"managed":>10s} {"self-run":>10s}')
for v in [10_000, 100_000, 500_000, 1_000_000, 5_000_000]:
    print(f'{v:>15,} {managed(v):>10,.0f} {self_run(v):>10,.0f}')"""),
        ('code', """lo, hi = 0, 10_000_000
while hi - lo > 1_000:
    mid = (lo + hi) // 2
    if managed(mid) < self_run(mid): lo = mid
    else: hi = mid
print(f'lines cross near {lo:,} requests a month')"""),
        md("## 2. What the managed price includes\nBefore comparing, list what you would have to build and run yourself."),
        ('code', """INCLUDED = ['runtime and scaling', 'agent identity and credentials', 'tool gateway', 'memory service', 'tracing and evaluation', 'policy and guardrail hooks', 'compliance attestations']
for i in INCLUDED: print('-', i)"""),
        md("## Try it\n1. Double the engineer share. Where do the lines cross now?\n2. Add a one-off migration cost of 60,000 if you ever leave the managed platform. How does that change the decision?"),
    ])

if '9.4' in which:
    build(OUT + '9-4-mcp-and-a2a-messages.ipynb', [
        intro('9.4', '9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page', 'MCP and A2A messages, side by side',
              ['Exchange MCP-style JSON-RPC messages: initialize, list tools, call a tool', 'Read an A2A-style agent card and send a task to another agent', 'See which problem each protocol solves'], 12),
        md("## 1. MCP: an application talks to a tool server\nMCP uses JSON-RPC 2.0. This in-process server offers one tool. Since the 2026-07-28 revision MCP is stateless: clients start with `server/discover` and every request carries its own protocol version. (Simplified for teaching; the real spec has more fields; Chapter 12.6 uses the official SDK.)"),
        ('code', """import json
class ToolServer:
    TOOLS = [{'name': 'get_fx_rate', 'description': 'Latest FX rate for a currency pair',
              'inputSchema': {'type': 'object', 'properties': {'pair': {'type': 'string'}}, 'required': ['pair']}}]
    RATES = {'EURUSD': 1.09, 'GBPUSD': 1.27}
    def handle(self, req):
        m, p = req['method'], req.get('params', {})
        if m == 'server/discover': res = {'supportedVersions': ['2026-07-28'], 'capabilities': {'tools': {}}, 'serverInfo': {'name': 'fx-server'}}
        elif m == 'tools/list': res = {'tools': self.TOOLS}
        elif m == 'tools/call': res = {'content': [{'type': 'text', 'text': str(self.RATES.get(p['arguments']['pair'], 'unknown pair'))}]}
        else: return {'jsonrpc': '2.0', 'id': req['id'], 'error': {'code': -32601, 'message': 'Method not found'}}
        return {'jsonrpc': '2.0', 'id': req['id'], 'result': res}
server = ToolServer()
for i, (method, params) in enumerate([('server/discover', {}), ('tools/list', {}), ('tools/call', {'name': 'get_fx_rate', 'arguments': {'pair': 'EURUSD'}})], 1):
    req = {'jsonrpc': '2.0', 'id': i, 'method': method, 'params': params}
    print('->', json.dumps(req)); print('<-', json.dumps(server.handle(req))[:160], '\\n')"""),
        md("## 2. A2A: one agent delegates a task to another\nAn agent publishes an **agent card** describing its skills. A client agent reads it and sends a task; the remote agent works on it and returns status and artifacts."),
        ('code', """AGENT_CARD = {'name': 'KYC Check Agent', 'description': 'Screens a customer against sanctions lists', 'url': 'https://kyc.example/a2a',
              'skills': [{'id': 'screen_customer', 'description': 'Screen a named customer'}], 'capabilities': {'streaming': False}}
class RemoteAgent:
    def send_task(self, task):
        name = task['message']['parts'][0]['text']
        hit = name.lower() in {'ivan petrov'}
        return {'id': task['id'], 'status': {'state': 'completed'}, 'artifacts': [{'parts': [{'text': f"{name}: {'POSSIBLE MATCH, review' if hit else 'clear'}"}]}]}
print('discovered skill:', AGENT_CARD['skills'][0]['id'])
for i, name in enumerate(['Ana Silva', 'Ivan Petrov'], 1):
    task = {'id': f't-{i}', 'message': {'role': 'user', 'parts': [{'text': name}]}}
    r = RemoteAgent().send_task(task); print(r['status']['state'], '-', r['artifacts'][0]['parts'][0]['text'])"""),
        md("## 3. Which problem does each solve?"),
        ('code', """for row in [('MCP', 'agent ↔ tools and data', 'a tool server', 'tools/list, tools/call'),
            ('A2A', 'agent ↔ agent', 'another agent (opaque)', 'agent card, tasks, artifacts')]:
    print(f'{row[0]:4s} connects {row[1]:24s} other side: {row[2]:24s} key messages: {row[3]}')"""),
        md("## Try it\n1. Add a second MCP tool and list it.\n2. Make the KYC agent return `input-required` when a date of birth is missing. What would the client do?"),
    ])

if '9.5' in which:
    build(OUT + '9-5-two-axes-switching-cost.ipynb', [
        intro('9.5', '9-5-open-source-vs-managed-proprietary-frameworks-hl-trade-offs', 'Two axes and the cost of switching',
              ['Place options on two separate axes: open or proprietary code, self-run or managed', 'Estimate switching cost from how many places your code depends on one vendor', 'See how a thin adapter layer cuts that cost'], 10),
        md("## 1. Two axes, not one"),
        ('code', """OPTIONS = [('Open framework, self-hosted', 'open', 'self-run'), ('Open framework + vendor cloud layer', 'open', 'managed'),
           ('Proprietary SDK, your servers', 'proprietary', 'self-run'), ('Hyperscaler agent platform', 'proprietary', 'managed')]
for name, code, ops in OPTIONS: print(f'{name:38s} code: {code:12s} operations: {ops}')"""),
        md("## 2. Switching cost grows with vendor-specific touchpoints\nCount the places your code calls one vendor's specific abstractions."),
        ('code', """import random
r = random.Random(5)
modules = {f'module_{i:02d}': r.randint(0, 12) for i in range(20)}   # vendor-specific calls per module
touch = sum(modules.values()); hours_per_touch = 1.5
print(f'direct vendor calls: {touch}   estimated migration effort: {touch * hours_per_touch:.0f} engineer-hours')"""),
        md("## 3. Add a thin adapter\nIf every module calls your own small interface (`run_agent`, `call_tool`, `store_memory`) and only the adapter calls the vendor, switching means rewriting the adapter."),
        ('code', """adapter_methods = 6
print(f'with an adapter: {adapter_methods} vendor touchpoints, about {adapter_methods * hours_per_touch * 4:.0f} engineer-hours (adapters are fiddlier per call)')"""),
        md("## Try it\n1. What features would an adapter hide that you would miss (for example, vendor-specific tracing)?\n2. Place your current AI tools on the two axes."),
    ])

if '9.6' in which:
    build(OUT + '9-6-pick-a-starting-framework.ipynb', [
        intro('9.6', '9-6-how-to-pick-a-starting-framework-for-your-first-project', 'Four questions to a starting point',
              ['Encode the four starting questions as a small function', 'Run it on five example teams', 'See that the answer is a starting point, not a lifetime commitment'], 10),
        ('code', """def start(cloud=None, model_vendor=None, multi_agent=False, microsoft_stack=False):
    picks = []
    if cloud: picks.append({'aws': 'Amazon Bedrock AgentCore', 'azure': 'Microsoft Foundry Agent Service', 'gcp': 'Gemini Enterprise Agent Platform'}[cloud])
    if model_vendor == 'openai': picks.append('OpenAI Agents SDK')
    if microsoft_stack: picks.append('Microsoft Agent Framework')
    if multi_agent and not picks: picks.append('LangGraph or CrewAI')
    if not picks: picks.append('LangGraph (model-agnostic, explicit control)')
    return picks
TEAMS = [('Bank already all-in on AWS', dict(cloud='aws')),
         ('Insurer on Azure with .NET and Semantic Kernel', dict(cloud='azure', microsoft_stack=True)),
         ('Fintech building on OpenAI models only', dict(model_vendor='openai')),
         ('Hospital research team, no cloud commitment, three cooperating agents', dict(multi_agent=True)),
         ('Startup that wants to swap models freely', dict())]
for name, kw in TEAMS: print(f'{name:70s} -> {", ".join(start(**kw))}')"""),
        md("Two teams get two candidates: an Azure shop using Microsoft's stack could start with either the managed service or the framework (they work together). The first agent should follow the 8.10 blueprint whichever you pick."),
        md("## Try it\n1. Run the function for your own team.\n2. Which answer would change if your first project needed three agents?"),
    ])

if '9.7' in which:
    build(OUT + '9-7-landscape-table.ipynb', [
        intro('9.7', '9-7-landscape-comparison-table', 'A filterable landscape table',
              ['Load the Phase 9 landscape into a table', 'Filter by family, governance and whether you run it', 'Save your own annotated copy'], 8),
        ('code', """import pandas as pd
rows = [('LangGraph', 'framework', 'LangChain', 'you (optional managed layer)', 'explicit graph'),
        ('CrewAI', 'framework', 'CrewAI Inc.', 'you (optional managed layer)', 'role-based crews'),
        ('Microsoft Agent Framework', 'framework', 'Microsoft', 'you', 'agents + graph workflows'),
        ('OpenAI Agents SDK', 'framework', 'OpenAI', 'you', 'few primitives, handoffs'),
        ('Amazon Bedrock AgentCore', 'platform', 'AWS', 'vendor', 'managed runtime and services'),
        ('Microsoft Foundry Agent Service', 'platform', 'Microsoft', 'vendor', 'managed agents on Azure'),
        ('Gemini Enterprise Agent Platform', 'platform', 'Google Cloud', 'vendor', 'managed agents on Google Cloud'),
        ('Model Context Protocol', 'protocol', 'Agentic AI Foundation', 'n/a (specification)', 'agent ↔ tools'),
        ('Agent2Agent', 'protocol', 'Agentic AI Foundation', 'n/a (specification)', 'agent ↔ agent')]
df = pd.DataFrame(rows, columns=['name', 'family', 'governed by', 'who runs it', 'core idea'])
df"""),
        ('code', "df[df['family'] == 'framework'][['name', 'core idea']]"),
        ('code', "df[df['who runs it'] == 'vendor'][['name', 'governed by']]"),
        ('code', "df.to_csv('my_landscape.csv', index=False); print('saved my_landscape.csv: add your own notes column and status dates')"),
        md("## Try it\nAdd a column `checked on` with today's date and the status you verified. This landscape changes every few months."),
    ])

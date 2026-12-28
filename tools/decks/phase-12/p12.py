"""Phase 12 deck — framework selection (M00–M02)."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    for i, (t, c) in enumerate([('Maturity', 'blue'), ('Ecosystem', 'teal'), ('Cost', 'gray'), ('Regulation', 'purple')]):
        y = 20 + i * 72
        g.append(box(20, y, 180, 52, c, [(t, 'tb')]))
        g.append(arrow(200, y + 26, 330, 160, c))
    g.append(box(330, 120, 180, 80, 'amber', [('Weighted', 'tb'), ('scorecard', 'tb')]))
    g.append(arrow(510, 160, 600, 160, 'amber'))
    g.append(box(600, 120, 200, 80, 'green', [('Decision record', 'tb'), ('re-run when facts change', 'ts')]))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01', 'Selecting a Framework', 'lenses, scorecard', 'amber'), ('M02', 'LangGraph', 'state, checkpoints', 'teal'),
            ('M03', 'CrewAI', 'crews and flows', 'teal'), ('M04', 'Agent Framework', 'workflows, middleware', 'teal'),
            ('M05', 'Agents SDK', 'handoffs, guardrails', 'teal'), ('M06', 'MCP', 'stateless 2026-07-28', 'purple'),
            ('M07', 'A2A', 'cards, tasks', 'purple'), ('M08', 'Ecosystem', 'tracing, durability', 'blue'),
            ('M09', 'Matrix', 'filter, score, prove', 'blue'), ('M10', 'Wrap-up', 'mini project', 'gray'),
            ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=4, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Signals, evidence'], 'blue'), ('TEAL', 'Process', ['Ecosystems, operations'], 'teal'),
        ('AMBER', 'Model / output', ['Scores, decisions'], 'amber'), ('PURPLE', 'Risk / decision', ['Regulation, lock-in'], 'purple'),
        ('GRAY', 'Cost', ['Money, effort'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('A SNAPSHOT', 'Release facts and project statistics reflect September 2026. Re-check before deciding; costs are illustrative.', 'gray'))


def m1_lenses():
    return t_matrix([('What to check', 'teal')], [
        ('Maturity', ['Release history, stars, commits, predecessor status']), ('Ecosystem and governance', ['Integrations, roadmap control, MCP and A2A support']),
        ('Total cost of ownership', ['Engineering ramp and maintenance vs fees that grow']), ('Regulated needs', ['Isolation, BAAs, residency, audit, model-risk files'])],
        first_w=220, banner=('BEYOND CAPABILITY', '9.6 gives a starting point; 11.7 verifies capability; these lenses make the decision defensible.', 'amber'))


def m1_maturity():
    return t_matrix([('Stars', 'gray'), ('Milestone', 'blue')], [
        ('LangGraph', ['38.1k', 'Continuous releases']), ('CrewAI', ['58.9k', 'Continuous releases']),
        ('Microsoft Agent Framework', ['12.6k', 'RC Feb → 1.0 GA Apr 2026']), ('OpenAI Agents SDK', ['28.6k', 'GA; major update Apr 2026'])],
        first_w=220, banner=('READ SIGNALS, NOT HYPE', 'AutoGen and Semantic Kernel moved to maintenance when Agent Framework reached 1.0. September 2026 figures.', 'blue'))


def m1_tco():
    return t_matrix([('Year 1', 'gray'), ('Year 2', 'gray'), ('Year 3', 'gray'), ('Total', 'amber')], [
        ('Self-host', ['80,500', '50,000', '50,000', '180,500']), ('Managed (+35%/yr usage)', ['60,000', '81,000', '109,350', '250,350'])],
        first_w=200, banner=('LOCK-IN IS NOT UNIFORM', 'Orchestration logic is costliest to leave; observability cheapest to swap. Hybrid: self-host orchestration, buy observability. Illustrative.', 'gray'))


def m1_score():
    g = [T(10, 22, 'SAME SCORES, DIFFERENT WEIGHTS · 12.1 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 56, 'Healthcare payer on Azure, PHI, multi-agent', 'tb'))
    sv, y = bars(10, 66, 230, 430, [('Agent Framework', 4.7, 'green', '4.70'), ('LangGraph', 4.1, 'teal', '4.10'), ('CrewAI', 4.0, 'teal', '4.00'), ('Agents SDK', 2.5, 'gray', '2.50')], 5, bar_h=22, gap=8)
    g.append(sv)
    g.append(T(10, y + 16, 'Cloud-neutral fintech, one agent, speed first', 'tb'))
    sv, y = bars(10, y + 26, 230, 430, [('CrewAI', 4.7, 'green', '4.70'), ('LangGraph', 3.8, 'teal', '3.80'), ('Agent Framework', 3.8, 'teal', '3.80'), ('Agents SDK', 3.8, 'teal', '3.80')], 5, bar_h=22, gap=8)
    g.append(sv)
    return svg(''.join(g))


# M02 LangGraph
def m2_blocks():
    return t_matrix([('What it is', 'teal')], [
        ('State + reducer', ['Typed dict; reducers combine updates (append, merge)']), ('Nodes', ['Functions or LLM calls returning updates']),
        ('Conditional edges', ['A function picks the next node']), ('Checkpointer', ['Saves state per thread_id after each step']),
        ('interrupt / Command', ['Pause for a person; resume the same thread'])],
        first_w=190, banner=('A DURABLE AGENT RUNTIME', 'LangGraph and LangChain reached 1.0 in October 2025; LangChain’s create_agent adds middleware on top.', 'teal'))


def m2_run():
    return t_flow([('Claim C-88', '7,500', 'blue'), ('assess', 'node', 'teal'), ('approval', 'interrupt()', 'purple'), ('Checkpoint', 'thread C-88', 'gray'), ('pay', 'after resume', 'green')],
                  details=[['Typed state'], ['> 5,000 →', 'approval'], ['Question to', 'the caller'], ['5 checkpoints', 'kept'], ['Command', '(resume="yes")']],
                  banner=('PAUSE, SAVE, RESUME', 'The 800 claim ran straight through; the 7,500 claim paused, then resumed and paid. 12.2 notebook, real LangGraph.', 'teal'))


def m2_durable():
    return t_compare([
        dict(t='Checkpoints', s='durable data', c='teal', items=['✓ State per step', '✓ Time travel, HITL', '✗ Process can still die'], foot=('GIVES', 'resumable state')),
        dict(t='Durable execution', s='durable process', c='purple', items=['✓ Retries and resumes the run', '→ e.g. Temporal’s LangGraph plugin', '⚠ Extra infrastructure'], foot=('ADD WHEN', 'runs must finish'))])


# M03 CrewAI
def m3_two():
    return t_compare([
        dict(t='Crew', s='a team of roles', c='teal', items=['→ role, goal, backstory', '→ tasks with expected outputs', '→ sequential or hierarchical'], foot=('FOR', 'research, drafting')),
        dict(t='Flow', s='deterministic control', c='amber', items=['→ @start, @listen, @router', '→ typed state, HITL', '✓ crews run inside steps'], foot=('FOR', 'routing, approvals'))],
        banner=('FLOWS AND CREWS', 'CrewAI presents Flows for control with Crews inside steps as its production architecture.', 'teal'))


def m3_crew():
    return t_matrix([('Output', 'green')], [
        ('Sanctions Screener', ['No sanctions match (EU, UN, OFAC)']), ('Credit Analyst', ['Revenue 12.4m, leverage 2.1x: within appetite']),
        ('Onboarding Lead', ['Recommend approval; analyst to sign off'])],
        first_w=200, banner=('A CREW WITH SHARED CONTEXT', 'The lead’s task received both earlier outputs. Real CrewAI with a scripted stand-in LLM. 12.3 notebook.', 'teal'))


def m3_flow():
    return t_matrix([('Route', 'purple'), ('Result', 'green')], [
        ('Hotel double charge, 120', ['small', 'Automatic refund']), ('“I did not make this purchase”, 900', ['fraud', 'Card blocked']),
        ('Invoice dispute, 2,400', ['review', 'Sent to an analyst'])],
        first_w=260, banner=('A FLOW THAT ROUTES', 'A router returns a label; only that listener runs. Predictable and testable. 12.3 notebook.', 'amber'))


# M04 Agent Framework
def m4_parts():
    return t_matrix([('What it gives you', 'teal')], [
        ('Agents', ['Model-driven, many providers']), ('Workflows', ['Graph engine: conditions, fan-out, checkpoints, HITL']),
        ('Middleware', ['Safety, logging, policy around every call']), ('Patterns', ['Sequential, concurrent, handoff, group chat, Magentic-One']),
        ('YAML, MCP, A2A', ['Declarative definitions; tools and agents across runtimes'])],
        first_w=170, banner=('ONE SDK FOR .NET AND PYTHON', '1.0 on 3 April 2026; successor to AutoGen and Semantic Kernel, which moved to maintenance.', 'teal'))


def m4_wf():
    return t_matrix([('Path', 'gray'), ('Output', 'green')], [
        ('C-1: 800, documents complete', ['intake → assess → pay', 'pay 800']), ('C-2: 7,500, documents complete', ['intake → assess → approval', 'needs approval']),
        ('C-3: 300, photo missing', ['intake → request_docs', 'request photo'])],
        first_w=230, banner=('A REAL WORKFLOW, 11 CHECKPOINTS', 'Executors and conditional edges with checkpoint storage. 12.4 notebook.', 'teal'))


def m4_choose():
    return t_cards([
        ('WORKFLOW', 'Named steps', ['Use workflows'], 'teal'), ('AGENT', 'Reasoning inside a step', ['Use an agent executor'], 'amber'),
        ('MIDDLEWARE', 'Cross-cutting policy', ['Safety, PII, logs'], 'purple'), ('MIGRATE', 'AutoGen or SK today', ['Plan a move; re-run evals'], 'gray')], cols=2)


# M05 Agents SDK
def m5_prims():
    return t_matrix([('Does', 'teal')], [
        ('Agent', ['Instructions, model, tools, handoffs, guardrails']), ('Handoff / agent-as-tool', ['Transfer the conversation, or call and return']),
        ('Guardrails', ['Input, output and tool checks with tripwires']), ('Sessions', ['History between runs']), ('Tracing', ['Every model call, tool and handoff'])],
        first_w=200, banner=('ASSISTANTS API SUNSET 26 AUGUST 2026', 'The Responses API replaced it. April 2026 added a model-native harness and sandbox agents.', 'teal'))


def m5_run():
    return t_matrix([('Answered by', 'gray'), ('Result', 'green')], [
        ('“Status of P-1001?”', ['Front desk', 'Settled, 120.00 via get_payment']), ('“I want a refund”', ['Refunds (handoff)', 'Which payment?']),
        ('“My card is 4111…”', ['nobody', '✓ Blocked by input guardrail'])],
        first_w=200, banner=('REAL SDK, SCRIPTED MODEL', 'A session stored 6 items across two runs. 12.5 notebook.', 'teal'))


def m5_when():
    return t_compare([
        dict(t='Responses API', s='single calls', c='blue', items=['✓ Hosted tools', '→ You run the loop', '→ Short-lived tasks'], foot=('USE', 'simple apps')),
        dict(t='Agents SDK', s='managed loop', c='teal', items=['✓ Handoffs, guardrails', '✓ Sessions, tracing', '⚠ Configure tracing for data rules'], foot=('USE', 'multi-step agents'))])


# M06 MCP
def m6_prims():
    return t_matrix([('Controlled by', 'gray'), ('Key control', 'purple')], [
        ('Tools', ['The model', 'Scopes, validation, approval']), ('Resources', ['The application', 'Per-user filtering']), ('Prompts', ['The user', 'Template review'])],
        first_w=150, banner=('HOST · CLIENT · SERVER', 'One server exposes a system once; any MCP-capable agent can use it.', 'purple'))


def m6_rev():
    return t_cards([
        ('STATELESS', 'No protocol sessions', ['Each request carries version and capabilities'], 'purple'),
        ('DISCOVER', 'server/discover', ['Required; clear version errors'], 'teal'),
        ('MRTR', 'Multi round-trip', ['Input needed mid-call'], 'blue'),
        ('POLICY', 'Deprecation policy', ['≥ 12 months; HTTP+SSE deprecated'], 'gray')], cols=2,
        banner=('THE 2026-07-28 REVISION', 'Servers now scale behind ordinary load balancers. Python SDK v2 renamed FastMCP to MCPServer.', 'purple'))


def m6_run():
    return t_matrix([('Result', 'green')], [
        ('list tools', ['get_fx_rate {pair: string}']), ('get_fx_rate(EURUSD)', ['1.09']), ('get_fx_rate(XXXYYY)', ['Error result: use EURUSD or GBPUSD']),
        ('read policy://fx-limits', ['Max 1,000,000 per trade'])],
        first_w=220, banner=('OFFICIAL SDK, PROTOCOL 2026-07-28', 'Errors come back as results the model can act on. 12.6 notebook.', 'teal'))


# M07 A2A
def m7_four():
    return t_cards([
        ('CARD', 'Agent card', ['/.well-known/agent-card.json; signable'], 'purple'), ('TASK', 'Task', ['ID and state'], 'teal'),
        ('MESSAGE', 'Message', ['Parts: text, files, data'], 'blue'), ('ARTIFACT', 'Artifact', ['The output'], 'amber')], cols=2,
        banner=('A2A v1.0 (MARCH 2026)', 'JSON-RPC, gRPC and HTTP+JSON bindings; signed cards. Joined the Agentic AI Foundation in August 2026.', 'purple'))


def m7_states():
    return t_flow([('submitted', None, 'blue'), ('working', 'stream updates', 'teal'), ('input-required', 'ask the client', 'amber'), ('working', 'continue', 'teal'), ('completed', 'artifact', 'green')],
                  details=[['Task created'], ['SSE or poll'], ['Date of birth', 'needed'], ['Same task ID'], ['Or failed,', 'canceled, rejected']],
                  banner=('A TASK LIFECYCLE', 'Results arrive by polling, streaming or push notifications to a webhook.', 'purple'))


def m7_run():
    return t_matrix([('Result', 'green')], [
        ('Verify published card', ['✓ verified']), ('Verify card with changed URL', ['✗ not verified']),
        ('Screen Ana Silva + date of birth', ['completed: clear']), ('Screen Ivan Petrov + date of birth', ['completed: possible match, review'])],
        first_w=250, banner=('MCP INSIDE, A2A ACROSS', 'The client never sees the KYC agent’s lists or tools. 12.7 notebook.', 'purple'))


# M08 Ecosystem
def m8_layers():
    return t_matrix([('Examples', 'gray')], [
        ('Retrieval', ['Vector databases and search (6.3)']), ('Durable execution', ['Workflow engines such as Temporal']),
        ('Gateways', ['Model and MCP gateways']), ('Observability', ['OpenTelemetry → Langfuse, Phoenix, Datadog, LangSmith']), ('Evaluation', ['Chapter 18.1'])],
        first_w=190, banner=('AROUND THE FRAMEWORK', 'A production agent needs every layer, not just an SDK.', 'blue'))


def m8_trace():
    g = [T(10, 22, 'ONE AGENT RUN AS SPANS (ms) · REAL OPENTELEMETRY SDK · 12.8 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 260, 400, [('chat plan', 120, 'teal', '120 · 2,400 in / 180 out'), ('execute_tool get_policy', 50, 'teal', '50'),
                                     ('execute_tool get_claim_history', 400, 'red', '400 · ERROR'), ('execute_tool (retry)', 80, 'teal', '80'), ('chat answer', 150, 'teal', '150 · 3,100 in / 260 out')], 400, bar_h=26, gap=10)
    g.append(sv)
    g.append(banner('THE TRACE FINDS THE PROBLEM', 'Slowest step: the failed tool call. Tokens 5,500 in / 440 out.', 'blue', y=y + 10, h=70))
    return svg(''.join(g))


def m8_otel():
    return t_cards([
        ('STANDARD', 'GenAI conventions', ['gen_ai.* names; development status'], 'blue'), ('MOVED', 'Own repository', ['June 2026, semconv v1.42.0'], 'gray'),
        ('MARKET', 'Consolidating', ['e.g. ClickHouse acquired Langfuse'], 'amber'), ('PRIVACY', 'Redact content', ['Prompts may hold personal data'], 'purple')], cols=2,
        banner=('INSTRUMENT ONCE, CHOOSE A BACKEND', 'OTLP export keeps you free to change vendors.', 'blue'))


# M09 Matrix
def m9_matrix():
    return t_matrix([('Control flow', 'teal'), ('Approval', 'purple'), ('MCP / A2A', 'blue')], [
        ('LangGraph', ['Explicit graph', 'interrupt + Command', 'adapters / integrations']), ('CrewAI', ['Crews + Flows', 'HITL in Flows', 'yes / optional']),
        ('Agent Framework', ['Workflows + agents', 'Request/response', 'yes / yes']), ('Agents SDK', ['Loop + handoffs', 'Tool approvals', 'yes / not built in'])],
        first_w=150, banner=('ALL MIT, ALL FAST-MOVING', 'December 2026. Date every copy and re-check before deciding.', 'blue'))


def m9_method():
    return t_flow([('Matrix', 'dated facts', 'blue'), ('Filter', 'must-haves', 'purple'), ('Score', '12.1 weights', 'amber'), ('Prototype', 'with evals', 'teal'), ('Record', 'review date', 'green')],
                  details=[['12.9'], ['Durability,', 'MCP, .NET'], ['Your team’s', 'weights'], ['One real', 'process'], ['Twice a', 'year']],
                  banner=('FILTER, SCORE, PROVE', 'The matrix narrows; the scorecard ranks; the prototype decides.', 'blue'))


def m9_cells():
    return t_cards([
        ('LG', 'LangGraph', ['Durable state, explicit paths'], 'teal'), ('CR', 'CrewAI', ['Fast teams of roles; Flows for control'], 'teal'),
        ('MAF', 'Agent Framework', ['Microsoft stack, middleware'], 'teal'), ('SDK', 'Agents SDK', ['Few primitives, quick start'], 'teal')], cols=2)


# M10 Wrap-up
def m10_recap():
    return t_cards([
        ('12.1', 'Defensible choice', 'Four lenses, weights', 'amber'), ('12.2', 'LangGraph', 'Checkpoint, interrupt', 'teal'),
        ('12.3', 'CrewAI', 'Flows + crews', 'teal'), ('12.4', 'Agent Framework', 'Workflows, middleware', 'teal'),
        ('12.5', 'Agents SDK', 'Handoffs, guardrails', 'teal'), ('12.6', 'MCP', 'Stateless, governed', 'purple'),
        ('12.7', 'A2A', 'Cards, tasks', 'purple'), ('12.8', 'Ecosystem', 'OTel traces', 'blue'), ('12.9', 'Matrix', 'Filter, score, prove', 'blue')], cols=5, cls='ts')


def m10_project():
    return t_flow([('1 · Filter', 'the matrix', 'blue'), ('2 · Score', 'two options', 'amber'), ('3 · Build', 'one process twice', 'teal'), ('4 · Connect', 'MCP + traces', 'purple'), ('5 · Record', 'with evidence', 'green')],
                  details=[['Must-haves'], ['12.1 weights'], ['Adapt 12.2–12.5', 'notebooks'], ['One MCP server,', 'OTel spans'], ['Decision +', 'review date']],
                  banner=('MINI PROJECT · ABOUT 6 HOURS', 'Build the same approval process in two frameworks, connect one MCP server, trace both, and record which you would choose and why.', 'amber'))


def m10_next():
    return t_cards([
        ('PRACTICE', 'Run the nine notebooks', ['Real libraries, no keys needed'], 'teal'),
        ('NEXT', '18.0 Foundation to Production', ['The whole journey, then Evals and the FDE role'], 'amber'),
        ('REFERENCE', 'Go deeper sections', ['Sources and full detail per chapter'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Build with the main agent frameworks, connect tools and agents with MCP and A2A, trace them, and defend your choice.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 12 goes from choosing a framework to building with LangGraph, CrewAI, Agent Framework and the Agents SDK, and connecting agents with MCP and A2A."),
        S(title='Phase 12 Map: 11 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="Notebooks run the real libraries, with a scripted model where a key would be needed."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'A <b>snapshot</b>: December 2026', 'Costs <b>illustrative</b>', '<b>Re-check</b> facts'], notes="These projects release often; date what you record."),
    ]),
    mod(1, 'Selecting a Framework', 'amber', 'Select', 'How do you choose a framework you can defend in review?',
        tp(1, [('Four lenses', 'beyond capability', 'teal'), ('Maturity', 'signals', 'blue'), ('Cost', 'three years', 'gray'), ('Scorecard', 'weights matter', 'amber')]),
        ['Read <b>maturity</b> signals', 'Estimate <b>TCO</b>', 'Add <b>regulated</b> needs', 'Document <b>weights</b>'], "A framework choice lasts years; make it explainable.",
        [S(title='Four Lenses', svg=m1_lenses, acc='teal', bullets=['<b>Maturity</b>', '<b>Ecosystem</b>', '<b>Cost</b>', '<b>Regulation</b>'], notes="Regulated buyers often find isolation and BAAs decisive."),
         S(title='Maturity Signals', svg=m1_maturity, acc='blue', bullets=['<b>Releases</b>', '<b>Stars</b>, commits', '<b>Predecessors</b>', '<b>Re-check</b>'], notes="September 2026 figures from each project's repository."),
         S(title='Three-Year Cost', svg=m1_tco, acc='gray', bullets=['Self-host: <b>180k</b>', 'Managed: <b>250k</b>', 'Usage <b>grows</b>', '<b>Hybrid</b> option'], notes="Illustrative, from a vendor-neutral analysis."),
         S(title='Same Scores, Different Weights', svg=m1_score, acc='amber', bullets=['Payer: <b>Agent Framework</b>', 'Fintech: <b>CrewAI</b>', 'Weights <b>decide</b>', '<b>Document</b> them'], notes="From the 12.1 notebook.")],
        [('Choosing by stars', 'Fails later review', 'All four lenses'), ('Hidden weights', 'Unexplainable decision', 'Write weights down'),
         ('Ignoring fee growth', 'Pricing cliff', 'Model 3× usage'), ('Uncited scores', 'Opinion as evidence', 'Cite every score'),
         ('One-off decision', 'Stale choice', 'Review date, re-run')],
        ['<b>Four</b> lenses', '<b>Weights</b>', '<b>Evidence</b>', '<b>Re-run</b>'], "Ask: what weights would your risk team set?"),
    mod(2, 'LangGraph', 'teal', 'LangGraph', 'How does LangGraph make agents durable and reviewable?',
        tp(2, [('Building blocks', 'state to interrupt', 'teal'), ('A paused claim', 'resume later', 'teal'), ('Durability', 'checkpoints vs execution', 'purple')]),
        ['Model <b>state</b> and <b>reducers</b>', 'Use <b>conditional edges</b>', '<b>Interrupt</b> and resume', 'Know checkpoint <b>limits</b>'], "LangGraph makes paths, pauses and resumption explicit.",
        [S(title='The Building Blocks', svg=m2_blocks, acc='teal', bullets=['<b>State</b>, reducers', '<b>Nodes</b>, edges', '<b>Checkpointer</b>', '<b>Interrupt</b>'], notes="Later 1.x releases added node timeouts and error handlers."),
         S(title='Pause, Save, Resume', svg=m2_run, acc='teal', bullets=['<b>assess</b>', '<b>interrupt</b>', '<b>5</b> checkpoints', '<b>Command</b> resume'], notes="From the 12.2 notebook with the real library."),
         S(title='Checkpoints vs Durable Execution', svg=m2_durable, acc='purple', bullets=['Data is <b>saved</b>', 'Process can <b>die</b>', 'Add an <b>engine</b>', 'For <b>critical</b> runs'], notes="Temporal shipped a LangGraph integration in July 2026.")],
        [('In-memory checkpointer in prod', 'Lost paused cases', 'Database-backed saver'), ('No reducers on lists', 'Lost updates', 'Declare reducers'),
         ('Checkpoints = durability', 'Stuck runs after crashes', 'Durable execution or resume job'), ('Unversioned graphs', 'Resume breaks', 'Version graph code'),
         ('Unencrypted checkpoints', 'Data exposure', 'Encrypt; set retention')],
        ['<b>State</b> + reducers', '<b>Checkpoint</b>', '<b>Interrupt</b>', '<b>Durable</b> execution'], "Ask: where would your process need an interrupt?"),
    mod(3, 'CrewAI', 'teal', 'CrewAI', 'When do you use a Crew, a Flow, or both?',
        tp(3, [('Crews and Flows', 'two building blocks', 'teal'), ('A crew', 'shared context', 'teal'), ('A flow', 'deterministic routing', 'amber')]),
        ['Define <b>roles</b> and <b>tasks</b>', 'Pass <b>context</b>', 'Build a <b>Flow</b>', 'Combine <b>both</b>'], "Autonomy where it helps, control where it matters.",
        [S(title='Crews and Flows', svg=m3_two, acc='teal', bullets=['<b>Crew</b>: roles', '<b>Flow</b>: control', 'Crew <b>inside</b> Flow', 'HITL in <b>Flows</b>'], notes="Flows in Studio rolled out in July 2026."),
         S(title='A Crew with Shared Context', svg=m3_crew, acc='teal', bullets=['<b>Screener</b>', '<b>Analyst</b>', '<b>Lead</b> uses both', 'Scripted <b>LLM</b>'], notes="From the 12.3 notebook."),
         S(title='A Flow That Routes', svg=m3_flow, acc='amber', bullets=['<b>@start</b>', '<b>@router</b>', '<b>@listen</b>', '<b>Testable</b>'], notes="Routing in code, not in a backstory.")],
        [('Crews for deterministic steps', 'Unpredictable routing', 'Flows for control'), ('Vague expected outputs', 'Unusable prose', 'Schemas or formats'),
         ('Hierarchical by default', 'Cost and drift', 'Start sequential'), ('Approvals in backstories', 'Skipped controls', 'Flow steps for approvals'),
         ('Unpinned versions', 'Surprise changes', 'Pin and test upgrades')],
        ['<b>Flows</b> control', '<b>Crews</b> collaborate', '<b>Schemas</b>', '<b>Pin</b> versions'], "Ask: which of your steps need autonomy?"),
    mod(4, 'Agent Framework', 'teal', 'Agent Fwk', 'How does Microsoft Agent Framework combine agents and workflows?',
        tp(4, [('Main parts', 'agents to A2A', 'teal'), ('A workflow', 'three claims', 'teal'), ('Choosing', 'workflow or agent', 'amber')]),
        ['Know the <b>lineage</b>', 'Build a <b>workflow</b>', 'Use <b>middleware</b>', 'Pick a <b>pattern</b>'], "One supported SDK for Microsoft-standardized organizations.",
        [S(title='The Main Parts', svg=m4_parts, acc='teal', bullets=['<b>Agents</b>', '<b>Workflows</b>', '<b>Middleware</b>', '<b>MCP</b>, A2A'], notes="Agent Harness and hosted agents followed later in 2026."),
         S(title='A Checkpointed Workflow', svg=m4_wf, acc='teal', bullets=['<b>Executors</b>', '<b>Conditions</b>', '<b>3</b> paths', '<b>11</b> checkpoints'], notes="From the 12.4 notebook with the real library."),
         S(title='Workflow or Agent?', svg=m4_choose, acc='amber', bullets=['Named steps → <b>workflow</b>', 'Reasoning → <b>agent</b>', 'Policy → <b>middleware</b>', 'Legacy → <b>migrate</b>'], notes="This is 10.4's scaffold and islands, built in.")],
        [('New work on AutoGen/SK', 'Maintenance-mode base', 'Start on Agent Framework'), ('Agents for known processes', 'Unpredictable paths', 'Workflows'),
         ('Policy in prompts', 'Talked around', 'Middleware'), ('Untested middleware', 'Silent blocks or leaks', 'Test like code'),
         ('Migrate without evals', 'Changed behavior', 'Re-run evaluations')],
        ['<b>Workflows</b>', '<b>Agents</b> inside', '<b>Middleware</b>', '<b>Migrate</b> carefully'], "Ask: which of your agents are really workflows?"),
    mod(5, 'Agents SDK', 'teal', 'Agents SDK', 'How do you build with the OpenAI Agents SDK after the Assistants API?',
        tp(5, [('Primitives', 'agents to tracing', 'teal'), ('A run', 'tool, handoff, guardrail', 'teal'), ('When to use', 'SDK or Responses', 'blue')]),
        ['Know the <b>sunset</b>', 'Use <b>handoffs</b>', 'Add <b>guardrails</b>', 'Keep <b>sessions</b>'], "Few primitives, quick start, controls included.",
        [S(title='The Primitives', svg=m5_prims, acc='teal', bullets=['<b>Agents</b>', '<b>Handoffs</b>', '<b>Guardrails</b>', '<b>Sessions</b>, tracing'], notes="Assistants API sunset on 26 August 2026."),
         S(title='One Run, Three Outcomes', svg=m5_run, acc='teal', bullets=['<b>Tool</b> call', '<b>Handoff</b>', '<b>Blocked</b> input', '<b>6</b> session items'], notes="From the 12.5 notebook with the real SDK."),
         S(title='SDK or Responses API?', svg=m5_when, acc='blue', bullets=['Single calls: <b>Responses</b>', 'Loops: <b>SDK</b>', '<b>Hosted</b> tools', 'Trace <b>policy</b>'], notes="The April 2026 update added sandbox agents.")],
        [('Retired APIs', 'Broken integrations', 'Migrate to Responses or SDK'), ('Handoff where a tool fits', 'Lost context', 'agents-as-tools'),
         ('Tracing sensitive data', 'PII in traces', 'Configure or disable'), ('No output guardrail', 'Unsafe answers', 'Add output checks'),
         ('No max turns', 'Runaway loops', 'Set turn limits')],
        ['<b>Responses</b> API', '<b>Handoffs</b>', '<b>Guardrails</b>', '<b>Sessions</b>'], "Ask: does any of your code still assume Assistants threads?"),
    mod(6, 'MCP', 'purple', 'MCP', 'How do you build and govern MCP servers?',
        tp(6, [('Primitives', 'tools, resources, prompts', 'purple'), ('2026-07-28', 'what changed', 'purple'), ('A server', 'official SDK', 'teal')]),
        ['Know the <b>roles</b>', 'Use the <b>primitives</b>', 'Know <b>2026-07-28</b>', '<b>Govern</b> servers'], "MCP is the standard way to reach enterprise systems.",
        [S(title='Primitives and Controls', svg=m6_prims, acc='purple', bullets=['<b>Tools</b>', '<b>Resources</b>', '<b>Prompts</b>', 'Scopes and <b>filters</b>'], notes="Clients can offer elicitation and sampling."),
         S(title='The 2026-07-28 Revision', svg=m6_rev, acc='purple', bullets=['<b>Stateless</b>', '<b>server/discover</b>', '<b>MRTR</b>', '<b>Deprecation</b> policy'], notes="Next revisions target March and September each year."),
         S(title='A Real Server and Client', svg=m6_run, acc='teal', bullets=['<b>List</b>', '<b>Call</b>', '<b>Error</b> result', '<b>Resource</b>'], notes="From the 12.6 notebook.")],
        [('Do-everything tools', 'Over-broad reach', 'Narrow, scoped tools'), ('Unvetted servers', 'Injection, leaks', 'Allow-list and review'),
         ('Deprecated transports', 'Breakage', 'Streamable HTTP'), ('Token pass-through', 'Privilege escalation', 'Exchange or scope tokens'),
         ('Unlogged calls', 'No audit', 'Gateway logs')],
        ['<b>Narrow</b> tools', '<b>Allow-list</b>', '<b>OAuth</b>', '<b>Log</b>'], "Ask: which system would you expose first?"),
    mod(7, 'A2A', 'purple', 'A2A', 'How do agents from different teams and firms work together?',
        tp(7, [('Four elements', 'card to artifact', 'purple'), ('Task states', 'lifecycle', 'purple'), ('A run', 'signed card', 'green')]),
        ['Publish an <b>agent card</b>', 'Follow <b>task states</b>', 'Choose <b>delivery</b>', 'Combine with <b>MCP</b>'], "A2A carries work across organizational lines, keeping internals private.",
        [S(title='Four Elements', svg=m7_four, acc='purple', bullets=['<b>Card</b>', '<b>Task</b>', '<b>Message</b>', '<b>Artifact</b>'], notes="IBM's ACP merged into A2A in August 2025."),
         S(title='A Task Lifecycle', svg=m7_states, acc='purple', bullets=['<b>submitted</b>', '<b>input-required</b>', '<b>completed</b>', 'Stream or <b>push</b>'], notes="Subscribing to a finished task returns an error."),
         S(title='A Signed Card in Action', svg=m7_run, acc='purple', bullets=['<b>Verified</b>', '<b>Tampered</b> fails', '<b>Clear</b>', '<b>Review</b>'], notes="From the 12.7 notebook.")],
        [('Unsigned cards', 'Spoofed endpoints', 'Verify signatures'), ('Blocking on long tasks', 'Timeouts, duplicates', 'Stream or push'),
         ('A2A for simple lookups', 'Needless agents', 'MCP for tools'), ('Unvalidated webhooks', 'Forged updates', 'Authenticate callbacks'),
         ('Trusting artifacts', 'Injected content', 'Treat as untrusted')],
        ['<b>Verify</b> cards', '<b>Stream</b> or push', '<b>MCP</b> inside', '<b>Untrusted</b> artifacts'], "Ask: which partner agents would you connect?"),
    mod(8, 'Ecosystem', 'blue', 'Ecosystem', 'What surrounds a framework in production?',
        tp(8, [('Layers', 'retrieval to evaluation', 'blue'), ('A trace', 'one run', 'blue'), ('OpenTelemetry', 'standard and market', 'gray')]),
        ['Map the <b>layers</b>', 'Add <b>durable execution</b>', 'Trace with <b>OTel</b>', 'Avoid <b>lock-in</b>'], "Most agent incidents are found and fixed through traces.",
        [S(title='The Layers', svg=m8_layers, acc='blue', bullets=['<b>Retrieval</b>', '<b>Durability</b>', '<b>Gateways</b>', '<b>Observability</b>'], notes="Evaluation is Chapter 18.1."),
         S(title='One Run as Spans', svg=m8_trace, acc='blue', bullets=['<b>Model</b> spans', '<b>Tool</b> spans', '<b>Error</b> + retry', '<b>Tokens</b>'], notes="From the 12.8 notebook with the real OTel SDK."),
         S(title='Instrument Once', svg=m8_otel, acc='gray', bullets=['<b>gen_ai.*</b>', '<b>Development</b> status', 'Market <b>consolidating</b>', '<b>Redact</b>'], notes="Pin a convention version when you upgrade.")],
        [('Vendor-only instrumentation', 'Re-instrument on change', 'OpenTelemetry'), ('Full prompts in traces', 'Data exposure', 'Redact or sample'),
         ('No durable execution', 'Stuck critical runs', 'Workflow engine'), ('No gateway', 'Scattered keys and logs', 'Model and MCP gateways'),
         ('Traces without evals', 'Speed without quality', 'Add evaluation (18.1)')],
        ['<b>OTel</b> once', '<b>Redact</b>', '<b>Durable</b> runs', '<b>Gateways</b>'], "Ask: could you find last week's slowest tool call?"),
    mod(9, 'Matrix', 'blue', 'Matrix', 'How do you turn Phase 12 into a decision?',
        tp(9, [('The matrix', 'December 2026', 'blue'), ('Method', 'filter, score, prove', 'amber'), ('Strengths', 'one line each', 'teal')]),
        ['Read the <b>matrix</b>', '<b>Filter</b> on must-haves', '<b>Score</b> with 12.1', '<b>Prove</b> with evals'], "One dated page an architecture board can trust.",
        [S(title='The Matrix', svg=m9_matrix, acc='blue', bullets=['<b>Control</b> flow', '<b>Approval</b>', '<b>MCP</b> / A2A', '<b>MIT</b> all'], notes="From the 12.9 notebook."),
         S(title='Filter, Score, Prove', svg=m9_method, acc='amber', bullets=['<b>Filter</b>', '<b>Score</b>', '<b>Prototype</b>', '<b>Record</b>'], notes="Revisit twice a year."),
         S(title='One Line Each', svg=m9_cells, acc='teal', bullets=['<b>LangGraph</b>', '<b>CrewAI</b>', '<b>Agent Framework</b>', '<b>Agents SDK</b>'], notes="Strengths, not rankings.")],
        [('Matrix as ranking', 'Most features wins', 'Filter then score'), ('Undated copies', 'Stale facts', 'checked_on per row'),
         ('No prototype', 'Production surprises', 'Prove on one process'), ('Copying filters', 'Wrong must-haves', 'Your own requirements'),
         ('No review date', 'Decision rots', 'Twice-yearly review')],
        ['<b>Filter</b>', '<b>Score</b>', '<b>Prove</b>', '<b>Date</b>'], "Ask learners to filter the matrix for their team."),
    dict(id=10, name='Wrap-up', c='gray', slides=[
        S(title='Phase 12 in One Slide', svg=m10_recap, acc='amber', bullets=['Nine chapters, <b>nine ideas</b>', 'Real <b>libraries</b>', 'Each has a <b>quiz</b>', 'Next: <b>18.0</b>'], notes="Ask learners to explain one idea per chapter."),
        S(title='Mini Project: Build It Twice', svg=m10_project, acc='amber', bullets=['<b>Filter</b>', '<b>Score</b>', '<b>Build</b> twice', '<b>Record</b>'], notes="Building the same process twice makes trade-offs concrete."),
        S(title='What’s Next', svg=m10_next, acc='green', bullets=['Run the <b>notebooks</b>', 'Read <b>18.0</b>', 'Then <b>Evals</b> and <b>FDE</b>', 'Press <b>M</b> to revisit'], notes="Phase 18 ties the course together for production."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

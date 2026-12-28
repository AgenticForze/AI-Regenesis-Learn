"""Phase 9 deck — agentic frameworks landscape (M00–M08)."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    g.append(box(300, 125, 220, 70, 'amber', [('Your agent', 'tb'), ('8.10 blueprint', 'ts')]))
    for (t, s, c, x, y) in [('Frameworks', 'you import', 'teal', 20, 20), ('Cloud platforms', 'a vendor runs', 'blue', 20, 240),
                            ('Protocols', 'MCP · A2A', 'purple', 600, 20), ('Always yours', 'policy · accountability', 'red', 600, 240)]:
        g.append(box(x, y, 200, 60, c, [(t, 'tb'), (s, 'ts')]))
    g.append(arrow(220, 50, 300, 140, 'teal'))
    g.append(arrow(220, 270, 300, 180, 'blue'))
    g.append(arrow(600, 50, 520, 140, 'purple'))
    g.append(arrow(600, 270, 520, 180, 'red'))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01', 'How to Read It', 'three families', 'blue'), ('M02', 'Frameworks', 'graph, crew, primitives', 'teal'),
            ('M03', 'Cloud Platforms', 'managed agents', 'teal'), ('M04', 'Protocols', 'MCP and A2A', 'teal'),
            ('M05', 'Trade-offs', 'two axes, switching', 'amber'), ('M06', 'Starting Point', 'four questions', 'amber'),
            ('M07', 'Landscape Table', 'one reference', 'purple'), ('M08', 'Wrap-up', 'recap, mini project', 'gray'),
            ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=3, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Inputs, services, records'], 'blue'), ('TEAL', 'Process', ['Frameworks, runtimes'], 'teal'),
        ('AMBER', 'Model / output', ['Agents, results'], 'amber'), ('PURPLE', 'Risk / decision', ['Choices, lock-in'], 'purple'),
        ('GRAY', 'Cost', ['Money, effort'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('A SNAPSHOT', 'Product names and status reflect mid-to-late 2026. This landscape changes every few months: check vendor pages before deciding.', 'gray'))


# M01
def m1_families():
    return t_compare([
        dict(t='Frameworks', s='libraries you import', c='teal', items=['LangGraph · CrewAI', 'Microsoft Agent Framework', 'OpenAI Agents SDK'], foot=('YOU', 'run the code')),
        dict(t='Cloud platforms', s='services a vendor runs', c='blue', items=['Bedrock AgentCore', 'Foundry Agent Service', 'Gemini Enterprise Agent Platform'], foot=('VENDOR', 'runs the services')),
        dict(t='Protocols', s='specifications', c='purple', items=['Model Context Protocol', 'Agent2Agent'], foot=('FOUNDATION', 'governs the spec'))])


def m1_layers():
    return t_matrix([('Frameworks', 'teal'), ('Platforms', 'blue'), ('Protocols', 'purple')], [
        ('Context and memory', ['✓', '✓', '—']), ('Planning loop', ['✓', '—', '—']), ('Tools', ['✓', '✓', '✓']),
        ('Logging', ['✓', '✓', '—']), ('Confirmation policy', ['✗ yours', '✗ yours', '✗ yours'])],
        first_w=200, banner=('A STARTING MAP, NOT A GUARANTEE', 'Coverage varies by product. Which actions need a person’s yes is always your policy. 9.1 notebook.', 'blue'))


def m1_read():
    return t_cards([
        ('9.2–9.4', 'What exists', ['Frameworks, platforms, protocols'], 'teal'),
        ('9.5–9.6', 'How to choose', ['Trade-offs and four questions'], 'amber'),
        ('9.7', 'One table', ['Bookmark and date it'], 'purple')], cols=3,
        banner=('A MAP, DELIBERATELY SHALLOW', 'Building comes in Phase 12; cloud platform decisions in Phases 14 and 15.', 'blue'))


# M02
def m2_four():
    return t_matrix([('Core idea', 'teal'), ('Path decided by', 'purple')], [
        ('LangGraph', ['Explicit graph of nodes, edges', 'Your code']),
        ('CrewAI', ['Agents with roles and goals', 'Framework process']),
        ('Microsoft Agent Framework', ['Agents + graph workflows', 'Workflow or agents']),
        ('OpenAI Agents SDK', ['Few primitives, handoffs', 'Mostly the model'])],
        first_w=210, banner=('ALL FOUR ARE OPEN-SOURCE LIBRARIES', 'Some add paid managed layers (LangSmith, CrewAI control plane). Agent Framework 1.0 shipped in April 2026, succeeding AutoGen and Semantic Kernel.', 'teal'))


def m2_styles():
    return t_flow([('Email arrives', 'refund for P-1001', 'blue'), ('Graph', 'edge decides', 'teal'), ('Crew', 'process decides', 'teal'), ('Handoff', 'model decides', 'amber'), ('Same reply', 'payment settled', 'green')],
                  details=[['One task'], ['classify → refund', '→ reply'], ['triage → ops', '→ writer'], ['front → refund', 'agent'], ['Different', 'predictability']],
                  banner=('ONE TASK, THREE STYLES', 'All three answer correctly. An escalation branch is easiest to see, test and audit in the graph. 9.2 notebook.', 'teal'))


def m2_choose():
    return t_cards([
        ('REVIEW', 'Regulated, reviewable flows', ['Explicit graph', '✓ Path visible in code'], 'teal'),
        ('TEAMS', 'Describing a team quickly', ['Role-based crew', '⚠ Less explicit routing'], 'blue'),
        ('SPEED', 'Shortest path to a first agent', ['Primitives + handoffs', '⚠ Model decides routing'], 'amber')], cols=3,
        banner=('ASK: WHO DECIDES THE PATH?', 'Code, the framework or the model. Keep critical branches in code whatever you choose.', 'purple'))


# M03
def m3_three():
    return t_matrix([('Platform', 'blue'), ('Note', 'gray')], [
        ('AWS', ['Amazon Bedrock AgentCore', 'Runtime, identity, gateway, memory']),
        ('Microsoft', ['Foundry Agent Service', 'Pairs with Agent Framework']),
        ('Google Cloud', ['Gemini Enterprise Agent Platform', 'Evolution of Vertex AI, April 2026'])],
        first_w=150, banner=('YOU DON’T IMPORT THESE', 'They are the vendor’s runtime, identity, tool gateway, memory, tracing and billing under your agent.', 'blue'))


def m3_cost():
    g = [T(10, 22, 'MONTHLY COST · ILLUSTRATIVE PRICES · 9.3 NOTEBOOK', 'th', 's', 'gray')]
    g.append(linechart(80, 50, 560, 270, ['100k', '500k', '1M', '5M'], [('managed', [900, 2500, 4500, 20500], 'blue', False), ('self-run', [5830, 6150, 6550, 9750], 'amber', False)],
                       ymin=0, ymax=21000, yticks=[0, 10000, 20000], ylabel='per month', xlabel='requests per month →', legend=False))
    for k, (n, c) in enumerate([('managed', 'blue'), ('self-run', 'amber')]):
        g.append(line(110, 70 + k * 20, 134, 70 + k * 20, c, sw=2.4))
        g.append(T(142, 74 + k * 20, n, 'tmx', 's', c))
    g.append(card(660, 50, 170, 270, 'gray', 'Crossover', ['≈ 1.6M requests a month', '→ Below: managed', '→ Above: self-run may win', '⚠ If you can operate it'], cls='ts'))
    return svg(''.join(g))


def m3_included():
    return t_cards([
        ('RUN', 'Runtime and scaling', ['Hosted, autoscaled'], 'blue'), ('ID', 'Agent identity', ['Credentials, consent'], 'blue'),
        ('TOOLS', 'Tool gateway', ['Often speaks MCP'], 'teal'), ('OBS', 'Tracing and evaluation', ['Audit evidence'], 'purple')], cols=2,
        banner=('COUNT WHAT IS INCLUDED', 'Self-running means building and operating these yourself. Attestations cover the vendor’s part, not your agent’s behavior.', 'blue'))


# M04
def m4_two():
    return t_compare([
        dict(t='MCP', s='agent ↔ tools and data', c='teal', items=['→ Server exposes tools', '→ Client lists and calls them', '✓ Write once, use from many agents'], foot=('MESSAGES', 'tools/list · tools/call')),
        dict(t='A2A', s='agent ↔ agent', c='purple', items=['→ Agent card: skills, endpoint', '→ Send a task; get status, artifacts', '✓ Remote agent stays opaque'], foot=('MESSAGES', 'agent card · tasks'))],
        banner=('DIFFERENT PROBLEMS, NOT RIVALS', 'Both started with one vendor (Anthropic, Google) and now sit under the Agentic AI Foundation (A2A joined in August 2026).', 'teal'))


def m4_exchange():
    return t_matrix([('Message', 'teal'), ('Reply', 'green')], [
        ('MCP 1', ['server/discover', 'version 2026-07-28, tools']), ('MCP 2', ['tools/list', 'get_fx_rate']), ('MCP 3', ['tools/call EURUSD', '1.09']),
        ('A2A task', ['screen “Ana Silva”', 'completed · clear']), ('A2A task', ['screen “Ivan Petrov”', 'completed · possible match'])],
        first_w=130, banner=('SIMPLIFIED MESSAGES', 'JSON-RPC for MCP; agent cards and tasks for A2A. The client never sees which lists the KYC agent checked. 9.4 notebook.', 'teal'))


def m4_security():
    return t_cards([
        ('ALLOW', 'Allow-list servers', ['Review each tool before use'], 'purple'), ('AUTH', 'Identity and scopes', ['Who may call what'], 'purple'),
        ('LOG', 'Log every call', ['Server, tool, arguments'], 'blue'), ('CONTRACT', 'Agreements for A2A', ['Data sharing, liability'], 'amber')], cols=2,
        banner=('A PROTOCOL IS NOT SECURITY', 'A compromised MCP server can inject instructions or leak data. Wrap both protocols in identity, scopes and logs.', 'red'))


# M05
def m5_axes():
    return t_matrix([('Self-run', 'teal'), ('Managed', 'blue')], [
        ('Open code', ['Open framework, your servers', 'Open framework + vendor layer']),
        ('Proprietary code', ['Vendor SDK, your servers', 'Hyperscaler platform'])],
        first_w=170, banner=('TWO INDEPENDENT QUESTIONS', 'Is the code open? Who operates it? “Open source” is not “no lock-in”; “managed” is not “no work”.', 'amber'))


def m5_tradeoffs():
    return t_cards([
        ('COST', 'Cost model', ['Self-run: mostly fixed', 'Managed: mostly per use'], 'gray'),
        ('CUSTOM', 'Customization ceiling', ['Open code: change anything', 'Managed: settings only'], 'teal'),
        ('EXIT', 'Switching cost', ['Code tied to abstractions', 'Data, identity tied to services'], 'purple')], cols=3,
        banner=('NO CORNER WINS EVERYWHERE', 'Pick the corner that fits your volume, skills and regulatory exit requirements.', 'amber'))


def m5_adapter():
    g = [T(10, 22, 'VENDOR-SPECIFIC TOUCHPOINTS ACROSS 20 MODULES · 9.5 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 230, 430, [('direct vendor calls', 131, 'red', '131 · ≈196 engineer-hours'), ('thin adapter layer', 6, 'green', '6 · ≈36 engineer-hours')], 131, bar_h=40, gap=22)
    g.append(sv)
    g.append(banner('CONCENTRATE THE CHANGE', 'An adapter (run_agent, call_tool, store_memory) puts vendor code in one place. Data, identity and testing still move.', 'green', y=y + 20, h=90))
    return svg(''.join(g))


# M06
def m6_questions():
    return t_flow([('Cloud?', 'AWS, Azure, GCP', 'blue'), ('Model vendor?', 'OpenAI only?', 'teal'), ('Several agents?', 'now, not later', 'amber'), ('Microsoft stack?', '.NET, SK', 'purple'), ('Default', 'model-agnostic', 'green')],
                  details=[['→ That cloud’s', 'platform'], ['→ OpenAI', 'Agents SDK'], ['→ LangGraph,', 'CrewAI, MAF'], ['→ Agent', 'Framework'], ['→ LangGraph'],],
                  banner=('FOUR QUESTIONS, ONE AFTERNOON', 'Start from existing commitments. Build the first agent to the 8.10 blueprint, behind an adapter.', 'amber'))


def m6_teams():
    return t_matrix([('Starting point', 'green')], [
        ('Bank, all-in on AWS', ['Amazon Bedrock AgentCore']), ('Insurer on Azure, .NET + Semantic Kernel', ['Foundry Agent Service + Agent Framework']),
        ('Fintech, OpenAI models only', ['OpenAI Agents SDK']), ('Hospital research, 3 cooperating agents', ['LangGraph or CrewAI']), ('Startup swapping models', ['LangGraph'])],
        first_w=300, banner=('FIVE TEAMS', 'The answer is a starting point, revisited after the pilot. 9.6 notebook.', 'green'))


def m6_defer():
    return t_compare([
        dict(t='Decide now', s='what the first project needs', c='teal', items=['✓ Cloud and identity', '✓ Model access', '✓ Blueprint controls'], foot=('WHY', 'blocks the pilot otherwise')),
        dict(t='Defer', s='what it doesn’t need yet', c='gray', items=['→ Multi-agent topology', '→ Second cloud', '→ Custom runtime'], foot=('WHY', 'learn from the pilot first'))])


# M07
def m7_table():
    return t_matrix([('Governed by', 'gray'), ('Who runs it', 'blue')], [
        ('Frameworks (4)', ['Maintainers: LangChain, CrewAI, Microsoft, OpenAI', 'You (optional managed layers)']),
        ('Platforms (3)', ['AWS, Microsoft, Google Cloud', 'The vendor']),
        ('Protocols (2)', ['Agentic AI Foundation', 'n/a: specifications'])],
        first_w=160, banner=('ONE TABLE TO BOOKMARK', 'Every option from 9.2 to 9.4 with governance and operations. 9.7 notebook makes it filterable.', 'purple'))


def m7_deeper():
    return t_cards([
        ('PH 12', 'Frameworks and protocols', ['Build with them: 12.2–12.7'], 'teal'),
        ('PH 14', 'Cloud vendor survey', ['One chapter per vendor'], 'blue'),
        ('PH 15', 'Platform decision', ['Enterprise deep dive'], 'purple')], cols=3,
        banner=('WHERE TO GO DEEPER', 'This phase names and compares; later phases build and decide.', 'purple'))


def m7_dated():
    return t_cards([
        ('DATE', 'Add “checked on”', ['Per row, when verified'], 'amber'), ('STATUS', 'Record status', ['Preview, GA, renamed, retired'], 'amber'),
        ('OWNER', 'Note governance', ['Who controls the roadmap'], 'gray'), ('REVIEW', 'Quarterly refresh', ['Before any decision'], 'teal')], cols=2,
        banner=('A TABLE WITHOUT DATES MISLEADS', 'Names, ownership and availability have all changed within the last year.', 'amber'))


# M08
def m8_recap():
    return t_cards([
        ('9.1', 'Three families', 'Map onto the blueprint', 'blue'), ('9.2', 'Who decides the path', 'Graph, crew, handoff', 'teal'),
        ('9.3', 'Managed platforms', 'Count what is included', 'teal'), ('9.4', 'MCP and A2A', 'Tools vs agents', 'teal'),
        ('9.5', 'Two axes', 'Plan the exit', 'amber'), ('9.6', 'Four questions', 'Start, then revisit', 'amber'),
        ('9.7', 'One dated table', 'Re-check before deciding', 'purple')], cols=4, cls='ts')


def m8_project():
    return t_flow([('1 · Map', 'your current tools', 'blue'), ('2 · Questions', 'the four', 'amber'), ('3 · Pick', 'a starting point', 'teal'), ('4 · Adapter', 'sketch its methods', 'purple'), ('5 · One-pager', 'with exit plan', 'green')],
                  details=[['Three families'], ['Cloud, model,', 'agents, stack'], ['One framework', 'or platform'], ['run_agent,', 'call_tool'], ['For the review', 'board']],
                  banner=('MINI PROJECT · ABOUT 2 HOURS', 'Write a one-page framework recommendation for a real use case: the map, the four answers, the pick, an adapter sketch and an exit plan.', 'amber'))


def m8_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the seven notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 10: Architectures', ['Design patterns, orchestration, sandboxing, HITL, guardrails, autonomy, reliability'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter’s folded section has the product history and sources'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Place any agent product on the map, weigh its trade-offs and pick a sensible starting point.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 9 is a map of the agent ecosystem: what exists, how it differs and how to pick a starting point."),
        S(title='Phase 9 Map: 9 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="Short chapters; the notebooks imitate each family's core idea in plain Python."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'Purple = <b>choice</b> or risk', 'A <b>snapshot</b> in time', 'Check <b>vendor pages</b>'], notes="Encourage learners to date anything they write down about products."),
    ]),
    mod(1, 'How to Read It', 'blue', 'Map', 'How is the agent ecosystem organized?',
        tp(1, [('Three families', 'frameworks, platforms, protocols', 'blue'), ('Blueprint layers', 'what each covers', 'blue'), ('Reading order', 'this phase', 'gray')]),
        ['Name <b>three families</b>', 'Map to the <b>blueprint</b>', 'Know what stays <b>yours</b>', 'Read it as a <b>snapshot</b>'], "Learn a map, not a list: product names go stale quickly.",
        [S(title='Three Families', svg=m1_families, acc='blue', bullets=['<b>Frameworks</b>: import', '<b>Platforms</b>: vendor runs', '<b>Protocols</b>: specs', 'Different <b>owners</b>'], notes="A protocol is not a product you buy."),
         S(title='What Each Family Covers', svg=m1_layers, acc='blue', bullets=['Frameworks: <b>loop</b>, tools', 'Platforms: <b>run</b>, identity', 'Protocols: <b>connect</b>', 'Policy: <b>yours</b>'], notes="From the 9.1 notebook."),
         S(title='How to Read This Phase', svg=m1_read, acc='gray', bullets=['<b>What</b> exists', '<b>How</b> to choose', '<b>One</b> table', 'Depth <b>later</b>'], notes="Phase 12 builds; Phases 14 and 15 decide platforms.")],
        [('Buying a protocol', 'Expecting MCP to run the agent', 'A protocol only connects parts'), ('Memorizing names', 'Knowledge goes stale', 'Learn families and coverage'),
         ('Platform owns controls', 'Nobody owns policy', 'Write which controls stay yours'), ('Undated notes', 'Decisions on old names', 'Date everything'),
         ('Skipping the blueprint', 'Products chosen without a design', 'Start from 8.10')],
        ['<b>Three</b> families', '<b>Map</b> to blueprint', 'Policy is <b>yours</b>', '<b>Date</b> it'], "Ask learners to place a product they use on the map."),
    mod(2, 'Frameworks', 'teal', 'Frameworks', 'Which orchestration frameworks exist, and how do they differ?',
        tp(2, [('Four frameworks', 'core ideas', 'teal'), ('Three styles', 'one task', 'teal'), ('Choosing', 'who decides the path', 'purple')]),
        ['Name <b>four frameworks</b>', 'Describe each <b>idea</b>', 'Find where <b>control</b> lives', 'Know paid <b>layers</b>'], "The framework sets how visible and testable the control flow is.",
        [S(title='Four Frameworks', svg=m2_four, acc='teal', bullets=['<b>LangGraph</b>: graph', '<b>CrewAI</b>: roles', '<b>Agent Framework</b>', '<b>Agents SDK</b>: handoffs'], notes="All open source; some sell managed layers."),
         S(title='One Task, Three Styles', svg=m2_styles, acc='teal', bullets=['<b>Graph</b>: edge', '<b>Crew</b>: process', '<b>Handoff</b>: model', 'Same <b>answer</b>'], notes="From the 9.2 notebook."),
         S(title='Who Decides the Path?', svg=m2_choose, acc='purple', bullets=['Review → <b>graph</b>', 'Teams → <b>crew</b>', 'Speed → <b>primitives</b>', 'Rules in <b>code</b>'], notes="Risk reviewers usually prefer explicit graphs.")],
        [('Choosing by popularity', 'Style fights the task', 'Match style to reviewability'), ('Open source = free to run', 'Surprise hosting costs', 'Price the layers you need'),
         ('Rules in prompts', 'Unpredictable routing', 'Critical branches in code'), ('Ignoring tracing', 'Hard to debug', 'Check built-in tracing'),
         ('One framework per team', 'Fragmented skills and controls', 'Agree a default')],
        ['<b>Graph</b>, crew, primitives', 'Who <b>decides</b>?', 'Price <b>layers</b>', 'Rules in <b>code</b>'], "Ask: which style would your risk team accept?"),
    mod(3, 'Cloud Platforms', 'teal', 'Platforms', 'What do the cloud agent platforms provide, and what do they cost?',
        tp(3, [('Three platforms', 'AWS, Microsoft, Google', 'blue'), ('Cost lines', 'managed vs self-run', 'gray'), ('What is included', 'the services', 'blue')]),
        ['Name <b>three platforms</b>', 'List what is <b>included</b>', 'Compare <b>costs</b>', 'Weigh <b>switching</b>'], "Platform choice ties agents to a cloud’s identity, residency and contracts.",
        [S(title='Three Managed Platforms', svg=m3_three, acc='blue', bullets=['<b>AgentCore</b>', '<b>Foundry</b> Agent Service', '<b>Gemini Enterprise</b>', 'Not <b>imported</b>'], notes="Google's platform was announced at Cloud Next in April 2026."),
         S(title='Where Costs Cross', svg=m3_cost, acc='gray', bullets=['Low volume: <b>managed</b>', 'High: <b>self-run</b> may win', 'Cross ≈ <b>1.6M</b>/month', 'Prices <b>illustrative</b>'], notes="From the 9.3 notebook."),
         S(title='What the Price Includes', svg=m3_included, acc='blue', bullets=['<b>Runtime</b>', '<b>Identity</b>', '<b>Gateway</b>', '<b>Tracing</b>'], notes="Shared responsibility: the vendor attests to its part only.")],
        [('Comparing list prices only', 'Hidden build costs', 'Count services and people'), ('No switching plan', 'Long forced migration', 'Adapter and portable data'),
         ('Assuming compliance is covered', 'Gaps in your part', 'Map shared responsibility'), ('Ignoring regions', 'Residency failures', 'Check region availability'),
         ('Preview features in production', 'Breaking changes', 'Use GA features for critical paths')],
        ['<b>Count</b> what is included', 'Model <b>volume</b>', 'Plan the <b>exit</b>', 'Check <b>regions</b>'], "Ask: which cloud is already approved in your organization?"),
    mod(4, 'Protocols', 'teal', 'Protocols', 'How do MCP and A2A connect agents to tools and to each other?',
        tp(4, [('Two protocols', 'two problems', 'teal'), ('Messages', 'a simplified exchange', 'teal'), ('Security', 'around both', 'red')]),
        ['Explain <b>MCP</b>', 'Explain <b>A2A</b>', 'Read the <b>messages</b>', 'Add <b>security</b>'], "Shared protocols replace one custom connector per pair of systems.",
        [S(title='MCP and A2A', svg=m4_two, acc='teal', bullets=['MCP: agent ↔ <b>tools</b>', 'A2A: agent ↔ <b>agent</b>', 'Both under <b>AAIF</b>', 'Not <b>rivals</b>'], notes="MCP joined AAIF in December 2025; A2A in August 2026."),
         S(title='A Simplified Exchange', svg=m4_exchange, acc='teal', bullets=['<b>server/discover</b>', '<b>tools/list</b>, <b>tools/call</b>', 'A2A <b>task</b>', 'Remote stays <b>opaque</b>'], notes="From the 9.4 notebook; real specs have more fields and transports."),
         S(title='A Protocol Is Not Security', svg=m4_security, acc='red', bullets=['<b>Allow-list</b>', '<b>Scopes</b>', '<b>Logs</b>', '<b>Contracts</b>'], notes="Tool descriptions from untrusted servers are a prompt-injection path.")],
        [('A2A where MCP fits', 'Needless remote agents', 'MCP for tools and data'), ('Trusting any server', 'Injection or data leaks', 'Allow-list and review'),
         ('No auth design', 'Anyone calls anything', 'Identity and scopes'), ('Unlogged calls', 'No audit trail', 'Log every call'),
         ('No agreements', 'Unclear liability', 'Contracts for A2A partners')],
        ['MCP: <b>tools</b>', 'A2A: <b>agents</b>', '<b>Secure</b> both', '<b>Log</b> both'], "Phase 12 covers implementation of both."),
    mod(5, 'Trade-offs', 'amber', 'Trade-offs', 'Open source or managed: what are you really trading?',
        tp(5, [('Two axes', 'code and operations', 'amber'), ('Three trade-offs', 'cost, customization, exit', 'gray'), ('Adapter', 'switching cost', 'green')]),
        ['Separate <b>two axes</b>', 'Compare <b>trade-offs</b>', 'Estimate <b>switching</b>', 'Use an <b>adapter</b>'], "Regulators increasingly ask for exit plans for critical services.",
        [S(title='Two Axes', svg=m5_axes, acc='amber', bullets=['<b>Open</b> or proprietary', '<b>Self-run</b> or managed', '<b>Independent</b>', 'Four corners'], notes="Open source is not the same as no lock-in."),
         S(title='Three Trade-offs', svg=m5_tradeoffs, acc='gray', bullets=['<b>Cost</b> model', '<b>Customization</b>', '<b>Switching</b> cost', 'No corner <b>wins</b>'], notes="Fit the corner to volume, skills and exit needs."),
         S(title='An Adapter Cuts Switching Cost', svg=m5_adapter, acc='green', bullets=['Direct: <b>131</b>', 'Adapter: <b>6</b>', '≈<b>196</b> → <b>36</b> hours', 'Data still <b>moves</b>'], notes="From the 9.5 notebook.")],
        [('Open = no lock-in', 'Deep abstraction lock-in', 'Count touchpoints'), ('Managed = no work', 'Unowned prompts and incidents', 'Map responsibilities'),
         ('No exit plan', 'Forced migration', 'Document an exit path'), ('Vendor data formats', 'Hard to move memory', 'Keep data portable'),
         ('Adapter that hides everything', 'Lose useful features', 'Wrap only what varies')],
        ['<b>Two</b> axes', '<b>Three</b> trade-offs', '<b>Adapter</b>', '<b>Exit</b> plan'], "Ask: what would it take to leave your current AI vendor?"),
    mod(6, 'Starting Point', 'amber', 'Choose', 'How do you pick a starting framework without months of comparison?',
        tp(6, [('Four questions', 'from commitments', 'amber'), ('Five teams', 'worked answers', 'green'), ('Decide vs defer', 'what to choose now', 'teal')]),
        ['Ask <b>four questions</b>', 'Map to <b>candidates</b>', '<b>Defer</b> what you can', 'Treat as a <b>start</b>'], "Four questions narrow the field in an afternoon.",
        [S(title='Four Questions', svg=m6_questions, acc='amber', bullets=['<b>Cloud</b>?', '<b>Model</b> vendor?', '<b>Several</b> agents?', '<b>Microsoft</b> stack?'], notes="Start from what you are already committed to."),
         S(title='Five Teams', svg=m6_teams, acc='green', bullets=['AWS → <b>AgentCore</b>', 'Azure → <b>Foundry</b>', 'OpenAI → <b>Agents SDK</b>', 'Default → <b>LangGraph</b>'], notes="From the 9.6 notebook."),
         S(title='Decide Now, Defer Later', svg=m6_defer, acc='teal', bullets=['<b>Cloud</b>, identity', '<b>Model</b> access', 'Defer <b>multi-agent</b>', '<b>Learn</b> first'], notes="Choose for the needs of the first pilot.")],
        [('Comparing everything', 'No pilot for months', 'Four questions, then build'), ('Choosing for later needs', 'Needless complexity', 'Defer multi-agent'),
         ('Treating it as permanent', 'Paralysis', 'Adapter and revisit'), ('Ignoring existing approvals', 'Slow security review', 'Start on approved cloud'),
         ('No blueprint', 'Framework drives design', 'Build to 8.10')],
        ['<b>Four</b> questions', '<b>Defer</b>', '<b>Start</b>', '<b>Revisit</b>'], "The best framework is the one that gets a reviewed pilot live."),
    mod(7, 'Landscape Table', 'purple', 'Table', 'Where is everything in one place?',
        tp(7, [('One table', 'governance and operations', 'purple'), ('Go deeper', 'later phases', 'purple'), ('Keep it dated', 'quarterly', 'amber')]),
        ['Find any <b>product</b>', 'Compare <b>governance</b>', 'Know where to go <b>deeper</b>', 'Keep it <b>dated</b>'], "A shared, dated table prevents decisions on stale names.",
        [S(title='The Landscape Table', svg=m7_table, acc='purple', bullets=['<b>4</b> frameworks', '<b>3</b> platforms', '<b>2</b> protocols', 'Who <b>governs</b>'], notes="From the 9.7 notebook."),
         S(title='Where to Go Deeper', svg=m7_deeper, acc='purple', bullets=['Phase <b>12</b>: build', 'Phase <b>14</b>: vendors', 'Phase <b>15</b>: decide', 'This phase: <b>map</b>'], notes="Point learners to the next phases."),
         S(title='Keep It Dated', svg=m7_dated, acc='amber', bullets=['<b>Checked on</b>', '<b>Status</b>', '<b>Owner</b>', '<b>Quarterly</b>'], notes="Vendor-risk teams especially need dates.")],
        [('Undated table', 'Decisions on old names', 'Date every row'), ('Reading it as a ranking', 'Choosing the top row', 'Decide with 9.5 and 9.6'),
         ('Skipping governance', 'Ownership surprises', 'Note who governs'), ('Private copies', 'Inconsistent decisions', 'One shared table'),
         ('No refresh', 'Stale within months', 'Quarterly review')],
        ['<b>One</b> table', '<b>Dated</b>', '<b>Shared</b>', '<b>Refreshed</b>'], "Ask learners to own a dated copy for their team."),
    dict(id=8, name='Wrap-up', c='gray', slides=[
        S(title='Phase 9 in One Slide', svg=m8_recap, acc='amber', bullets=['Seven chapters, <b>seven ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>architectures</b>'], notes="Ask learners to explain one idea per chapter."),
        S(title='Mini Project: A Framework One-Pager', svg=m8_project, acc='amber', bullets=['<b>Map</b>', '<b>Questions</b>', '<b>Pick</b>', '<b>Exit</b> plan'], notes="The one-pager is what an architecture board would expect."),
        S(title='What’s Next', svg=m8_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 10</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'], notes="Phase 10 covers agentic architectures in depth."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

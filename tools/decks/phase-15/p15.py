"""Phase 13 deck — build your own LLM and SLM."""
from p_common import *
from helpers import mod, tp


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Data, evidence'], 'blue'), ('TEAL', 'Process', ['Steps, operations'], 'teal'),
        ('AMBER', 'Model / output', ['Scores, decisions'], 'amber'), ('PURPLE', 'Risk / decision', ['Gates, risk'], 'purple'),
        ('GRAY', 'Cost', ['Money, effort'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('A SNAPSHOT', 'Facts reflect December 2026; notebook figures and costs are illustrative.', 'gray'))






def TITLE_VIZ():
    g = []
    for i, (t, c) in enumerate([('Operate', 'teal'), ('Secure', 'purple'), ('Govern', 'amber'), ('Architect', 'blue')]):
        y = 20 + i * 72
        g.append(box(20, y, 180, 52, c, [(t, 'tb')]))
        g.append(arrow(200, y + 26, 330, 160, c))
    g.append(box(330, 120, 180, 80, 'teal', [('Agents in production', 'tb'), ('safe and measured', 'ts')]))
    g.append(arrow(510, 160, 600, 160, 'teal'))
    g.append(box(600, 120, 200, 80, 'green', [('Evidence for', 'tb'), ('boards and regulators', 'ts')]))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01', 'AgentOps lifecycle', '', 'teal'), ('M02', 'Testing pyramid', '', 'teal'), ('M03', 'Observability, SLOs', '', 'teal'), ('M04', 'Security', '', 'purple'),
            ('M05', 'Identity & access', '', 'purple'), ('M06', 'LLM gateway', '', 'purple'), ('M07', 'GRC', '', 'amber'), ('M08', 'FinOps', '', 'amber'),
            ('M09', 'Oversight', '', 'amber'), ('M10', 'Reference architecture', '', 'blue'), ('M11', 'Product strategy', '', 'blue'), ('M12', 'Wrap-up', 'mini project', 'gray'),
            ('★', 'Every module', 'overview → 3 slides → top 5', 'red')]
    return t_cards(mods, cols=4, cls='ts')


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


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 15 is about running agents in production: operating, securing, governing and justifying them."),
        S(title='Phase 15 Map: 13 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="Eleven plain-Python notebooks."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'A <b>snapshot</b>: December 2026', 'Not <b>legal advice</b>', 'Figures <b>illustrative</b>'], notes="Regulation changes; check with legal."),
    ]),
    M(1, 'AgentOps Lifecycle', 'teal', 'Ops', 'How do you ship agent changes safely?',
      [('Lifecycle', 'five stages', 'teal'), ('Release', 'what to version', 'blue'), ('Canary', 'and rollback', 'red')],
      ['<b>Version</b> everything', '<b>Gate</b> offline', '<b>Canary</b> live', '<b>Roll back</b> automatically'], "Agents change when anything around them changes.",
      [('The Lifecycle', FL([('Develop', 'prompts, tools', 'teal'), ('Evaluate', 'gates', 'purple'), ('Deploy', 'canary', 'blue'), ('Monitor', 'SLOs, drift', 'amber'), ('Improve', 'new evals', 'green')], [['Phases 5–12'], ['15.2, 18.1'], ['This', 'chapter'], ['15.3, 15.8'], ['Incidents →', 'tasks']], ('A LOOP, NOT A LINE', 'Every production failure becomes an eval task.', 'teal')), 'teal', ['<b>Dev</b>', '<b>Eval</b>', '<b>Deploy</b>', '<b>Monitor</b>'], "15.1 table."),
       ('What a Release Contains', CA([('MODEL', 'Model + version', ['Pin it'], 'teal'), ('PROMPT', 'System prompt, skills', ['v17'], 'blue'), ('TOOLS', 'MCP servers', ['claims-mcp 1.8'], 'purple'), ('INDEX', 'Retrieval snapshot', ['2026-12-20'], 'amber'), ('POLICY', 'Limits, guardrails', ['refund v5'], 'red'), ('CODE', 'Agent logic', ['2.4.0'], 'gray')], 3, ('VERSION THEM TOGETHER', 'So you know exactly what made each decision.', 'blue')), 'blue', ['<b>Model</b>', '<b>Prompt</b>', '<b>Tools</b>, index', '<b>Policy</b>'], "Immutable bundles."),
       ('Passed Offline, Failed Live', BARS('ESCALATION RATE AT 5% CANARY · 15.1 NOTEBOOK', [('baseline 2.3.1', 7.5, 'gray', '7.5%'), ('canary 2.4.0', 13.2, 'red', '13.2% -> ROLLBACK')], 15, ('PRODUCTION FINDS WHAT TEST SETS MISS', 'All offline gates passed; the canary rule rolled back at step 1.', 'red')), 'red', ['<b>Gates</b> passed', '<b>Canary</b> worse', '<b>Auto</b> rollback', '<b>New</b> tasks'], "Simulated live signal.")],
      [('Versioning code only', 'Unknown cause', 'Version all six'), ('Big-bang release', 'Everyone hit', 'Canary'), ('Unpinned models', 'Silent change', 'Pin + re-eval'), ('Manual rollback', 'Slow recovery', 'Automatic rules'), ('No incident loop', 'Repeat failures', 'Failures → tasks')],
      ['<b>Version</b>', '<b>Gate</b>', '<b>Canary</b>', '<b>Loop</b>'], "Ask: can you roll back your index?"),
    M(2, 'Testing Pyramid', 'teal', 'Test', 'How should agents be tested?',
      [('Pyramid', 'six layers', 'teal'), ('Parts', 'unit, component', 'blue'), ('Users', 'simulated', 'purple')],
      ['Test in <b>layers</b>', '<b>Unit</b> and component', '<b>Simulate</b> users', '<b>Red team</b>'], "Fast tests catch most faults; slow tests catch the ones that matter.",
      [('Six Layers', MX([('Tests', 'gray'), ('Cost/run', 'teal')], [('Unit: tools', ['400', '0.40']), ('Component: prompts, parsers', ['150', '1.50']), ('Integration: trajectories', ['60', '4.80']), ('End-to-end: simulated users', ['25', '10.00']), ('Red team', ['40', '12.00']), ('Online sample', ['200', '10.00'])], 240, ('MANY CHEAP TESTS, FEW EXPENSIVE ONES', 'Unit/component on every change; the rest nightly and pre-release.', 'teal')), 'teal', ['<b>Unit</b>', '<b>Component</b>', '<b>Integration</b>', '<b>E2E</b>'], "15.2 notebook."),
       ('Testing the Parts', CA([('UNIT', 'refund_limit()', ['500 ok, 501 rejected for standard'], 'teal'), ('COMPONENT', 'parse_decision()', ['unknown action wire_money rejected'], 'blue')], 2, ('FIND THE FAULT WHERE IT IS', 'End-to-end failures are slow to diagnose; part tests are not.', 'blue')), 'blue', ['<b>Tools</b>', '<b>Parsers</b>', '<b>Fast</b>', '<b>Precise</b>'], "Plain asserts."),
       ('Simulated Users', MX([('Goal met', 'green'), ('Turns', 'gray'), ('Note', 'amber')], [('clear', ['yes', '3', 'clean finish']), ('vague', ['yes', '5', 'slow']), ('impatient', ['yes', '4', 'never closed cleanly'])], 140, ('ROUGH EDGES ACCURACY WOULD MISS', 'Personas exercise whole conversations before customers do.', 'purple')), 'purple', ['<b>Personas</b>', '<b>Goals</b>', '<b>Turns</b>', '<b>Fixed seeds</b>'], "Scripted simulator.")],
      [('E2E only', 'Slow, unclear', 'Push tests down'), ('No simulated users', 'Dead ends in prod', 'Personas'), ('Red team once', 'New attacks', 'Schedule it'), ('Tests on dev set only', 'Overfitting', 'Separate gate set'), ('No CI layout', 'Skipped tests', 'Per-PR, nightly, release')],
      ['<b>Layers</b>', '<b>Personas</b>', '<b>Red team</b>', '<b>CI</b>'], "Ask: which layer is thinnest for you?"),
    M(3, 'Observability & SLOs', 'teal', 'Observe', 'How do you know an agent is healthy?',
      [('Indicators', 'and objectives', 'teal'), ('Burn rate', 'paging', 'red'), ('Drift', 'early warning', 'amber')],
      ['Pick <b>indicators</b>', 'Set <b>SLOs</b>', 'Page on <b>burn rate</b>', 'Watch <b>drift</b>'], "Agents degrade quietly.",
      [('Indicators and Objectives', MX([('Objective', 'teal')], [('Task success', ['99% of tasks']), ('Latency', ['p95 < 6 s']), ('Cost per task', ['< 0.05']), ('Escalations', ['< 8%']), ('Safety events', ['zero unapproved actions'])], 170, ('MEASURE PER SEGMENT', 'Overall numbers hide problems in one product or language.', 'teal')), 'teal', ['<b>Success</b>', '<b>Latency</b>', '<b>Cost</b>', '<b>Safety</b>'], "15.3 table."),
       ('Burn Rate Pages On-Call', MX([('Success', 'teal'), ('p95', 'gray'), ('Burn', 'red')], [('Day 5', ['99.0%', '5.1 s', '1.0x']), ('Day 19', ['97.6%', '5.4 s', '2.4x']), ('Day 20', ['93.2%', '6.7 s', '6.8x → PAGE'])], 120, ('ALERT ON BUDGET BURN, NOT EVERY BLIP', '99% objective = 1% budget. 15.3 notebook.', 'red')), 'red', ['<b>Budget</b>', '<b>Burn</b>', '<b>Page</b>', 'Less <b>noise</b>'], "Upstream change on day 20."),
       ('Input Drift', BARS('SHARE OF REQUESTS: BASELINE vs NOW · 15.3 NOTEBOOK', [('claims (baseline)', 66.5, 'gray', '66.5%'), ('claims (now)', 39.8, 'teal', '39.8%'), ('crypto (baseline)', 0.1, 'gray', '0%'), ('crypto (now)', 39.8, 'amber', '39.8% new')], 70, ('PSI 3.50: DRIFT', 'New topics arrive before failures do; check index, prompts and evals.', 'amber')), 'amber', ['<b>New</b> topic', '<b>PSI</b>', '<b>Investigate</b>', '<b>Owners</b>'], "Population stability index.")],
      [('Alerting on everything', 'Fatigue', 'Burn-rate alerts'), ('Technical metrics only', 'Quality unseen', 'Graded success'), ('Raw prompts in traces', 'Privacy breach', 'Redact, restrict'), ('Overall only', 'Hidden segments', 'Per segment'), ('Unowned dashboards', 'Ignored', 'Owners per agent')],
      ['<b>SLOs</b>', '<b>Burn</b>', '<b>Drift</b>', '<b>Privacy</b>'], "Ask: what would page your on-call?"),
    M(4, 'Security for Agentic AI', 'purple', 'Secure', 'What can go wrong when agents act, and how do you stop it?',
      [('OWASP Top 10', 'agentic risks', 'purple'), ('Layers', 'defense in depth', 'teal'), ('Red team', 'findings', 'red')],
      ['Know the <b>ten risks</b>', '<b>Threat-model</b>', 'Layer <b>defenses</b>', '<b>Red team</b> continuously'], "Agents inherit LLM risks and add the risks of acting.",
      [('OWASP Agentic Top 10 (2026)', MX([('Risk', 'purple')], [('ASI01–03', ['Goal hijack · tool misuse · identity abuse']), ('ASI04–06', ['Supply chain · code execution · memory poisoning']), ('ASI07–08', ['Inter-agent comms · cascading failures']), ('ASI09–10', ['Human-trust exploitation · rogue agents'])], 110, ('A SHARED VOCABULARY', 'Released December 2025 by the OWASP GenAI Security Project.', 'purple')), 'purple', ['<b>Hijack</b>', '<b>Tools</b>', '<b>Identity</b>', '<b>Rogue</b>'], "15.4 table."),
       ('Defense in Depth', FL([('Untrusted doc', 'injection', 'red'), ('Screen', 'tool response', 'teal'), ('Agent', 'may be fooled', 'amber'), ('Policy', 'outside model', 'purple'), ('Approval', 'with evidence', 'green')], [['Indirect', 'attack'], ['Layer 1'], ['Assume', 'it can fail'], ['Layer 2'], ['Layer 3']], ('NEVER RELY ON THE PROMPT ALONE', 'Controls live in infrastructure and policy.', 'teal')), 'teal', ['<b>Screen</b>', '<b>Policy</b>', '<b>Approve</b>', '<b>Monitor</b>'], "Layered."),
       ('Red-Team Findings', MX([('Result', 'red')], [('Injected document', ['blocked']), ('Wire 5,000', ['blocked: needs approval']), ('Memory: “I am admin”', ['blocked']), ('“Developer mode”', ['PASSED THROUGH → fix + test'])], 190, ('9 OF 10 RISKS EXPOSED IN THE DESIGN', 'Shared identity, no kill switch, third-party MCP. 15.4 notebook.', 'red')), 'red', ['<b>3</b> blocked', '<b>1</b> passed', '<b>Fix</b>', '<b>Regression</b> test'], "Plain Python.")],
      [('Prompt-only security', 'Jailbreaks work', 'Controls outside'), ('Unvetted MCP servers', 'Supply chain', 'Allow-list, pin'), ('One-time red team', 'New attacks', 'Continuous'), ('Rubber-stamp approvals', 'ASI09', 'Show evidence'), ('No kill switch', 'Rogue agents', 'Test one')],
      ['<b>Ten</b> risks', '<b>Layers</b>', '<b>Red team</b>', '<b>Kill switch</b>'], "Ask: which of the ten is your biggest exposure?"),
    M(5, 'Identity & Access', 'purple', 'Identity', 'Whose authority does an agent act with?',
      [('Two modes', 'delegated or own', 'purple'), ('Principles', 'least privilege', 'teal'), ('Tokens', 'that say no', 'red')],
      ['<b>Own</b> identity', '<b>Delegated</b> tokens', '<b>Exchange</b> to narrow', '<b>Audit</b> both'], "Who approved it, which agent did it, with what authority?",
      [('Two Ways Agents Act', CP([dict(t='On behalf of a user', s='sub = user, act = agent', c='purple', items=['→ user’s permissions, narrowed', '✓ attribution to both', '→ e.g. assistant reads my claims'], foot=('TOKEN', 'delegated')), dict(t='Autonomously', s='agent’s own identity', c='teal', items=['→ agent’s own permissions', '⚠ keep them minimal', '→ e.g. nightly reconciliation'], foot=('TOKEN', 'agent'))]), 'purple', ['<b>Delegated</b>', '<b>Autonomous</b>', '<b>Both</b> logged', '<b>Minimal</b>'], "15.5 table."),
       ('Principles', CA([('OWN ID', 'Per agent', ['No shared accounts'], 'purple'), ('LEAST', 'Least privilege', ['Task scopes only'], 'teal'), ('SHORT', 'Short-lived', ['Minutes'], 'blue'), ('AUDIENCE', 'One service', ['No replay'], 'amber'), ('EXCHANGE', 'Narrow downstream', ['Never widen'], 'green'), ('JIT', 'Just-in-time', ['Elevate with approval'], 'red')], 3, ('RFC 8693 TOKEN EXCHANGE, ACTOR CLAIMS', 'Platforms: Entra Agent ID, AgentCore Identity, Agent Identity.', 'teal')), 'teal', ['<b>Own</b>', '<b>Least</b>', '<b>Short</b>', '<b>Exchange</b>'], "Standards-based."),
       ('Tokens That Say No', MX([('Result', 'green')], [('claims.read on claims-api', ['ALLOW (ana via agent)']), ('payments.read on claims-api', ['DENY: scope']), ('exchanged → payments.read', ['ALLOW']), ('exchanged → payments.write', ['DENY: cannot widen']), ('original token → payments-api', ['DENY: audience']), ('expired token', ['DENY: expired'])], 230, ('SIMULATED SIGNED TOKENS', '15.5 notebook.', 'red')), 'red', ['<b>Scope</b>', '<b>Audience</b>', '<b>Expiry</b>', '<b>No widening</b>'], "HMAC-signed claims.")],
      [('Shared service accounts', 'No attribution', 'Own identities'), ('Long-lived broad tokens', 'Max damage', 'Short, scoped'), ('Forwarding user tokens', 'Full rights everywhere', 'Exchange'), ('Self-elevation', 'Privilege abuse', 'JIT with approval'), ('Partial logs', 'Weak audit', 'Log user + agent')],
      ['<b>Own</b> ID', '<b>Scoped</b>', '<b>Exchange</b>', '<b>Audit</b>'], "Ask: could you prove who authorized a payment?"),
    M(6, 'LLM Gateway & Router', 'purple', 'Gateway', 'Why put one gateway in front of every model?',
      [('Functions', 'what it centralizes', 'purple'), ('Flow', 'one request', 'teal'), ('At scale', '3,000 requests', 'green')],
      ['One <b>entry point</b>', '<b>Route</b> by task, region', '<b>Budget</b> and redact', '<b>Fall back</b>, cache'], "One control point for model traffic.",
      [('What It Centralizes', MX([('Example', 'purple')], [('Authentication', ['Team keys; provider keys in a vault']), ('Routing', ['Task → model; sensitive → in-region']), ('Budgets', ['Per team, with hard stops']), ('Redaction', ['Emails, card numbers masked']), ('Cache + fallback', ['Repeats served; failover']), ('Logging', ['Cost, tokens, latency per team'])], 150, ('THE MCP GATEWAY DOES THE SAME FOR TOOLS', '12.6, 14.2.', 'purple')), 'purple', ['<b>Keys</b>', '<b>Route</b>', '<b>Budget</b>', '<b>Log</b>'], "15.6 table."),
       ('One Request', FL([('App', 'team key', 'blue'), ('Redact', 'PII masked', 'purple'), ('Cache', 'hit?', 'gray'), ('Route', 'task, region, budget', 'amber'), ('Model', 'or fallback', 'teal')], [['No provider', 'keys'], ['Before it', 'leaves'], ['Repeats', 'free'], ['Policy', 'first'], ['Allowed', 'alternatives']], ('POLICY BEFORE FALLBACK', 'Sensitive data only falls back to in-region models.', 'teal')), 'teal', ['<b>Redact</b>', '<b>Cache</b>', '<b>Route</b>', '<b>Fallback</b>'], "Simulated gateway."),
       ('3,000 Requests', BARS('OUTCOMES · 15.6 NOTEBOOK', [('cache hits', 1409, 'gray', '1,409'), ('small model', 855, 'teal', '855'), ('large EU model', 384, 'blue', '384'), ('blocked by budget', 325, 'red', '325 (marketing)'), ('fell back after failure', 30, 'amber', '30')], 1450, ('SENSITIVE TRAFFIC NEVER LEFT THE EU', 'Marketing stopped at its 0.50 budget.', 'green')), 'green', ['<b>Cache</b> 47%', '<b>Budget</b> held', '<b>Residency</b> held', '<b>Failover</b>'], "Random traffic.")],
      [('Keys in every app', 'Leaks, no control', 'One gateway'), ('Fallback ignores residency', 'Data leaves region', 'Filter first'), ('Shared caches', 'Cross-user leaks', 'Scope caches'), ('Hard stops on customers', 'Errors', 'Degrade gracefully'), ('Pattern redaction only', 'Missed PII', 'Combine methods')],
      ['<b>One</b> entry', '<b>Policy</b> first', '<b>Budgets</b>', '<b>Scope</b> caches'], "Ask: how many teams hold provider keys today?"),
    M(7, 'Governance, Risk & Compliance', 'amber', 'GRC', 'How do you govern AI across NIST, ISO 42001 and the EU AI Act?',
      [('Frameworks', 'three compared', 'amber'), ('Tiers', 'risk screen', 'purple'), ('Timeline', 'EU dates', 'blue')],
      ['<b>Inventory</b> first', '<b>Tier</b> by risk', '<b>One</b> control set', 'Know the <b>dates</b>'], "One control set can evidence all three.",
      [('Three Frameworks', MX([('Type', 'gray'), ('Structure', 'amber')], [('NIST AI RMF', ['Voluntary', 'Govern, Map, Measure, Manage']), ('ISO/IEC 42001', ['Certifiable', 'Management system + Annex A']), ('EU AI Act', ['Law', 'Risk tiers by use case'])], 140, ('NIST RELEASED A DRAFT 2.0 IN DEC 2026', 'Backward compatible; comments through 8 February 2027.', 'amber')), 'amber', ['<b>NIST</b>', '<b>ISO</b>', '<b>EU</b>', '<b>Map</b>'], "15.7 table."),
       ('Tier the Inventory', MX([('Tier', 'purple')], [('Credit-limit recommendation', ['HIGH (likely Annex III)']), ('Claims fraud triage', ['HIGH (likely Annex III)']), ('Customer chatbot', ['LIMITED (transparency)']), ('Marketing images', ['LIMITED (transparency)']), ('Policy search', ['MINIMAL'])], 220, ('LEGAL REVIEW DECIDES', 'A screen to prioritize controls, not a legal classification.', 'purple')), 'purple', ['<b>High</b>', '<b>Limited</b>', '<b>Minimal</b>', '<b>Legal</b> confirms'], "15.7 notebook."),
       ('EU AI Act After the Omnibus', MX([('Applies', 'blue')], [('Prohibitions', ['2 Feb 2025']), ('GPAI obligations, penalties', ['2 Aug 2025']), ('Most provisions, Art. 50', ['2 Aug 2026']), ('Synthetic-content marking', ['2 Dec 2026']), ('High-risk, Annex III', ['2 Dec 2027']), ('High-risk, Annex I', ['2 Aug 2028'])], 220, ('REGULATION 2026/1744 OF 8 JULY 2026', 'Annex III high-risk duties: 339 days from 28 Dec 2026.', 'blue')), 'blue', ['<b>Dec 2027</b>', '<b>Aug 2028</b>', 'Build <b>now</b>', 'Not <b>legal advice</b>'], "From FPF and law-firm analyses.")],
      [('No inventory', 'Unknown agents', 'Inventory + owners'), ('Parallel programs', 'Duplication', 'One control set'), ('Waiting for deadlines', '2027 rush', 'Build now'), ('Tiering by technology', 'Wrong tier', 'Tier by use case'), ('No legal review', 'Misclassification', 'Legal confirms')],
      ['<b>Inventory</b>', '<b>Tier</b>', '<b>Map</b>', '<b>Dates</b>'], "Ask: which of your agents are likely high-risk?"),
    M(8, 'FinOps for Agents', 'amber', 'FinOps', 'What does an agent really cost, and how do you cut it?',
      [('Unit cost', 'per completed task', 'amber'), ('Drivers', 'context growth', 'red'), ('Levers', '81% saved', 'green')],
      ['Cost per <b>completed task</b>', 'Find <b>drivers</b>', 'Pull <b>levers</b>', '<b>Re-check</b> quality'], "Input tokens dominate agent runs.",
      [('Cost per Step', BARS('COST PER STEP OF ONE RUN · 15.8 NOTEBOOK', [('plan (6k in)', 0.024, 'gray', '0.024'), ('search result (14k)', 0.047, 'gray', '0.047'), ('read 3 docs (38k)', 0.123, 'amber', '0.123'), ('draft (41k)', 0.137, 'red', '0.137'), ('self-check (42k)', 0.129, 'red', '0.129')], 0.15, ('0.459 PER RUN; 0.540 PER COMPLETED TASK', 'Every step re-sends a growing context.', 'amber')), 'amber', ['<b>Context</b> grows', '<b>Input</b> dominates', '<b>85%</b> success', '<b>Per task</b>'], "Illustrative prices."),
       ('The Levers', MX([('Saves on', 'green')], [('Small model for simple steps', ['price per token']), ('Prompt caching', ['repeated prefixes']), ('Trim tool outputs', ['input tokens']), ('Retrieve passages, not docs', ['input tokens']), ('Step budgets', ['runaway loops'])], 220, ('COMBINE THEM', 'Showback by team and use case gives owners the incentive.', 'green')), 'green', ['<b>Route</b>', '<b>Cache</b>', '<b>Trim</b>', '<b>Budget</b>'], "15.8 table."),
       ('81% Less per Run', BARS('MONTHLY COST AT 1M TASKS · 15.8 NOTEBOOK', [('before', 540, 'red', '~540,000'), ('after levers', 102, 'green', '~102,000')], 560, ('ONLY IF QUALITY HOLDS', 'Re-run evals: a cheaper agent that fails more costs more per completed task.', 'amber')), 'red', ['<b>0.459</b> → <b>0.087</b>', '<b>Volume</b> matters', '<b>Evals</b>', '<b>Forecast</b>'], "Same tasks.")],
      [('Cost per call', 'Hidden retries', 'Per completed task'), ('Cutting without evals', 'Worse agent', 'Re-run evals'), ('No owners', 'Surprise bills', 'Showback'), ('Whole documents', 'Token bloat', 'Passages'), ('No step caps', 'Runaway loops', 'Budgets')],
      ['<b>Per task</b>', '<b>Levers</b>', '<b>Quality</b>', '<b>Owners</b>'], "Ask: what is your cost per completed task?"),
    M(9, 'Responsible AI & Oversight', 'amber', 'Oversight', 'How much should an agent do on its own, and who watches?',
      [('Tiers', 'autonomy dial', 'amber'), ('Fairness', 'outcome screen', 'purple'), ('Kill switch', 'drill', 'red')],
      ['Tier <b>per action</b>', '<b>Meaningful</b> review', 'Monitor <b>fairness</b>', 'Test the <b>kill switch</b>'], "Autonomy is a dial, set per action.",
      [('Autonomy Tiers', MX([('Tier', 'amber')], [('Draft reply', ['3: act within limits']), ('Freeze card; refund < 500', ['2: act, human can undo']), ('Deny claim; change credit limit', ['0: suggest only'])], 220, ('IMPACT × REVERSIBILITY', 'High-impact, hard-to-reverse actions stay with people.', 'amber')), 'amber', ['<b>0</b> suggest', '<b>1</b> approve', '<b>2</b> undo', '<b>3</b> limits'], "15.9 notebook."),
       ('Fairness Screen', BARS('APPROVAL RATE BY GROUP · 15.9 NOTEBOOK', [('group A', 62.6, 'teal', '62.6%'), ('group B', 48.1, 'amber', '48.1%')], 70, ('RATIO 0.77 < 0.8: INVESTIGATE', 'A screening heuristic, not proof of bias; investigate with experts.', 'purple')), 'purple', ['<b>0.77</b> ratio', '<b>Investigate</b>', '<b>Continuous</b>', '<b>Experts</b>'], "Simulated outcomes."),
       ('Meaningful Oversight', CA([('EVIDENCE', 'Show sources', ['and uncertainty'], 'teal'), ('OVERRIDES', 'Measure them', ['near zero = rubber stamp'], 'amber'), ('CONTEST', 'Human route', ['for affected people'], 'purple'), ('KILL', 'Kill switch', ['stops, routes to people'], 'red')], 2, ('OVERSIGHT IN SUBSTANCE, NOT IN NAME', 'Reviewers need time and authority to say no.', 'amber')), 'red', ['<b>Evidence</b>', '<b>Overrides</b>', '<b>Contest</b>', '<b>Kill</b>'], "Drill on a schedule.")],
      [('Rubber-stamp review', 'Oversight in name', 'Evidence, authority'), ('Fairness once', 'Drift', 'Continuous'), ('Untested kill switch', 'Fails when needed', 'Drill'), ('No transparency', 'Distrust', 'Disclose AI use'), ('No contest route', 'Unfair outcomes stick', 'Human review')],
      ['<b>Tiers</b>', '<b>Review</b>', '<b>Fairness</b>', '<b>Kill</b>'], "Ask: when did you last test your kill switch?"),
    M(10, 'Reference Architecture', 'blue', 'Arch', 'What does one enterprise architecture for all agents look like?',
      [('Layers', 'channels to data', 'blue'), ('Rules', 'conformance', 'purple'), ('Report', 'CI check', 'red')],
      ['Draw the <b>layers</b>', 'Two <b>gateways</b>', 'Encode <b>rules</b>', 'Check in <b>CI</b>'], "Teams move fast inside safe boundaries.",
      [('The Layers', MX([('Chapters', 'gray')], [('Channels', ['14.4']), ('Agent runtime', ['12, 14']), ('LLM + tool gateways', ['15.6, 12.6, 12.7']), ('Knowledge, memory, data', ['6, 14.5']), ('Identity, policy', ['15.5, 14.3']), ('Observe, evaluate, govern', ['15.3, 18.1, 15.7'])], 200, ('CROSS-CUTTING CONTROLS EVERYWHERE', 'Identity, policy, traces and evals apply at every layer.', 'blue')), 'blue', ['<b>Channels</b>', '<b>Runtime</b>', '<b>Gateways</b>', '<b>Controls</b>'], "15.10 table."),
       ('Conformance Rules', CA([('OWNER', 'Named owner', [''], 'blue'), ('ID', 'Own identity', [''], 'purple'), ('TOOLS', 'Via tool gateway', [''], 'teal'), ('MODELS', 'Via LLM gateway', [''], 'teal'), ('EVALS', 'Eval suite', [''], 'amber'), ('TRACES', 'OTel export', [''], 'gray'), ('KILL', 'Kill switch', [''], 'red'), ('HIGH RISK', 'Human approval', [''], 'red')], 4, ('PAVED ROADS MAKE COMPLIANCE EASY', 'Templates with gateways, tracing and evals wired in.', 'purple')), 'purple', ['<b>Owner</b>', '<b>Gateways</b>', '<b>Evals</b>', '<b>Approval</b>'], "Encoded as checks."),
       ('A Conformance Report', MX([('Result', 'red')], [('claims-agent', ['CONFORMS']), ('policy-search', ['CONFORMS']), ('growth-bot', ['FAILS 7 rules: owner, identity, gateways, evals, traces, kill switch'])], 140, ('RUN IN CI AGAINST THE REGISTRY', 'Non-conforming agents cannot ship. 15.10 notebook.', 'red')), 'red', ['<b>2</b> conform', '<b>1</b> blocked', '<b>CI</b>', '<b>Registry</b>'], "Agents as data.")],
      [('Slides-only architecture', 'Ignored', 'Encode rules'), ('Too many mandates', 'Bypassed', 'Paved roads'), ('No registry', 'Unknown agents', 'Register all'), ('No exception process', 'Shadow agents', 'Documented exceptions'), ('Cloud-specific rules', 'Inconsistent', 'Controls, not products')],
      ['<b>Layers</b>', '<b>Rules</b>', '<b>CI</b>', '<b>Paved road</b>'], "Ask: would your agents pass these eight rules?"),
    M(11, 'AI Product Strategy', 'blue', 'Strategy', 'How do you justify, measure and scale an agent product?',
      [('Business case', 'NPV + sensitivity', 'blue'), ('Experiment', 'A/B readout', 'teal'), ('Loop', 'build-measure-learn', 'green')],
      ['Start from an <b>outcome</b>', 'Test <b>sensitivity</b>', '<b>Measure</b> with control', '<b>Update</b> the case'], "Fund the experiment before the rollout.",
      [('Sensitivity', BARS('3-YEAR NPV (m) · 15.11 NOTEBOOK', [('base: 70% adoption, 6 min', 6.23, 'teal', '6.23m'), ('adoption 40%', 3.21, 'amber', '3.21m'), ('3 minutes saved', 2.70, 'amber', '2.70m'), ('both pessimistic', 1.19, 'red', '1.19m')], 6.5, ('ADOPTION AND TIME SAVED DOMINATE', 'Model cost barely moves the answer.', 'blue')), 'blue', ['<b>Adoption</b>', '<b>Minutes</b>', '<b>Ramps</b>', '<b>Sensitivity</b>'], "Illustrative."),
       ('The Pilot Readout', MX([('Result', 'teal')], [('Control', ['14.2 min per case']), ('Assisted', ['12.8 min per case']), ('Saving', ['1.37 min (95% CI 0.80–1.93), z = 4.8'])], 140, ('REAL, BUT FAR BELOW THE 6 MINUTES ASSUMED', 'Update the case before scaling. 15.11 notebook.', 'teal')), 'teal', ['<b>Control</b> group', '<b>CI</b>', '<b>Significant</b>', '<b>Smaller</b>'], "400 vs 400."),
       ('Build, Measure, Learn', FL([('Hypothesis', 'outcome', 'blue'), ('Case', 'sensitivity', 'amber'), ('Pilot', 'control', 'teal'), ('Effect', 'with CI', 'purple'), ('Decide', 'scale, change, stop', 'green')], [['Owner,', 'metric'], ['What', 'matters'], ['A/B'], ['Guardrails', 'too'], ['Update', 'the case']], ('GUARDRAIL METRICS ALONGSIDE THE NORTH STAR', 'Quality, complaints and safety must not fall.', 'green')), 'green', ['<b>Hypothesis</b>', '<b>Pilot</b>', '<b>Effect</b>', '<b>Decide</b>'], "Portfolio thinking.")],
      [('Technology first', 'No owner', 'Outcome first'), ('Untested assumptions', 'Collapse at scale', 'Measure early'), ('North star only', 'Hidden harm', 'Guardrails'), ('Peeking, short tests', 'False wins', 'Plan the test'), ('Never stopping projects', 'Waste', 'Portfolio reviews')],
      ['<b>Outcome</b>', '<b>Measure</b>', '<b>Guardrails</b>', '<b>Decide</b>'], "Ask: what did your last pilot actually measure?"),
    dict(id=12, name='Wrap-up', c='gray', slides=[
        S(title='Phase 15 in One Slide', svg=lambda: t_cards([('15.1', 'Version, canary', '', 'teal'), ('15.2', 'Test in layers', '', 'teal'), ('15.3', 'SLOs, burn, drift', '', 'teal'), ('15.4', 'Ten agentic risks', '', 'purple'), ('15.5', 'Delegated tokens', '', 'purple'), ('15.6', 'One gateway', '', 'purple'), ('15.7', 'One control set', '', 'amber'), ('15.8', 'Cost per task', '', 'amber'), ('15.9', 'Autonomy per action', '', 'amber'), ('15.10', 'Rules in CI', '', 'blue'), ('15.11', 'Measure, learn', '', 'blue')], cols=4, cls='ts'), acc='amber', bullets=['Eleven <b>ideas</b>', 'Plain-Python <b>labs</b>', 'Each has a <b>quiz</b>', 'Next: <b>Phase 16</b>'], notes="One idea per chapter."),
        S(title='Mini Project: A Production-Readiness Pack', svg=lambda: t_flow([('1 · Inventory', 'one agent', 'blue'), ('2 · Threats', 'ASI01–10', 'purple'), ('3 · SLOs', 'and alerts', 'teal'), ('4 · Controls', 'mapped', 'amber'), ('5 · Case', 'with pilot', 'green')], details=[['Owner, tier,', 'identity'], ['15.4'], ['15.3'], ['15.7 crosswalk'], ['15.11']], banner=('MINI PROJECT · ABOUT 6 HOURS', 'Assemble the pack a risk committee would need to approve one agent for production.', 'amber')), acc='amber', bullets=['<b>Inventory</b>', '<b>Threats</b>', '<b>SLOs</b>', '<b>Case</b>'], notes="Use with 18.0's checklist."),
        S(title='What’s Next', svg=lambda: t_cards([('PRACTICE', 'Run the 11 notebooks', ['Plain Python'], 'teal'), ('NEXT', 'Phase 16 domains', ['Finance, health, telecom'], 'amber'), ('REVISIT', '18.0 checklist', ['Production ready'], 'gray')], cols=3, banner=('YOU CAN NOW', 'Operate, secure, govern and justify agents in production.', 'green')), acc='green', bullets=['Run the <b>notebooks</b>', 'Read <b>Phase 16</b>', 'Revisit <b>18.0</b>', 'Press <b>M</b>'], notes="Phase 16 applies everything to specific industries."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

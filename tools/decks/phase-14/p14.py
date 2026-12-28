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
    for i, (t, c) in enumerate([('Google Cloud', 'teal'), ('AWS', 'teal'), ('Microsoft', 'teal'), ('Oracle', 'teal')]):
        y = 20 + i * 72
        g.append(box(20, y, 180, 52, c, [(t, 'tb')]))
        g.append(arrow(200, y + 26, 330, 160, c))
    g.append(box(330, 120, 180, 80, 'blue', [('Matrix', 'tb'), ('per workload', 'ts')]))
    g.append(arrow(510, 160, 600, 160, 'blue'))
    g.append(box(600, 120, 200, 80, 'purple', [('Gated decision', 'tb'), ('portable core', 'ts')]))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01', 'Why platforms', '', 'amber'), ('M02', 'Google Cloud', '', 'teal'), ('M03', 'AWS', '', 'teal'), ('M04', 'Microsoft', '', 'teal'),
            ('M05', 'Oracle', '', 'teal'), ('M06', 'Other platforms', '', 'blue'), ('M07', 'Matrix', '', 'blue'), ('M08', 'Portability', '', 'purple'),
            ('M09', 'Choosing', '', 'purple'), ('M10', 'Wrap-up', 'mini project', 'gray'), ('★', 'Every module', 'overview → 3 slides → top 5', 'red')]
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
        S(kind='title', notes="Phase 14 surveys the platforms enterprises build agents on, and how to choose among them."),
        S(title='Phase 14 Map: 11 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="Notebooks need no cloud account."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'A <b>snapshot</b>: December 2026', 'Check <b>release stage</b>', '<b>Re-check</b> docs'], notes="Platforms change several times a year."),
    ]),
    M(1, 'Why Platforms Matter', 'amber', 'Why', 'What does a platform give an enterprise agent system?',
      [('Layers', 'eleven of them', 'amber'), ('Effort', 'build vs configure', 'gray'), ('Yours', 'what stays', 'purple')],
      ['List the <b>layers</b>', 'Know what is <b>provided</b>', 'Know what stays <b>yours</b>', 'Reuse the <b>landing zone</b>'], "The model is the easy part.",
      [('The Layers', MX([('Covered in', 'gray')], [('Models', ['3.7, 13.13']), ('Runtime + tools', ['8–12, 12.6']), ('Memory + retrieval', ['6, 8.5']), ('Identity + policy', ['15.4, 15.5']), ('Observe + evaluate', ['12.8, 18.1']), ('Residency + network', ['15.7'])], 190, ('A PRODUCTION AGENT NEEDS ALL OF THEM', 'Platforms bundle them with enterprise security and contracts.', 'amber')), 'amber', ['<b>Runtime</b>', '<b>Identity</b>', '<b>Policy</b>', '<b>Observe</b>'], "14.1 table."),
       ('Build vs Configure', BARS('ENGINEER-WEEKS FOR 11 LAYERS · 14.1 NOTEBOOK', [('build yourself', 78, 'red', '78 weeks'), ('configure a platform', 20, 'green', '20 weeks (74% less)')], 80, ('BIGGEST SAVINGS: IDENTITY, POLICY, RUNTIME', 'Illustrative; before ongoing operations.', 'gray')), 'gray', ['<b>78</b> vs <b>20</b>', 'Hard layers', 'Not the model', '<b>Illustrative</b>'], "Rough estimates."),
       ('What Stays Yours', CA([('USE CASE', 'Framing, metrics', [''], 'amber'), ('DATA', 'Quality, permissions', [''], 'blue'), ('EVALS', 'Sets and gates', [''], 'teal'), ('APPROVALS', 'Who signs off', [''], 'purple'), ('REGULATION', 'Docs, model risk', [''], 'red'), ('COST', 'Ownership', [''], 'gray')], 3, ('SHARED RESPONSIBILITY', 'The platform secures services; you configure, evaluate and document.', 'purple')), 'purple', ['<b>Use case</b>', '<b>Data</b>', '<b>Evals</b>', '<b>Approvals</b>'], "Never delegated.")],
      [('Choosing by model', 'Missing layers later', 'Compare all layers'), ('Platform owns compliance', 'Gaps', 'Map responsibilities'), ('Rebuilding layers', 'Months lost', 'Configure first'), ('Previews as GA', 'Support surprises', 'Check release stage'), ('Ignoring contracts', 'Data-use risk', 'Review terms')],
      ['<b>Layers</b>', '<b>Configure</b>', '<b>Yours</b>', '<b>Terms</b>'], "Ask: which layers would you build?"),
    M(2, 'Google Cloud', 'teal', 'Google', 'How does Google Cloud build and govern agents?',
      [('Platform', 'four areas', 'teal'), ('Governance', 'identity, registry, gateway', 'purple'), ('Simulation', 'gateway decisions', 'green')],
      ['Know <b>Agent Platform</b>', 'Build with <b>ADK</b>', 'Govern with <b>identity</b>', 'Use <b>Gemini Enterprise</b>'], "Vertex AI evolved into Gemini Enterprise Agent Platform (April 2026).",
      [('Gemini Enterprise Agent Platform', MX([('Selected components', 'teal')], [('Build', ['Agent Studio, ADK, Agent Garden']), ('Scale', ['Agent Runtime, Memory Bank, Sandbox']), ('Govern', ['Agent Identity, Registry, Gateway, Model Armor']), ('Optimize', ['Simulation, Evaluation, Observability, Optimizer']), ('Models', ['Model Garden: 200+ incl. Gemini, Gemma, Claude'])], 130, ('ALL VERTEX AI ROADMAP NOW SHIPS HERE', 'MCP and A2A supported; AP2 for agent payments.', 'teal')), 'teal', ['<b>Build</b>', '<b>Scale</b>', '<b>Govern</b>', '<b>Optimize</b>'], "From Google's April 2026 announcement."),
       ('Identity, Registry, Gateway', FL([('Agent', 'own identity', 'teal'), ('Gateway', 'checks', 'purple'), ('Registry', 'allowed calls', 'blue'), ('Tool / agent', 'MCP · A2A', 'teal'), ('Traces', 'audit', 'green')], [['Cryptographic', 'ID per agent'], ['Policy +', 'Model Armor'], ['Agents, tools,', 'skills'], ['Only if', 'registered'], ['Which agent', 'did what']], ('ANSWERS THE AUDITOR’S QUESTION', 'Which agent did what, and was it allowed?', 'purple')), 'purple', ['<b>Identity</b>', '<b>Registry</b>', '<b>Gateway</b>', '<b>Traces</b>'], "The governance core."),
       ('Gateway Decisions', MX([('Decision', 'green')], [('policy_search', ['ALLOW']), ('fraud-checker (agent)', ['ALLOW']), ('sanctions_screen', ['DENY: not in registry']), ('injection in payload', ['DENY: injection screen']), ('forged identity', ['DENY: unverified'])], 200, ('SIMULATED IN PLAIN PYTHON', 'HMAC identity, dictionary registry. 14.2 notebook.', 'green')), 'green', ['<b>2</b> allowed', '<b>3</b> denied', '<b>Logged</b>', 'No <b>gaps</b>'], "Spec maps fully.")],
      [('Shared service accounts', 'No attribution', 'One identity per agent'), ('Tools outside gateway', 'Policy bypass', 'Route all calls'), ('Previews in production', 'Surprises', 'Check stage'), ('Data permissions in agent only', 'Leaks', 'Set them in BigQuery'), ('No evals', 'Unknown quality', 'Agent Evaluation, 18.1')],
      ['<b>Identity</b>', '<b>Gateway</b>', '<b>Registry</b>', '<b>Evals</b>'], "Ask: who can call your fraud agent?"),
    M(3, 'AWS', 'teal', 'AWS', 'How does AWS run and govern agents?',
      [('Bedrock + AgentCore', 'the split', 'teal'), ('Cedar policy', 'permit / forbid', 'purple'), ('Decisions', 'refund rules', 'green')],
      ['<b>Bedrock</b> for models', '<b>AgentCore</b> for agents', '<b>Cedar</b> policies', 'Any <b>framework</b>'], "Framework-agnostic agent infrastructure.",
      [('AgentCore Services', MX([('What it does', 'teal')], [('Runtime / harness', ['Run agents; harness GA June 2026']), ('Gateway', ['APIs, Lambda, MCP as tools']), ('Memory', ['Short and long term']), ('Identity', ['Agent and user, OAuth']), ('Policy', ['Cedar rules, GA March 2026']), ('Observability / Evals', ['CloudWatch, OTel; Evals GA March 2026'])], 170, ('ANY FRAMEWORK, ANY MODEL', 'LangGraph, CrewAI, ADK, OpenAI Agents SDK, Strands.', 'teal')), 'teal', ['<b>Runtime</b>', '<b>Gateway</b>', '<b>Identity</b>', '<b>Policy</b>'], "From AWS announcements."),
       ('Cedar in One Slide', CP([dict(t='permit', s='allow when…', c='green', items=['→ principal, action, resource', '→ optional conditions', '✓ needed to allow anything'], foot=('DEFAULT', 'deny')), dict(t='forbid', s='deny when…', c='red', items=['✗ overrides any permit', '→ sanctions, guests, limits', '✓ deterministic, auditable'], foot=('ALWAYS', 'wins'))], ('LIMITS OUTSIDE THE MODEL', 'Policies apply to every tool call, whatever the prompt says.', 'purple')), 'purple', ['<b>Permit</b>', '<b>Forbid</b> wins', 'Default <b>deny</b>', '<b>Versioned</b>'], "AgentCore Policy."),
       ('Refund Rules', MX([('Decision', 'green')], [('claim_lookup', ['ALLOW']), ('refund 800, DE', ['ALLOW']), ('refund 7,500', ['DENY: no permit → approval path']), ('refund 300, country XX', ['DENY: forbid']), ('guest user', ['DENY: forbid'])], 190, ('SIMULATED CEDAR-STYLE EVALUATOR', '14.3 notebook.', 'green')), 'green', ['<b>Limits</b>', '<b>Sanctions</b>', '<b>Guests</b>', '<b>Approval</b> path'], "Plain Python.")],
      [('Limits in prompts', 'Talked past', 'Policy outside model'), ('Broad permits', 'Over-reach', 'Narrow permits'), ('Runtime per team', 'Inconsistent', 'Standardize'), ('Untested policies', 'Outages or leaks', 'Test like code'), ('Region assumptions', 'Missing features', 'Check regional list')],
      ['<b>Bedrock</b>', '<b>AgentCore</b>', '<b>Cedar</b>', '<b>Test</b>'], "Ask: which limits live in your prompts today?"),
    M(4, 'Microsoft', 'teal', 'Microsoft', 'How does Microsoft build and protect agents?',
      [('Stack', 'Foundry to Copilot', 'teal'), ('Four points', 'guardrails', 'purple'), ('Injection', 'caught where?', 'red')],
      ['Know <b>Foundry</b>', 'Guard <b>four points</b>', '<b>Entra</b> identities', 'Pick the <b>surface</b>'], "Most enterprises already run Microsoft 365 and Entra.",
      [('The Stack', MX([('Microsoft service', 'teal')], [('Models', ['Foundry Models, model router']), ('Agents', ['Foundry Agent Service, hosted agents']), ('Tools', ['Toolboxes (MCP), A2A tool, computer use']), ('Identity', ['Microsoft Entra Agent ID']), ('Operate', ['Tracing, evaluations, Insights, Optimizer']), ('Surfaces', ['Agent Framework, Copilot Studio, M365 Copilot'])], 130, ('IGNITE 2026: MANY FEATURES IN PREVIEW', 'Check release stage per feature.', 'teal')), 'teal', ['<b>Foundry</b>', '<b>Agent Service</b>', '<b>Entra</b>', '<b>Surfaces</b>'], "From Microsoft's Ignite posts."),
       ('Four Intervention Points', FL([('Prompt', 'check 1', 'blue'), ('Tool call', 'check 2', 'purple'), ('Tool response', 'check 3', 'red'), ('Output', 'check 4', 'purple'), ('User', 'answer', 'green')], [['PII,', 'jailbreaks'], ['Arguments,', 'allow-list'], ['Hidden', 'instructions'], ['PII,', 'policy'], ['Safe', 'answer']], ('GUARDRAILS AT THE AGENT LEVEL', 'Foundry applies them to tool calls and tool responses too.', 'purple')), 'purple', ['<b>Prompt</b>', '<b>Tool call</b>', '<b>Tool response</b>', '<b>Output</b>'], "Formerly content filters."),
       ('Where Injection Is Caught', MX([('Result', 'red')], [('Clean question, clean doc', ['OK']), ('Card number in prompt', ['BLOCK at prompt']), ('Clean question, injected doc', ['BLOCK at tool response'])], 220, ('THE USER DID NOTHING WRONG', 'Only the tool-response check catches injected documents. 14.4 notebook.', 'red')), 'red', ['<b>Prompt</b> PII', '<b>Doc</b> injection', '<b>Tool response</b>', 'Test <b>all</b>'], "Simulated guardrails.")],
      [('Prompt/output only', 'Doc injections', 'Screen tool responses'), ('Agents as full users', 'Over-privilege', 'Own Entra identities'), ('Unreviewed Copilot Studio agents', 'Sprawl', 'Environment policies'), ('Over-shared SharePoint', 'Over-shared answers', 'Fix permissions'), ('Previews in production', 'Support gaps', 'Check stage')],
      ['<b>Four</b> points', '<b>Entra</b>', '<b>Permissions</b>', '<b>Surface</b>'], "Ask: do you screen tool responses?"),
    M(5, 'Oracle', 'teal', 'Oracle', 'Why put agents inside the database?',
      [('Stack', 'AI Database 26ai', 'teal'), ('Security', 'rules at the source', 'purple'), ('One query', 'three users', 'green')],
      ['Bring agents to <b>data</b>', 'Rules in the <b>database</b>', 'Use the <b>MCP server</b>', 'Add <b>evals</b>'], "Security that does not depend on the agent behaving.",
      [('The Stack', MX([('Oracle service', 'teal')], [('Models', ['OCI Generative AI, dedicated clusters']), ('Agents', ['OCI Enterprise AI; Select AI Agent; Agent Factory']), ('Tools', ['Autonomous AI Database MCP Server']), ('Memory', ['Unified Memory Core, AI Vector Search']), ('Security', ['Deep Data Security, Private AI Containers']), ('Deploy', ['OCI, sovereign, Cloud@Customer, other clouds'])], 120, ('MARCH 2026: AGENTIC AI DATABASE FEATURES', 'Agent Factory runs as a container in public clouds or on-premises.', 'teal')), 'teal', ['<b>In-database</b>', '<b>MCP</b>', '<b>Memory</b>', '<b>Portable</b> factory'], "From Oracle's announcement."),
       ('Rules at the Source', CP([dict(t='In-database agent', s='rules where data lives', c='green', items=['✓ no data copies', '✓ user rules enforced', '✓ injection cannot widen access'], foot=('BEST WHEN', 'system of record')), dict(t='Copied data store', s='rules re-implemented', c='red', items=['⚠ second copy to secure', '⚠ rules may drift', '⚠ stale data'], foot=('RISK', 'leakage'))]), 'purple', ['<b>No copies</b>', '<b>User rules</b>', '<b>Live</b> data', 'Less <b>drift</b>'], "Deep Data Security."),
       ('One Query, Three Users', MX([('Rows the agent sees', 'green')], [('ana (customer)', ['her accounts only: 1,500']), ('lee (north manager)', ['north branch: ana, mei']), ('ops (auditor)', ['all, incl. ivan 9,800'])], 190, ('THE DATABASE DECIDED', 'Same agent SQL; SQLite views play the access rules. 14.5 notebook.', 'green')), 'green', ['<b>Same</b> SQL', '<b>Different</b> rows', '<b>Rules</b> decide', '<b>Evals</b>: yours'], "Real SQLite.")],
      [('Copying data for agents', 'Weaker copy', 'Query in place'), ('One powerful DB account', 'Everyone sees all', 'Propagate identity'), ('Unbounded agent SQL', 'Cost, scope', 'Limit privileges'), ('No evaluation', 'Unknown quality', 'Add 18.1 evals'), ('On-prem = no governance', 'Drift', 'Change control')],
      ['<b>In place</b>', '<b>Identity</b>', '<b>Limits</b>', '<b>Evals</b>'], "Ask: where is your system of record?"),
    M(6, 'Other Platforms', 'blue', 'Others', 'Where else do enterprise agents run?',
      [('Map', 'data and apps', 'blue'), ('Connect', 'MCP, A2A', 'teal'), ('Govern', 'one inventory', 'purple')],
      ['Know the <b>others</b>', 'Agents near <b>work</b>', '<b>Connect</b> them', '<b>One</b> inventory'], "Avoid an unmanaged second agent estate.",
      [('A Map', MX([('Agents near', 'blue'), ('Users', 'gray')], [('Databricks', ['Lakehouse', 'Data teams']), ('Snowflake', ['Warehouse', 'Analysts']), ('Salesforce Agentforce', ['CRM', 'Sales, service']), ('ServiceNow', ['IT, HR workflows', 'Service desks']), ('SAP Joule', ['ERP', 'Finance']), ('IBM watsonx Orchestrate', ['Hybrid systems', 'Regulated firms'])], 180, ('AGENTS LIVE WHERE WORK LIVES', 'Start there, then connect.', 'blue')), 'blue', ['<b>Data</b> platforms', '<b>App</b> platforms', '<b>Specialists</b>', '<b>Fit</b>'], "14.6 map."),
       ('Connect Them', FL([('App agents', 'CRM, ITSM', 'blue'), ('A2A', 'agent calls', 'teal'), ('Main platform', 'orchestrator', 'teal'), ('MCP', 'data, tools', 'teal'), ('Shared controls', 'ID, logs', 'purple')], [['Built in', 'apps'], ['Across', 'platforms'], ['Your cloud'], ['Data', 'platforms'], ['One', 'inventory']], ('PROTOCOLS PREVENT ISLANDS', 'Federate identity; send all traces to one backend.', 'teal')), 'teal', ['<b>A2A</b>', '<b>MCP</b>', '<b>Identity</b>', '<b>Traces</b>'], "12.6 and 12.7."),
       ('Questions for Any Platform', CA([('MCP / A2A', 'Protocols?', [''], 'teal'), ('IDENTITY', 'Our IdP?', [''], 'purple'), ('OTEL', 'Export traces?', [''], 'blue'), ('DATA', 'Where processed?', [''], 'amber'), ('GA', 'Release stage?', [''], 'gray'), ('RETIRE', 'Inventory, retire?', [''], 'red')], 3, ('GOVERN THEM LIKE EVERY OTHER AGENT', 'Same policies, same evals, same inventory.', 'purple')), 'purple', ['<b>Protocols</b>', '<b>Identity</b>', '<b>Traces</b>', '<b>Lifecycle</b>'], "Ask every vendor.")],
      [('Ignoring app agents', 'Shadow estate', 'Inventory them'), ('Rebuilding app features', 'Slow', 'Use built-ins'), ('No interop plan', 'Islands', 'MCP + A2A'), ('Separate logs', 'No single view', 'One OTel backend'), ('Granting access via agents', 'High risk', 'Keep approvals')],
      ['<b>Near work</b>', '<b>Connect</b>', '<b>Inventory</b>', '<b>Govern</b>'], "Ask: how many agent platforms do you already have?"),
    M(7, 'Comparison Matrix', 'blue', 'Matrix', 'How do the four platforms compare?',
      [('Matrix', 'six rows', 'blue'), ('Estate', 'data gravity', 'amber'), ('Strengths', 'and watch-outs', 'teal')],
      ['Read the <b>matrix</b>', 'Overlay your <b>estate</b>', 'Choose per <b>workload</b>', '<b>Date</b> it'], "Same layers, different emphases.",
      [('The Matrix', MX([('Google', 'teal'), ('AWS', 'teal'), ('Microsoft', 'teal'), ('Oracle', 'teal')], [('Platform', ['Agent Platform', 'Bedrock + AgentCore', 'Foundry', 'OCI + AI DB']), ('Build', ['ADK, Studio', 'Any, Strands', 'Agent Fwk, Copilot Studio', 'Agent Factory']), ('Govern', ['Identity, Gateway', 'Cedar Policy', 'Entra, guardrails', 'Deep Data Security']), ('Users', ['Gemini Enterprise', 'Quick Suite', 'M365 Copilot', 'Fusion apps'])], 100, ('DECEMBER 2026', 'All support MCP, private networking, CMK and residency options.', 'blue')), 'blue', ['<b>Platform</b>', '<b>Build</b>', '<b>Govern</b>', '<b>Users</b>'], "14.7 matrix."),
       ('Match Your Estate', MX([('Matches', 'amber')], [('Microsoft', ['analytics (Fabric), staff (M365)']), ('Oracle', ['core banking (AI Database)']), ('Google Cloud', ['nothing']), ('AWS', ['nothing'])], 150, ('DATA GRAVITY AND IDENTITY DECIDE', 'Likely: Foundry for staff and analytics agents, in-database agents for core banking.', 'amber')), 'amber', ['<b>Estate</b> first', '<b>Two</b> platforms', '<b>A2A</b> between', '<b>One</b> inventory'], "14.7 notebook."),
       ('Strengths and Watch-outs', MX([('Strength', 'green'), ('Watch for', 'red')], [('Google Cloud', ['Integrated agent platform', 'Release stages']), ('AWS', ['Any framework, Cedar', 'Many services to assemble']), ('Microsoft', ['M365, Entra identity', 'Overlapping surfaces']), ('Oracle', ['Agents in the database', 'Narrower model choice'])], 140, ('EVERY PLATFORM IS STRONG SOMEWHERE', 'Match strengths to workloads.', 'teal')), 'teal', ['<b>Google</b>', '<b>AWS</b>', '<b>Microsoft</b>', '<b>Oracle</b>'], "Balanced view.")],
      [('Features over estate', 'Far from data', 'Data gravity first'), ('Undated matrix', 'Stale', 'Date it'), ('One platform for all', 'Poor fit', 'Per workload'), ('Ignoring identity', 'Hard integration', 'Existing IdP'), ('Marketing as evidence', 'Bad choice', 'Proofs of concept')],
      ['<b>Estate</b>', '<b>Per workload</b>', '<b>Date</b>', '<b>Evidence</b>'], "Ask: where does your data already live?"),
    M(8, 'Portability', 'purple', 'Portable', 'How do you keep options open?',
      [('What moves', 'and what does not', 'purple'), ('Adapters', 'neutral core', 'teal'), ('Exit cost', 'rework dominates', 'gray')],
      ['Keep a <b>portable core</b>', 'Use <b>adapters</b>', '<b>Open</b> standards', 'Plan the <b>exit</b>'], "Regulators ask for exit plans.",
      [('What Moves', CP([dict(t='Portable', s='keep these neutral', c='green', items=['✓ agent code, prompts, evals', '✓ tools as MCP, agents via A2A', '✓ OpenTelemetry traces'], foot=('COST TO MOVE', 'low')), dict(t='Platform-specific', s='adopt deliberately', c='amber', items=['⚠ managed runtimes, memory', '⚠ identity and policy config', '⚠ vendor-only tools'], foot=('COST TO MOVE', 'high'))]), 'purple', ['<b>Code</b>', '<b>MCP</b>, A2A', '<b>OTel</b>', '<b>Deliberate</b> lock-in'], "14.8 table."),
       ('A Neutral Core', FL([('Agent logic', 'neutral API', 'teal'), ('Adapter A', 'cloud A', 'blue'), ('Adapter B', 'cloud B', 'blue'), ('MCP tools', 'portable', 'teal'), ('OTel', 'one backend', 'green')], [['No vendor', 'SDK here'], ['Translate'], ['Translate'], ['Any cloud'], ['Same traces']], ('SAME AGENT, THREE PROVIDERS', 'Only adapters changed. 14.8 notebook.', 'teal')), 'teal', ['<b>Interface</b>', '<b>Adapters</b>', '<b>Tools</b>', '<b>Traces</b>'], "Federated identity too."),
       ('Exit Cost', BARS('EXIT COST: 50 TB EGRESS + REWORK · 14.8 NOTEBOOK', [('1 proprietary component', 40, 'green', '40,096'), ('4 components', 148, 'amber', '148,096'), ('8 components', 292, 'red', '292,096')], 300, ('REWORK DOMINATES; EGRESS IS ~4,100', 'Each vendor-only component should earn its lock-in.', 'gray')), 'gray', ['<b>Egress</b> small', '<b>Rework</b> big', '<b>Count</b> components', '<b>Test</b> exits'], "Illustrative.")],
      [('SDK calls everywhere', 'Rewrite to move', 'Adapters'), ('Portability everywhere', 'Weak systems', 'Deliberate edges'), ('No exit plan', 'Regulatory finding', 'Document and test'), ('Separate trace stores', 'No single view', 'One backend'), ('Untested failover', 'Fails when needed', 'Quarterly tests')],
      ['<b>Core</b>', '<b>Adapters</b>', '<b>Standards</b>', '<b>Exit</b>'], "Ask: what would leaving your platform cost?"),
    M(9, 'Choosing a Hyperscaler', 'purple', 'Choose', 'How do you make a defensible platform choice?',
      [('Framework', 'six steps', 'purple'), ('Scores', 'a bank example', 'teal'), ('Sensitivity', 'robust winner', 'green')],
      ['<b>Gate</b> first', '<b>Weights</b> before scores', 'Test <b>sensitivity</b>', '<b>Prove</b> and record'], "Decisions that last years need evidence.",
      [('Six Steps', FL([('Gates', 'pass / fail', 'red'), ('Score', 'evidence', 'teal'), ('Sensitivity', '±0.1', 'amber'), ('Prove', 'PoC + evals', 'purple'), ('Record', 'review date', 'green')], [['Residency,', 'certs, network'], ['Weights', 'agreed first'], ['Does the', 'winner hold?'], ['Real', 'workload'], ['Yearly', 'review']], ('GATE, SCORE, TEST, PROVE, RECORD', 'Weights are agreed before anyone scores.', 'purple')), 'purple', ['<b>Gates</b>', '<b>Weights</b>', '<b>Test</b>', '<b>Prove</b>'], "14.9 framework."),
       ('A Microsoft-Heavy Bank', BARS('WEIGHTED SCORES (ILLUSTRATIVE) · 14.9 NOTEBOOK', [('Microsoft', 4.40, 'teal', '4.40'), ('AWS', 4.20, 'blue', '4.20'), ('Google Cloud', 3.30, 'gray', '3.30'), ('Oracle', 3.20, 'gray', '3.20')], 5, ('ESTATE FIT AND SKILLS DROVE IT', 'A Google-heavy retailer would score very differently.', 'teal')), 'teal', ['<b>4.40</b> top', 'Close <b>second</b>', 'Your <b>evidence</b>', 'Your <b>weights</b>'], "All four passed gates."),
       ('Is the Winner Robust?', CA([('12 / 12', 'Weight variations won', ['Microsoft'], 'green'), ('IF NOT', 'Winner flips', ['Gather more evidence'], 'amber'), ('THEN', 'Proof of concept', ['Evals, security, cost'], 'purple')], 3, ('ROBUST CHOICES SURVIVE REASONABLE WEIGHTS', 'Fragile ones need evidence, not debate.', 'green')), 'green', ['<b>Robust</b>', '<b>Fragile</b>?', '<b>PoC</b>', '<b>Record</b>'], "Sensitivity test.")],
      [('Scoring before weights', 'Tuned to favorite', 'Weights first'), ('No evidence', 'Opinions', 'Cite PoC, reviews'), ('No gates', 'Blocked later', 'Gate first'), ('No sensitivity test', 'Fragile choice', '±0.1 test'), ('No review date', 'Stale', 'Yearly review')],
      ['<b>Gate</b>', '<b>Weigh</b>', '<b>Test</b>', '<b>Record</b>'], "Ask: would your choice survive a ±0.1 weight change?"),
    dict(id=10, name='Wrap-up', c='gray', slides=[
        S(title='Phase 14 in One Slide', svg=lambda: t_cards([('14.1', 'Eleven layers', '', 'amber'), ('14.2', 'Identity + gateway', '', 'teal'), ('14.3', 'Cedar policy', '', 'teal'), ('14.4', 'Four guard points', '', 'teal'), ('14.5', 'Rules in the DB', '', 'teal'), ('14.6', 'Agents near work', '', 'blue'), ('14.7', 'Estate first', '', 'blue'), ('14.8', 'Portable core', '', 'purple'), ('14.9', 'Gate, score, prove', '', 'purple')], cols=5, cls='ts'), acc='amber', bullets=['Nine <b>ideas</b>', 'Simulated <b>patterns</b>', 'Each has a <b>quiz</b>', 'Next: <b>Phase 15</b>'], notes="One idea per chapter."),
        S(title='Mini Project: A Platform Decision Record', svg=lambda: t_flow([('1 · Spec', 'portable', 'blue'), ('2 · Map', 'four platforms', 'teal'), ('3 · Gate', 'requirements', 'red'), ('4 · Score', 'weights', 'amber'), ('5 · Record', 'decision', 'green')], details=[['14.1', 'components'], ['14.2–14.5', 'notebooks'], ['Residency,', 'network'], ['14.9', 'sensitivity'], ['Review', 'date']], banner=('MINI PROJECT · ABOUT 4 HOURS', 'Write a one-page platform decision record for a real workload, with gaps and an exit note.', 'amber')), acc='amber', bullets=['<b>Spec</b>', '<b>Map</b>', '<b>Gate</b>', '<b>Record</b>'], notes="Useful for architecture boards."),
        S(title='What’s Next', svg=lambda: t_cards([('PRACTICE', 'Run the 9 notebooks', ['No cloud account'], 'teal'), ('NEXT', 'Phase 15 AgentOps', ['Operate and govern'], 'amber'), ('CHECK', 'Provider docs', ['Release stages change'], 'gray')], cols=3, banner=('YOU CAN NOW', 'Compare agent platforms on substance, and choose and document one defensibly.', 'green')), acc='green', bullets=['Run the <b>notebooks</b>', 'Read <b>Phase 15</b>', 'Check <b>docs</b>', 'Press <b>M</b>'], notes="Phase 15 covers AgentOps and governance."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

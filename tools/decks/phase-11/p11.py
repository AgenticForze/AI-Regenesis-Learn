"""Phase 11 deck — multi-agent systems (M00–M09)."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    g.append(box(330, 20, 160, 60, 'amber', [('Orchestrator', 'tb'), ('briefs, checks', 'ts')]))
    for i, (t, c) in enumerate([('Screener', 'teal'), ('Analyst', 'teal'), ('Media', 'teal')]):
        x = 110 + i * 220
        g.append(box(x, 140, 160, 56, c, [(t, 'tb'), ('scoped role', 'ts')]))
        g.append(arrow(410, 80, x + 80, 140, 'amber'))
    g.append(box(250, 250, 320, 56, 'purple', [('Shared state · votes · leases', 'tb')]))
    for i in range(3):
        g.append(arrow(190 + i * 220, 196, 410, 250, 'purple'))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01', 'Why Multi-Agent', 'three reasons, real costs', 'blue'), ('M02', 'Topologies', 'five shapes', 'blue'),
            ('M03', 'Messages', 'payload, timing, envelope', 'teal'), ('M04', 'Roles', 'scope, tools, boundaries', 'teal'),
            ('M05', 'Consensus', 'leases, votes, judges', 'purple'), ('M06', 'Shared State', 'lost updates', 'purple'),
            ('M07', 'Frameworks', 'five dimensions', 'amber'), ('M08', 'Blueprints', 'three designs', 'amber'),
            ('M09', 'Wrap-up', 'recap, mini project', 'gray'), ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=4, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['State, messages, records'], 'blue'), ('TEAL', 'Process', ['Agents at work, queues'], 'teal'),
        ('AMBER', 'Model / output', ['Orchestrators, results'], 'amber'), ('PURPLE', 'Risk / decision', ['Votes, locks, conflicts'], 'purple'),
        ('GRAY', 'Cost', ['Tokens, time'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('NUMBERS', 'Figures come from the Phase 11 notebooks, where stand-in agents with stated error rates and timings play the LLMs.', 'gray'))


# M01
def m1_reasons():
    return t_cards([
        ('SPLIT', 'Decomposition', ['Genuinely separable parts'], 'blue'), ('SPECIAL', 'Specialization', ['Different tools, instructions, models'], 'teal'),
        ('PARALLEL', 'Parallelism', ['Independent parts at once'], 'amber')], cols=3,
        banner=('THE COSTS', 'Coordination, token multiplication (Anthropic: ~15× a chat for its research system), drift between agents, and splitting along the wrong seam.', 'purple'))


def m1_results():
    return t_matrix([('Wall clock', 'teal'), ('Tokens', 'gray'), ('All parts right', 'green')], [
        ('One generalist agent', ['80 s', '35,100', '51.2%']), ('Orchestrator + 3 specialists', ['✓ 45 s', '41,000', '✓ 79.8%'])],
        first_w=220, banner=('COUNTERPARTY REVIEW', 'Three separable checks with 12 tools between them. Faster and more accurate, at more tokens. 11.1 notebook.', 'teal'))


def m1_decide():
    return t_flow([('Separable?', 'parts independent', 'blue'), ('Second reason?', 'tools or speed', 'teal'), ('Worth tokens?', 'value vs cost', 'gray'), ('Split', 'orchestrator', 'amber'), ('Else one agent', 'simpler', 'green')],
                  details=[['No → one agent'], ['Specialize or', 'parallelize'], ['Price every', 'context'], ['Brief, check,', 'combine'], ['Coupled work']],
                  banner=('THREE TASKS', 'Counterparty review → split. One client email → one agent. Tightly coupled refactor → one agent.', 'blue'))


# M02
def m2_five():
    return t_matrix([('Links for N', 'gray'), ('Typical failure', 'purple')], [
        ('Hierarchical', ['N − 1', 'The lead’s synthesis']), ('Pipeline', ['N − 1', 'Broken stage halts the rest']),
        ('Mesh', ['N(N − 1)/2', 'No convergence guarantee']), ('Debate / voting', ['up to N(N − 1)/2', 'Shared blind spots']), ('Blackboard', ['N', 'Conflicting writes'])],
        first_w=170, banner=('DIVIDE OR REPEAT', 'Hierarchy, pipeline and blackboard divide work; debate and voting repeat it for independent judgment.', 'blue'))


def m2_links():
    g = [T(10, 22, 'COMMUNICATION LINKS FOR 20 AGENTS · 11.2 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 200, 460, [('hierarchical', 19, 'teal', '19'), ('pipeline', 19, 'teal', '19'), ('blackboard', 20, 'blue', '20'), ('mesh', 190, 'red', '190')], 190, bar_h=30, gap=14)
    g.append(sv)
    g.append(banner('MESH GROWS QUADRATICALLY', 'Pipelines compound errors instead: 95%-reliable stages give 80.8% across 4 stages and 66.1% across 8.', 'amber', y=y + 10, h=80))
    return svg(''.join(g))


def m2_vote():
    g = [T(10, 22, 'FIVE VOTERS, EACH 70% RIGHT · MAJORITY VOTE · 11.2 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 260, 400, [('one agent', 70.0, 'gray', '70.0%'), ('five, independent errors', 83.9, 'green', '83.9%'), ('five, 80% shared view', 71.1, 'red', '71.1%')], 100, bar_h=36, gap=18)
    g.append(sv)
    g.append(banner('VOTING NEEDS INDEPENDENCE', 'Same model and prompt repeat the same mistakes. Vary models, prompts or evidence.', 'purple', y=y + 20, h=80))
    return svg(''.join(g))


# M03
def m3_choices():
    return t_compare([
        dict(t='Payload', s='form or prose?', c='teal', items=['✓ Schema for anything acted on', '✓ Prose for nuance (notes field)', '→ Misread: 55 prose vs 3 schema per 1,000'], foot=('DEFAULT', 'schema + notes')),
        dict(t='Timing', s='wait or carry on?', c='blue', items=['→ Sync: simple, 24 s', '→ Async: 9 s', '⚠ Async needs IDs, deadlines'], foot=('DEFAULT', 'async for fan-out'))],
        banner=('TWO CHOICES, INDEPENDENT OF TOPOLOGY', 'A2A tasks are asynchronous by design; MCP tool calls are request-response. Reuse them. 11.3 notebook.', 'teal'))


def m3_envelope():
    return t_matrix([('Purpose', 'teal')], [
        ('correlation_id', ['Match replies to the task']), ('deadline', ['Handle late or missing replies']), ('idempotency_key', ['Drop duplicate deliveries']),
        ('schema_version', ['Read old and new formats']), ('sender, recipient, sent_at', ['Trace and audit'])],
        first_w=240, banner=('EVERY MESSAGE GETS AN ENVELOPE', 'The queue delivered “flag case-7781” twice; the idempotency key made it act once.', 'teal'))


def m3_flow():
    return t_flow([('Screener', 'structured result', 'amber'), ('Envelope', 'IDs, key, deadline', 'blue'), ('Queue', 'may redeliver', 'teal'), ('Dedupe', 'by key', 'purple'), ('Decider', 'reads schema', 'amber')],
                  details=[['Fields + notes'], ['Wraps the body'], ['Out of order,', 'twice'], ['Ignore repeats'], ['No parsing', 'prose']],
                  banner=('ONE HAND-OFF', 'Cheap to get right; expensive to debug when wrong.', 'teal'))


# M04
def m4_parts():
    return t_matrix([('Example: Sanctions Screener', 'teal')], [
        ('Scope', ['Screen named parties against sanctions lists']), ('Tools', ['sanctions_search only']),
        ('Output format', ['JSON: party, list, match_score, evidence']), ('Boundaries', ['Not mine: adverse media, credit risk, final decisions'])],
        first_w=160, banner=('A ROLE IS ITS SYSTEM PROMPT', 'Personas alone rarely improve accuracy; scope, tools and format do the work.', 'teal'))


def m4_results():
    return t_matrix([('Duplicated items', 'purple'), ('Dropped items', 'amber')], [
        ('Vague roles', ['99', '19']), ('Explicit scope + boundaries', ['✓ 0', '32'])],
        first_w=220, banner=('BOUNDARIES END DUPLICATION; CHECKS CATCH DROPS', '300 items, three sub-agents. The orchestrator must verify every item came back owned. 11.4 notebook.', 'purple'))


def m4_orch():
    return t_cards([
        ('BRIEF', 'Write briefs', ['Objective, format, sources, limits'], 'amber'), ('OWN', 'One owner per item', ['No overlaps, no gaps'], 'teal'),
        ('CHECK', 'Verify coverage', ['Re-assign what is missing'], 'purple'), ('SCALE', 'Scale effort', ['1 agent for simple, more for broad'], 'gray')], cols=2,
        banner=('THE ORCHESTRATOR’S PROMPT IS DIFFERENT', 'It manages work rather than doing it.', 'amber'))


# M05
def m5_mech():
    return t_matrix([('What it does', 'teal')], [
        ('Lock', ['One agent acts on a resource at a time']), ('Lease', ['A lock that expires if the holder crashes']),
        ('Leader election', ['One agent coordinates']), ('Turn-taking', ['A selector picks who speaks next']),
        ('Vote / quorum', ['Combine judgments; minimum agreement']), ('Judge', ['An agent settles splits'])],
        first_w=170, banner=('COORDINATE WHO ACTS; DECIDE WHAT THE GROUP SAYS', 'Agent B could not claim case C-1 until agent A’s lease expired. 11.5 notebook.', 'purple'))


def m5_agree():
    return t_matrix([('Majority accuracy', 'green'), ('Unanimous but wrong', 'red')], [
        ('Diverse reviewers', ['✓ 92.2%', '4']), ('Same model, same prompt', ['77.6%', '✗ 134'])],
        first_w=220, banner=('AGREEMENT IS NOT CORRECTNESS', '1,000 adverse-media decisions; 15% hard cases. Shared blind spots produce confident, unanimous errors. 11.5 notebook.', 'red'))


def m5_resolve():
    return t_flow([('Lease', 'one owner', 'teal'), ('Reviewers', 'diverse', 'amber'), ('Unanimous?', 'accept + sample', 'green'), ('Split', 'judge if confident', 'purple'), ('Else', 'escalate', 'red')],
                  details=[['Expires on', 'crash'], ['Different', 'prompts, models'], ['Sample 10%', 'for review'], ['Judge decides'], ['Analyst with', 'both sides']],
                  banner=('RESOLVE IN ORDER', 'Unanimous → accept and sample. Confident judge → decide. Otherwise → a person, with each side’s reasoning.', 'purple'))


# M06
def m6_lost():
    return t_flow([('Agent A reads 10', None, 'amber'), ('Agent B reads 10', None, 'amber'), ('A writes 11', None, 'teal'), ('B writes 11', None, 'teal'), ('One update lost', 'silently', 'red')],
                  details=[['Thinks…'], ['Thinks…'], ['Value 11'], ['Overwrites'], ['Should be 12']],
                  banner=('THE DEFAULT, NOT AN EDGE CASE', 'Read-think-write on shared values loses updates whenever agents overlap.', 'red'))


def m6_fixes():
    return t_matrix([('Final value', 'green'), ('Trade-off', 'gray')], [
        ('Naive', ['✗ 50 of 400', 'Silent loss']), ('Lock', ['✓ 400', 'Agents wait']),
        ('Optimistic version check', ['✓ 400', '≈1,400 retries']), ('Reducer', ['✓ 400', 'Only for mergeable data'])],
        first_w=210, banner=('EIGHT AGENTS, ONE COUNTER', 'Thread timing varies; the naive result almost never reaches 400. LangGraph uses per-key reducers. 11.6 notebook.', 'purple'))


def m6_scope():
    return t_cards([
        ('WORKING', 'Working memory', ['One agent’s context'], 'blue'), ('SHARED', 'Shared state', ['The team’s current task'], 'purple'),
        ('LONG', 'Long-term memory', ['Across tasks (8.5)'], 'teal'), ('STALE', 'Stale reads', ['Fine for dashboards, not balances'], 'amber')], cols=2)


# M07
def m7_table():
    return t_matrix([('Strongest dimension', 'green'), ('Leaves to you', 'purple')], [
        ('LangGraph', ['Any topology; per-key reducers', 'Voting, explicit roles']), ('CrewAI', ['Explicit role/goal/backstory', 'Voting, concurrency']),
        ('Microsoft Agent Framework', ['Named patterns (group chat, handoff, Magentic)', 'Voting, field-level locks']), ('OpenAI Agents SDK', ['Handoffs, agents-as-tools', 'Voting, concurrency'])],
        first_w=200, banner=('NO FRAMEWORK WINS ON ALL FIVE', 'None ships a voting or quorum primitive. Check current docs: these change quickly.', 'amber'))


def m7_dims():
    return t_cards([
        ('1', 'Topology', ['Graph, processes, patterns, handoffs'], 'blue'), ('2', 'Communication', ['State, context, broadcast'], 'teal'),
        ('3', 'Roles', ['Explicit schema or implicit'], 'teal'), ('4', 'Consensus', ['Always yours to build'], 'purple'), ('5', 'Shared state', ['Reducers in one; others leave it to you'], 'purple')], cols=3)


def m7_build():
    return t_compare([
        dict(t='Framework ships', s='use it', c='teal', items=['✓ Orchestration graph or patterns', '✓ Message passing', '✓ Tool calling, tracing'], foot=('CHECK', 'current docs')),
        dict(t='You build', s='plan for it', c='purple', items=['→ Votes, judges, escalation (11.5)', '→ Locks or version checks (11.6)', '→ Role reviews (11.4)'], foot=('WHEN', 'before production'))])


# M08
def m8_three():
    return t_matrix([('Dominant problem', 'purple'), ('Key mechanism', 'teal')], [
        ('Filing compiler', ['Completeness', 'Hierarchy + synchronous join']), ('Adverse-media adjudicator', ['Disagreement', 'Vote → judge → analyst']),
        ('Case-capacity ledger', ['Contention', 'Optimistic version checks'])],
        first_w=210, banner=('PICK THE BLUEPRINT BY THE DOMINANT PROBLEM', 'The same seven chapters give three genuinely different designs.', 'amber'))


def m8_runs():
    return t_matrix([('Result', 'green')], [
        ('Filing: 3 runs', ['2 assembled; 1 blocked (missing liquidity)']), ('Adjudicator: 200 articles', ['122 unanimous, 30 judged, 48 escalated']),
        ('Ledger: 6 agents', ['6 assigned, 2 retried, no lost updates'])],
        first_w=210, banner=('THREE BLUEPRINTS RUN', 'Each blocks, escalates or retries rather than guessing. 11.8 notebook.', 'green'))


def m8_shared():
    return t_cards([
        ('ROLES', 'Clear roles', ['11.4'], 'teal'), ('ENVELOPES', 'Envelopes, IDs', ['11.3'], 'blue'),
        ('LOGS', 'Every decision logged', ['Audit trail'], 'gray'), ('PEOPLE', 'A person at the top', ['Highest consequence'], 'purple')], cols=2)


# M09
def m9_recap():
    return t_cards([
        ('11.1', 'Split for reasons', 'Price the tokens', 'blue'), ('11.2', 'Five topologies', 'Independent voters', 'blue'),
        ('11.3', 'Schema + envelope', 'Dedupe by key', 'teal'), ('11.4', 'Four-part roles', 'Check coverage', 'teal'),
        ('11.5', 'Leases, votes, judges', 'Escalate splits', 'purple'), ('11.6', 'No lost updates', 'Lock, check, reduce', 'purple'),
        ('11.7', 'Five dimensions', 'Consensus is yours', 'amber'), ('11.8', 'Three blueprints', 'By dominant problem', 'amber')], cols=4, cls='ts')


def m9_project():
    return t_flow([('1 · Check', 'three conditions', 'blue'), ('2 · Shape', 'topology', 'blue'), ('3 · Roles', 'and messages', 'teal'), ('4 · Agree', 'and share safely', 'purple'), ('5 · Blueprint', 'one page', 'amber')],
                  details=[['Split or not'], ['Links, failure', 'mode'], ['Scope, schema,', 'envelope'], ['Votes, leases,', 'locks'], ['For review']],
                  banner=('MINI PROJECT · ABOUT 4 HOURS', 'Design a multi-agent system for one process from your work, or justify keeping one agent, using the 11.8 blueprint format.', 'amber'))


def m9_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the eight notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 12: Frameworks deep dive', ['Selection criteria, then building with frameworks and protocols'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter keeps its full depth in a folded section'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Decide when to use several agents and design how they divide work, talk, agree and share state safely.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 11 covers when and how to use several agents together, and the new failure modes that come with them."),
        S(title='Phase 11 Map: 10 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="Each chapter keeps its full depth in a folded Go deeper section."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'Purple = <b>conflict</b> or risk', 'Numbers from <b>notebooks</b>', 'Stand-in <b>agents</b>'], notes="Some notebook results use threads and vary slightly between runs."),
    ]),
    mod(1, 'Why Multi-Agent', 'blue', 'Why', 'When is one agent not enough, and what does splitting cost?',
        tp(1, [('Three reasons', 'and the costs', 'blue'), ('One vs four', 'a counterparty review', 'teal'), ('Decide', 'three conditions', 'blue')]),
        ['Name the <b>three reasons</b>', 'Count the <b>costs</b>', 'Run the <b>decision</b>', 'Avoid the <b>wrong seam</b>'], "Many multi-agent systems should have been one well-designed agent.",
        [S(title='Three Reasons, Real Costs', svg=m1_reasons, acc='blue', bullets=['<b>Decomposition</b>', '<b>Specialization</b>', '<b>Parallelism</b>', 'Costs <b>tokens</b>'], notes="Anthropic's engineering write-up on its multi-agent research system reports roughly 15× tokens."),
         S(title='One Agent or Four', svg=m1_results, acc='teal', bullets=['80 s → <b>45 s</b>', '51% → <b>80%</b>', 'More <b>tokens</b>', 'Separable <b>parts</b>'], notes="From the 11.1 notebook."),
         S(title='Check Before Splitting', svg=m1_decide, acc='blue', bullets=['<b>Separable</b>?', '<b>Second</b> reason?', '<b>Worth</b> it?', 'Else <b>one</b>'], notes="Tightly coupled work splits badly.")],
        [('Splitting coupled work', 'Constant hand-offs', 'Split only separable parts'), ('Ignoring tokens', 'Cost overruns', 'Price every context'),
         ('Thin briefs', 'Drift and duplicates', 'Objective, format, limits'), ('Multi-agent for prestige', 'Harder to approve', 'Justify with the three reasons'),
         ('Unreviewed synthesis', 'Lead’s errors ship', 'Review the combined output')],
        ['<b>Three</b> reasons', 'Count <b>costs</b>', '<b>Decide</b> first', '<b>One</b> if coupled'], "Ask: does your task pass all three conditions?"),
    mod(2, 'Topologies', 'blue', 'Topology', 'How should several agents be wired together?',
        tp(2, [('Five shapes', 'and failures', 'blue'), ('Links', 'as agents grow', 'red'), ('Voting', 'independence matters', 'purple')]),
        ['Describe <b>five topologies</b>', 'Compare <b>link growth</b>', 'Name <b>failure modes</b>', 'Combine <b>shapes</b>'], "Topology sets message volume, failure points and the value of extra agents.",
        [S(title='Five Topologies', svg=m2_five, acc='blue', bullets=['<b>Hierarchy</b>', '<b>Pipeline</b>', '<b>Mesh</b>', '<b>Debate</b>, blackboard'], notes="Real systems nest these shapes."),
         S(title='Links and Pipelines', svg=m2_links, acc='red', bullets=['Mesh: <b>190</b> links', 'Hierarchy: <b>19</b>', '8 stages: <b>66%</b>', 'Validate <b>between</b>'], notes="From the 11.2 notebook."),
         S(title='Voting Needs Independence', svg=m2_vote, acc='purple', bullets=['One: <b>70%</b>', 'Independent: <b>84%</b>', 'Shared: <b>71%</b>', '<b>Diversify</b>'], notes="Self-consistency is the zero-communication baseline.")],
        [('Mesh by default', 'Message explosion', 'Prefer hierarchy'), ('Identical voters', 'No added accuracy', 'Vary models and prompts'),
         ('Long unchecked pipelines', 'Early errors spread', 'Validate between stages'), ('Single lead unreviewed', 'Synthesis errors', 'Review the lead'),
         ('Blackboard without concurrency', 'Lost updates', 'See 11.6')],
        ['<b>Hierarchy</b> first', '<b>Diverse</b> voters', '<b>Validate</b> stages', '<b>Nest</b> shapes'], "Ask: which shape is your current design?"),
    mod(3, 'Messages', 'teal', 'Messages', 'What should agents send each other, and when?',
        tp(3, [('Two choices', 'payload and timing', 'teal'), ('Envelope', 'fields and purpose', 'teal'), ('A hand-off', 'end to end', 'teal')]),
        ['Choose a <b>payload</b>', 'Choose <b>timing</b>', 'Design an <b>envelope</b>', 'Stop <b>duplicates</b>'], "Many multi-agent failures are message errors, not reasoning errors.",
        [S(title='Payload and Timing', svg=m3_choices, acc='teal', bullets=['<b>Schema</b> for actions', '<b>Notes</b> for nuance', '<b>Async</b> for fan-out', 'IDs and <b>deadlines</b>'], notes="From the 11.3 notebook."),
         S(title='The Envelope', svg=m3_envelope, acc='teal', bullets=['<b>Correlation</b> ID', '<b>Deadline</b>', '<b>Idempotency</b> key', '<b>Version</b>'], notes="Queues deliver at least once; dedupe by key."),
         S(title='One Hand-Off', svg=m3_flow, acc='teal', bullets=['<b>Structured</b>', '<b>Wrapped</b>', '<b>Deduped</b>', '<b>Read</b> directly'], notes="Reuse MCP and A2A where they fit.")],
        [('Prose for decisions', 'Misread amounts and IDs', 'Schema for actions'), ('Async without IDs', 'Wrong replies matched', 'Correlation IDs'),
         ('No idempotency', 'Double actions', 'Dedupe by key'), ('No deadlines', 'Hung workflows', 'Deadlines and fallbacks'),
         ('Unversioned schemas', 'Breaks on upgrade', 'schema_version field')],
        ['<b>Schema</b> + notes', '<b>Envelope</b>', '<b>Dedupe</b>', '<b>Deadline</b>'], "Ask: what happens when your queue redelivers?"),
    mod(4, 'Roles', 'teal', 'Roles', 'How do you write sub-agent roles that don’t overlap or drift?',
        tp(4, [('Four parts', 'of a role', 'teal'), ('Vague vs explicit', '300 items', 'purple'), ('Orchestrator', 'a different prompt', 'amber')]),
        ['Write <b>four-part</b> roles', 'Judge <b>personas</b>', 'Prevent <b>drift</b>', 'Check <b>coverage</b>'], "Vague roles cause most multi-agent duplication and gaps.",
        [S(title='Four Parts of a Role', svg=m4_parts, acc='teal', bullets=['<b>Scope</b>', '<b>Tools</b>', '<b>Format</b>', '<b>Boundaries</b>'], notes="The role prompt is also what an auditor reads."),
         S(title='Vague vs Explicit Roles', svg=m4_results, acc='purple', bullets=['Duplicates: <b>99 → 0</b>', 'Drops: <b>32</b>', '<b>Check</b> coverage', '<b>Re-assign</b> gaps'], notes="From the 11.4 notebook."),
         S(title='The Orchestrator’s Prompt', svg=m4_orch, acc='amber', bullets=['<b>Briefs</b>', '<b>One</b> owner', '<b>Verify</b>', '<b>Scale</b> effort'], notes="Anthropic embeds effort-scaling rules in its lead agent's prompt.")],
        [('Persona instead of scope', 'Wrong job, confidently', 'Scope, tools, format'), ('No boundaries', 'Scope creep', '“Not mine” list'),
         ('Collect without checking', 'Dropped items', 'Verify coverage'), ('Overlapping tools', 'Duplicate work', 'Tools per role'),
         ('Roles only in code', 'Hard to review', 'Readable role specs')],
        ['<b>Four</b> parts', '<b>Boundaries</b>', '<b>Coverage</b>', '<b>Scale</b>'], "Ask learners to write a ‘not mine’ list for one role."),
    mod(5, 'Consensus', 'purple', 'Consensus', 'How do agents avoid collisions and settle disagreements?',
        tp(5, [('Mechanisms', 'locks to judges', 'purple'), ('Agreement', 'is not correctness', 'red'), ('Resolution', 'in order', 'purple')]),
        ['Use <b>leases</b>', 'Choose a <b>vote</b>', 'Use <b>judges</b> carefully', '<b>Escalate</b> splits'], "These are new failure modes single agents never had.",
        [S(title='Coordination and Consensus', svg=m5_mech, acc='purple', bullets=['<b>Lease</b>', '<b>Turn-taking</b>', '<b>Vote</b>', '<b>Judge</b>'], notes="Not distributed-systems consensus: these are judgment aggregation."),
         S(title='Agreement Is Not Correctness', svg=m5_agree, acc='red', bullets=['Diverse: <b>92%</b>', 'Identical: <b>78%</b>', '<b>134</b> unanimous errors', '<b>Sample</b> unanimity'], notes="From the 11.5 notebook."),
         S(title='Resolve in Order', svg=m5_resolve, acc='purple', bullets=['<b>Accept</b> unanimous', '<b>Judge</b> confident', '<b>Escalate</b> rest', 'Show <b>both sides</b>'], notes="Escalation is the honest answer to genuine uncertainty.")],
        [('Locks without expiry', 'Blocked forever', 'Leases'), ('Trusting unanimity', 'Confident errors', 'Diversify and sample'),
         ('Judge for everything', 'One blind spot rules', 'Escalate low confidence'), ('No quorum', 'Decisions on too few votes', 'Set a minimum'),
         ('No record of dissent', 'Lost reasoning', 'Log each side')],
        ['<b>Leases</b>', '<b>Diverse</b> votes', '<b>Judge</b> + people', '<b>Log</b> dissent'], "Ask: who breaks ties in your design?"),
    mod(6, 'Shared State', 'purple', 'State', 'How do agents share state without losing updates?',
        tp(6, [('Lost updates', 'the default', 'red'), ('Three fixes', 'lock, check, reduce', 'purple'), ('Memory scopes', 'and stale reads', 'blue')]),
        ['Explain <b>lost updates</b>', 'Use <b>locks</b>', 'Use <b>version checks</b>', 'Use <b>reducers</b>'], "Lost updates are silent and found only in reconciliation.",
        [S(title='The Lost Update', svg=m6_lost, acc='red', bullets=['Both <b>read</b>', 'Both <b>write</b>', 'One <b>lost</b>', '<b>Silently</b>'], notes="Shared state differs from messages: it can be overwritten."),
         S(title='Three Fixes', svg=m6_fixes, acc='purple', bullets=['Naive: <b>50/400</b>', 'Lock: <b>400</b>', 'Optimistic: <b>400</b>', 'Reducer: <b>400</b>'], notes="From the 11.6 notebook; thread timing varies."),
         S(title='Memory Scopes', svg=m6_scope, acc='blue', bullets=['<b>Working</b>', '<b>Shared</b>', '<b>Long-term</b>', '<b>Stale</b> reads'], notes="Decide which data belongs in which scope.")],
        [('Read-think-write', 'Lost updates', 'Lock, check or reduce'), ('Optimistic under contention', 'Endless retries', 'Lock or reducer'),
         ('Stale reads for money', 'Wrong decisions', 'Fresh read under control'), ('Everything shared', 'Contention everywhere', 'Share only what must be'),
         ('Overwriting notes', 'Lost information', 'Append-only + reducer')],
        ['<b>Expect</b> conflicts', '<b>Lock</b>, check, reduce', '<b>Fresh</b> for money', '<b>Scope</b> memory'], "Ask: which shared fields hold money or capacity?"),
    mod(7, 'Frameworks', 'amber', 'Frameworks', 'What do multi-agent frameworks ship, and what is left to you?',
        tp(7, [('Four frameworks', 'strengths and gaps', 'amber'), ('Five dimensions', 'the checklist', 'blue'), ('Ship vs build', 'plan ahead', 'purple')]),
        ['Compare on <b>five dimensions</b>', 'Find each <b>strength</b>', 'Name the <b>shared gap</b>', 'Plan what to <b>build</b>'], "Know the gaps before production, not after.",
        [S(title='Strengths and Gaps', svg=m7_table, acc='amber', bullets=['LangGraph: <b>reducers</b>', 'CrewAI: <b>roles</b>', 'MAF: <b>patterns</b>', 'SDK: <b>handoffs</b>'], notes="From the 11.7 notebook; verify against current docs."),
         S(title='Five Dimensions', svg=m7_dims, acc='blue', bullets=['<b>Topology</b>', '<b>Communication</b>', '<b>Roles</b>', '<b>Consensus</b>, state'], notes="The same five questions as chapters 11.2 to 11.6."),
         S(title='Ship vs Build', svg=m7_build, acc='purple', bullets=['Use what <b>ships</b>', 'Build <b>consensus</b>', 'Build <b>concurrency</b>', 'Review <b>roles</b>'], notes="Phase 12 goes into implementation.")],
        [('Assuming consensus is handled', 'Undefined splits', 'Build adjudication'), ('Ignoring concurrency', 'Lost updates', 'Reducers or locks'),
         ('Choosing on one feature', 'Late surprises', 'Score all five'), ('Stale comparisons', 'Wrong choice', 'Check current docs'),
         ('Framework lock-in', 'Hard to switch', 'Adapter layer (9.5)')],
        ['<b>Five</b> dimensions', 'Consensus is <b>yours</b>', '<b>Check</b> concurrency', '<b>Verify</b> docs'], "Ask: which dimension matters most for you?"),
    mod(8, 'Blueprints', 'amber', 'Blueprints', 'What do complete multi-agent designs look like?',
        tp(8, [('Three blueprints', 'three problems', 'amber'), ('Runs', 'block, escalate, retry', 'green'), ('Shared controls', 'all three', 'purple')]),
        ['Describe the <b>filing compiler</b>', 'Describe the <b>adjudicator</b>', 'Describe the <b>ledger</b>', 'Choose by <b>problem</b>'], "Start from the blueprint closest to your dominant problem.",
        [S(title='Three Blueprints', svg=m8_three, acc='amber', bullets=['<b>Completeness</b>', '<b>Disagreement</b>', '<b>Contention</b>', 'By <b>problem</b>'], notes="Each combines chapters 11.1 to 11.7 differently."),
         S(title='Three Blueprints Run', svg=m8_runs, acc='green', bullets=['<b>Blocked</b> on gap', '<b>48</b> escalated', '<b>No</b> lost updates', 'No <b>guessing</b>'], notes="From the 11.8 notebook."),
         S(title='What They Share', svg=m8_shared, acc='purple', bullets=['<b>Roles</b>', '<b>Envelopes</b>', '<b>Logs</b>', '<b>People</b>'], notes="A person sits at the point of highest consequence.")],
        [('Assembling with gaps', 'Incomplete filings', 'Synchronous join'), ('Debate without escalation', 'One model decides', 'Escalate low confidence'),
         ('Unversioned capacity', 'Over-assignment', 'Version checks'), ('No owner sign-off', 'Unaccountable output', 'Person at the top'),
         ('One blueprint for all', 'Wrong controls', 'Match the dominant problem')],
        ['<b>Match</b> the problem', '<b>Block</b> on gaps', '<b>Escalate</b>', '<b>Version</b> state'], "Ask: what is your system’s dominant problem?"),
    dict(id=9, name='Wrap-up', c='gray', slides=[
        S(title='Phase 11 in One Slide', svg=m9_recap, acc='amber', bullets=['Eight chapters, <b>eight ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>Phase 12</b>'], notes="Ask learners to explain one idea per chapter."),
        S(title='Mini Project: A Multi-Agent Design', svg=m9_project, acc='amber', bullets=['<b>Check</b>', '<b>Shape</b>', '<b>Roles</b>', '<b>Blueprint</b>'], notes="Justifying one agent is a valid outcome."),
        S(title='What’s Next', svg=m9_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 12</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'], notes="Phase 12 covers frameworks and protocols in depth."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

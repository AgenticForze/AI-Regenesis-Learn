"""Phase 10 deck — agentic architectures (M00–M11)."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    g.append(box(20, 130, 130, 60, 'blue', [('Request', 'tb')]))
    g.append(box(190, 40, 150, 56, 'purple', [('Input guard', 'tb')]))
    g.append(box(190, 224, 150, 56, 'teal', [('Graph', 'tb'), ('code + model', 'ts')]))
    g.append(box(380, 130, 150, 60, 'amber', [('Agent loop', 'tb'), ('sandboxed tools', 'ts')]))
    g.append(box(570, 40, 150, 56, 'purple', [('Approval gate', 'tb')]))
    g.append(box(570, 224, 150, 56, 'gray', [('Budgets · SLOs', 'tb')]))
    g.append(box(690, 130, 120, 60, 'green', [('Action', 'tb')]))
    g.append(arrow(150, 150, 190, 70, 'blue'))
    g.append(arrow(265, 96, 265, 224, 'purple'))
    g.append(arrow(340, 250, 380, 175, 'teal'))
    g.append(arrow(530, 145, 570, 75, 'amber'))
    g.append(arrow(720, 96, 750, 130, 'purple'))
    g.append(arrow(530, 175, 570, 245, 'gray'))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01', 'Four Patterns', 'reflect, tools, plan, multi', 'blue'), ('M02', 'Control Layers', 'reactive to hybrid', 'blue'),
            ('M03', 'Graphs', 'states, cycles, checkpoints', 'teal'), ('M04', 'Hybrid Orchestration', 'code vs model', 'teal'),
            ('M05', 'Sandboxing', 'running code safely', 'purple'), ('M06', 'Human in the Loop', 'gates, escalation', 'purple'),
            ('M07', 'Guardrails', 'retries, validation', 'purple'), ('M08', 'Autonomy Levels', 'L0 to L5', 'amber'),
            ('M09', 'Cost and Reliability', 'cache, cascade, SLOs', 'amber'), ('M10', 'Reference Agents', 'RAG, tool, research', 'green'),
            ('M11', 'Wrap-up', 'recap, mini project', 'gray'), ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=4, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Requests, state, logs'], 'blue'), ('TEAL', 'Process', ['Code, graphs, tools'], 'teal'),
        ('AMBER', 'Model / output', ['LLM steps, results'], 'amber'), ('PURPLE', 'Risk / decision', ['Gates, guards, limits'], 'purple'),
        ('GRAY', 'Cost', ['Tokens, time, budgets'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('NUMBERS', 'Figures come from the Phase 10 notebooks, where stand-ins with stated error rates play the LLM. Prices are illustrative.', 'gray'))


# M01
def m1_table():
    return t_matrix([('Adds', 'teal'), ('Removes', 'green')], [
        ('Reflection', ['Critique and retry', 'Errors a checker can spot']), ('Tool use', ['Calculators, APIs, search', 'Arithmetic and lookup slips']),
        ('Planning', ['Steps ahead', 'Skipped or out-of-order steps']), ('Multi-agent', ['Specialized roles', 'Overloaded prompts (Phase 11)'])],
        first_w=150, banner=('WRITING WITH A BACKSPACE', 'Ng (2024): one call is an essay typed with no backspacing. Agentic workflows give the model several passes.', 'blue'))


def m1_compound():
    g = [T(10, 22, '1,000 MULTI-STEP FEE QUESTIONS · 10.1 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 230, 430, [('one pass', 55.9, 'red', '55.9%'), ('+ tool use', 71.4, 'amber', '71.4%'), ('+ reflection', 85.4, 'teal', '85.4%'), ('+ planning', 93.8, 'green', '93.8%')], 100, bar_h=32, gap=14)
    g.append(sv)
    g.append(banner('EACH PATTERN REMOVES A DIFFERENT ERROR', 'Tools remove arithmetic slips, reflection catches what a checker can see, planning stops skipped steps. So gains stack.', 'green', y=y + 10, h=90))
    return svg(''.join(g))


def m1_when():
    return t_cards([
        ('MEASURE', 'Find the failure', ['Evaluation shows which error'], 'blue'),
        ('MATCH', 'Pick the pattern', ['The one that removes that error'], 'teal'),
        ('PAY', 'Count the cost', ['Each pass adds latency and tokens'], 'gray')], cols=3,
        banner=('ADD PATTERNS FOR A REASON', 'Reflection without an external check lets the model approve its own mistakes.', 'purple'))


# M02
def m2_three():
    return t_matrix([('World model', 'gray'), ('Speed', 'teal'), ('Origin', 'blue')], [
        ('Reactive', ['None', 'Milliseconds', 'Brooks, subsumption (1986)']),
        ('Deliberative', ['Explicit', 'Seconds or more', 'Shakey, STRIPS (1966–72)']),
        ('Hybrid', ['In the planning layer', 'Both', 'Three-layer (Gat, 1998)'])],
        first_w=140, banner=('ROBOTICS SETTLED THIS IN THE 1990s', 'A fast layer for what can’t wait, a planning layer for what needs thought, a sequencer between them.', 'blue'))


def m2_results():
    return t_matrix([('Alerts in 0.2 s', 'teal'), ('Alerts correct', 'green'), ('Disputes solved', 'amber')], [
        ('Reactive only', ['100%', '91.6%', '✗ 0%']), ('Deliberative only', ['✗ 0%', '98.9%', '100%']), ('Hybrid', ['✓ 100%', '✓ 98.3%', '✓ 100%'])],
        first_w=170, banner=('SAFE REFLEX, THEN DELIBERATE', 'Ambiguous alerts get an immediate reversible hold, then a planned review. 10.2 notebook.', 'green'))


def m2_map():
    return t_flow([('Event', 'alert or dispute', 'blue'), ('Sequencer', 'which layer?', 'purple'), ('Reactive', 'code, rules', 'teal'), ('Deliberative', 'LLM loop', 'amber'), ('Action', 'logged', 'green')],
                  details=[['Arrives'], ['Routes by', 'urgency'], ['Milliseconds'], ['Seconds'], ['Either layer']],
                  banner=('IN LLM AGENTS', 'Reactive layer: code or a small classifier. Deliberative layer: the LLM loop. Sequencer: the orchestration graph (10.3).', 'teal'))


# M03
def m3_compare():
    return t_compare([
        dict(t='Explicit graph', s='moves drawn in advance', c='teal', items=['✓ Every path enumerable', '✓ Checkpoint and resume', '⚠ Only drawn edges'], foot=('BEST FOR', 'regulated processes')),
        dict(t='Freeform loop', s='model picks next move', c='amber', items=['✓ Flexible', '✗ Paths open-ended', '⚠ Sample-based testing'], foot=('BEST FOR', 'open exploration'))],
        banner=('LANGGRAPH AND STEP FUNCTIONS', 'StateGraph: nodes, edges, conditional edges, checkpointer. Step Functions: states, choices, retries, callbacks.', 'teal'))


def m3_claim():
    return t_flow([('Intake', 'docs ok?', 'blue'), ('Request docs', 'cycle back', 'teal'), ('Assess', 'payout', 'amber'), ('Approval', 'pause, checkpoint', 'purple'), ('Pay', 'resume', 'green')],
                  details=[['Guarded edge'], ['Bounded', 'repeats'], ['> 5,000 →', 'approval'], ['State saved', 'to disk'], ['New process', 'loads it']],
                  banner=('CLAIM C-88', 'Two document requests, paused at approval, resumed from the checkpoint by a new process, paid. 10.3 notebook.', 'teal'))


def m3_paths():
    return t_cards([
        ('PATH 1', 'intake → assess → pay', ['Small claim, docs complete'], 'green'), ('PATH 2', 'intake → assess → approval → pay', ['Large claim'], 'purple'),
        ('PATH 3', '… request docs → intake → assess → pay', ['Missing document'], 'teal'), ('PATH 4', '… request docs → … approval → pay', ['Both'], 'amber')], cols=2,
        banner=('4 PATHS, 4 TESTS', 'Because moves are drawn in advance, every path can be listed and tested before a single case runs.', 'teal'))


# M04
def m4_checklist():
    return t_matrix([('Then', 'teal')], [
        ('Enumerable inputs, known rule', ['Hard-code']), ('Must be identical every time', ['Hard-code']),
        ('Open-ended input (free text, documents)', ['Model']), ('Regulated or customer-facing output', ['Model + validation + human gate'])],
        first_w=320, banner=('SCAFFOLD AND ISLANDS', 'Code runs the procedure; the model makes the judgment calls, like passport control and secondary screening.', 'teal'))


def m4_results():
    g = [T(10, 22, '2,000 PAYMENT EXCEPTIONS · MODEL WRONG 3% PER STEP · 10.4 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 250, 410, [('all-LLM: rule-able step errors', 186, 'red', '186'), ('hybrid: rule-able step errors', 0, 'green', '0'),
                                     ('all-LLM: open step errors', 127, 'amber', '127'), ('hybrid: open step errors', 126, 'amber', '126')], 186, bar_h=30, gap=14)
    g.append(sv)
    g.append(banner('REMOVE ERRORS THAT NEVER NEEDED A MODEL', 'The hybrid also makes 3 of 5 steps exhaustively unit-testable.', 'green', y=y + 10, h=80))
    return svg(''.join(g))


def m4_fail():
    return t_compare([
        dict(t='Over-hard-coding', s='rules for open input', c='gray', items=['✗ Regex for free text', '✗ Breaks on new phrasing', '→ Give it to the model'], foot=('SYMPTOM', 'misrouted edge cases')),
        dict(t='Over-delegating', s='model for rule-able steps', c='purple', items=['✗ Model checks limits', '✗ Random slips on trivia', '→ Hard-code it'], foot=('SYMPTOM', 'rare, random breaches'))],
        banner=('TEST EACH SIDE ITS OWN WAY', 'Unit-test code exhaustively; evaluate model steps statistically; test the graph’s paths.', 'teal'))


# M05
def m5_bounds():
    return t_matrix([('Isolation', 'gray'), ('Strength', 'purple')], [
        ('Containers', ['Namespaces, cgroups; shared kernel', 'Weakest']), ('gVisor', ['User-space kernel', 'Stronger']),
        ('Firecracker', ['Hardware virtualization, ~100 ms', 'Strong']), ('WebAssembly', ['Only granted capabilities', 'Strong for what it runs'])],
        first_w=150, banner=('CODE EXECUTION IS A DIFFERENT RISK', 'A fixed tool does what it was built for; model-written code does whatever its process can reach.', 'purple'))


def m5_results():
    return t_matrix([('Result', 'green')], [
        ('Normal analysis', ['✓ Ran']), ('Infinite loop', ['✓ Killed by CPU limit']), ('2 GB memory bomb', ['✓ MemoryError']),
        ('Write a 50 MB file', ['✓ File too large']), ('Look for API key', ['✓ Environment empty'])],
        first_w=220, banner=('A TEACHING SANDBOX', 'Separate process, CPU/memory/file limits, empty directory and environment. It still shares kernel and network. 10.5 notebook.', 'purple'))


def m5_always():
    return t_cards([
        ('NET', 'No network', ['Allow-list if needed'], 'purple'), ('LIMITS', 'CPU, memory, time', ['Hard ceilings'], 'purple'),
        ('FS', 'Empty, then destroyed', ['Nothing persists'], 'blue'), ('SECRETS', 'No credentials inside', ['Mount only what is needed'], 'red')], cols=2,
        banner=('ASSUME WRONG, GREEDY OR HOSTILE', 'Prompt injection can turn model-written code into an attacker’s code.', 'red'))


# M06
def m6_three():
    return t_cards([
        ('GATE', 'Approval gate', ['A rule always pauses', 'Large payments, discharges'], 'purple'),
        ('ESCALATE', 'Escalation', ['Agent unsure', 'Low confidence, conflicts'], 'amber'),
        ('OVERSEE', 'Oversight', ['After-the-fact review', 'Tunes gates and thresholds'], 'blue')], cols=3,
        banner=('GATES NEED CONTEXT AND TIMEOUTS', 'Show the action, evidence and risk on one screen. Define what happens if nobody answers.', 'purple'))


def m6_threshold():
    g = [T(10, 22, '2,000 REFUND DECISIONS · 10.6 NOTEBOOK', 'th', 's', 'gray')]
    g.append(linechart(80, 50, 520, 270, ['none', '0.70', '0.80', '0.85', '0.90', '0.95'], [('to people', [12, 464, 904, 1192, 1518, 1816], 'blue', False), ('wrong automatic', [408, 225, 118, 73, 23, 6], 'red', False)],
                       ymin=0, ymax=2000, yticks=[0, 1000, 2000], ylabel='decisions', xlabel='confidence threshold →', legend=False))
    for k, (n, c) in enumerate([('sent to people', 'blue'), ('wrong automatic decisions', 'red')]):
        g.append(line(110, 70 + k * 20, 134, 70 + k * 20, c, sw=2.4))
        g.append(T(142, 74 + k * 20, n, 'tmx', 's', c))
    g.append(card(620, 50, 210, 270, 'gray', 'Oversight', ['Weekly samples', 'Overturn > 3%: raise', 'Overturn < 1%: lower', '0.80 → 0.92 in 6 weeks'], cls='ts'))
    return svg(''.join(g))


def m6_calib():
    return t_cards([
        ('CALIBRATE', 'Check confidence', ['0.9 should mean ~90% right'], 'amber'), ('TRIGGERS', 'Other reasons to escalate', ['Missing data, conflicts, new case types'], 'amber'),
        ('LOG', 'Log every decision', ['Automatic and human'], 'blue'), ('VOLUME', 'Watch reviewer load', ['Rubber-stamping signals overload'], 'gray')], cols=2)


# M07
def m7_taxonomy():
    return t_matrix([('Example', 'gray'), ('Handling', 'teal')], [
        ('Transient', ['Timeout, 503', 'Retry: backoff + jitter']), ('Malformed', ['Amount as text', 'Validate, return error']),
        ('Wrong action', ['Bad tool or arguments', 'Validation, gates']), ('Unsafe', ['Forbidden advice', 'Guardrail blocks']), ('Permanent', ['Payment rejected', 'Don’t retry; escalate'])],
        first_w=140, banner=('MATCH HANDLING TO THE ERROR', 'Self-correction fixes form; reflection (10.1) improves quality.', 'teal'))


def m7_retry():
    g = [T(10, 22, '200 CLIENTS · API FAILS 30% AND MORE UNDER LOAD · 10.7 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 240, 420, [('no retry', 23.0, 'red', '23.0% · 200 calls'), ('3 fixed retries', 87.5, 'amber', '87.5% · 516 calls'),
                                     ('3 retries, backoff', 87.5, 'amber', '87.5% · 516 calls'), ('backoff + jitter', 98.0, 'green', '98.0% · 414 calls')], 100, bar_h=30, gap=14)
    g.append(sv)
    g.append(banner('JITTER BREAKS THE STAMPEDE', 'Backoff alone still retries everyone together. Make calls idempotent; retry transient errors only.', 'green', y=y + 10, h=80))
    return svg(''.join(g))


def m7_guard():
    return t_cards([
        ('RULES', 'Rule checks', ['Account numbers, banned claims'], 'purple'), ('CLASSIFY', 'Guard models', ['e.g. Llama Guard'], 'purple'),
        ('RAILS', 'Programmable rails', ['e.g. NeMo Guardrails'], 'teal'), ('BOTH', 'Input and output', ['Independent of the model'], 'blue')], cols=2,
        banner=('BLOCKED IN THE NOTEBOOK', '“Guaranteed returns of 12%” and a message containing an account number. Fluent text is not safe text.', 'red'))


# M08
def m8_levels():
    return t_matrix([('The agent', 'amber'), ('A person', 'blue')], [
        ('L0', ['Does nothing', 'Does the task']), ('L1', ['Suggests', 'Decides and acts']), ('L2', ['Acts', 'Approves each action']),
        ('L3', ['Acts', 'Handles exceptions']), ('L4', ['Acts within limits', 'Reviews afterwards']), ('L5', ['Acts, unbounded', 'Not expected to intervene'])],
        first_w=80, banner=('SIGN-OFF, NOT CAPABILITY', 'Borrowed from SAE J3016 for cars: how much of the task happens before a person signs off.', 'amber'))


def m8_systems():
    return t_matrix([('Gate density', 'purple'), ('Hard-coded', 'teal'), ('Highest-impact', 'amber')], [
        ('Claims assistant', ['50%', '25%', 'Pay: L0']), ('Payments ops agent', ['20%', '40%', 'Release: L2']), ('Research agent', ['20%', '0%', 'Publish: L1'])],
        first_w=170, banner=('MIXED SYSTEMS', 'Most steps run at L4, yet none of these is “an L4 system”. Describe by the highest-impact action. 10.8 notebook.', 'amber'))


def m8_claims():
    return t_compare([
        dict(t='Over-claiming', s='“fully autonomous”', c='purple', items=['✗ Controls don’t match reality', '✗ Unclear accountability', '→ Claim only what is approved'], foot=('FIX', 'per-action levels')),
        dict(t='Under-claiming', s='“a person approves”', c='gray', items=['✗ Rubber-stamped approvals', '✗ Effectively automatic', '→ Describe what really happens'], foot=('FIX', 'measure review quality'))])


# M09
def m9_cost():
    return t_matrix([('Input tokens', 'gray'), ('Cost per task', 'green')], [
        ('10 turns, no caching', ['54,750', '0.2018']), ('10 turns, prompt caching', ['54,750', '✓ 0.0693']),
        ('Large model only', ['—', '0.0040 · 93.0%']), ('Small first, escalate 41%', ['—', '✓ 0.0020 · 94.5%'])],
        first_w=220, banner=('PRICE THE LOOP, NOT THE CALL', 'History grows every turn. Caching and cascades cut cost without losing accuracy. Illustrative prices; 10.9 notebook.', 'amber'))


def m9_latency():
    g = [T(10, 22, 'LATENCY ACROSS FOUR CHAINED CALLS · 10,000 TASKS · 10.9 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 200, 460, [('mean', 3.7, 'gray', '3.7 s'), ('p50', 3.4, 'teal', '3.4 s'), ('p95', 6.1, 'amber', '6.1 s'), ('p99', 11.3, 'red', '11.3 s')], 12, bar_h=30, gap=14)
    g.append(sv)
    g.append(banner('THE MEAN HIDES THE TAIL', 'Report p95 and p99. Parallelize independent calls and stream output.', 'amber', y=y + 10, h=80))
    return svg(''.join(g))


def m9_slo():
    return t_cards([
        ('SLO', '99.5% of tasks succeed', ['Agreed with the business'], 'green'), ('BUDGET', '1,500 failures a month', ['On 300,000 tasks'], 'amber'),
        ('USED', '1,100 (73%)', ['Room to ship'], 'teal'), ('RULE', 'Above 75%: slow down', ['Freeze risky changes'], 'purple')], cols=2,
        banner=('ERROR BUDGETS TURN RELIABILITY INTO A DECISION', 'When the budget runs low, stability beats new features.', 'green'))


# M10
def m10_three():
    return t_matrix([('Acts on systems', 'purple'), ('Decides its steps', 'amber'), ('Key controls', 'teal')], [
        ('RAG agent', ['No', 'Little', 'Grading, citation check']), ('Tool-using agent', ['Yes, gated by class', 'Within a routed flow', 'Validation, gates, retries']),
        ('Research agent', ['Mostly reads', 'Yes, under a budget', 'Budgets, reflection, review'])],
        first_w=160, banner=('LIBRARIAN, CLERK, REPORTER', 'Three shapes, three amounts of standing permission.', 'green'))


def m10_runs():
    return t_matrix([('Result', 'green')], [
        ('RAG: international fee?', ['✓ 0.5%, min 5 EUR [fee-policy]']), ('RAG: trade crypto?', ['✓ “I don’t have a source”']),
        ('Tool: send_payment, not approved', ['✓ Paused: needs approval']), ('Tool: wire_all_funds', ['✓ Rejected: unknown tool']),
        ('Research: risk sources', ['✓ Gap flagged; 4 of 5 searches'])],
        first_w=270, banner=('THREE AGENTS RUN END TO END', 'Each stops, cites or escalates honestly. 10.10 notebook.', 'green'))


def m10_shared():
    return t_cards([
        ('GUARD', 'Input and output guards', ['10.7'], 'purple'), ('LOG', 'Logs at every step', ['8.10'], 'blue'),
        ('BUDGET', 'Budgets and a stop', ['10.9'], 'gray'), ('HONEST', '“I don’t know” or escalate', ['10.6'], 'amber')], cols=2,
        banner=('WHAT THEY SHARE', 'Start from a reference shape and the Phase 8 and 10 controls are already in place.', 'green'))


# M11
def m11_recap():
    return t_cards([
        ('10.1', 'Four patterns', 'Each removes an error', 'blue'), ('10.2', 'Layered control', 'Reflex, then plan', 'blue'),
        ('10.3', 'Graphs', 'Paths, checkpoints', 'teal'), ('10.4', 'Code vs model', 'Scaffold and islands', 'teal'),
        ('10.5', 'Sandboxes', 'Isolate, limit', 'purple'), ('10.6', 'People', 'Gate, escalate, oversee', 'purple'),
        ('10.7', 'Guardrails', 'Retry, validate, block', 'purple'), ('10.8', 'Autonomy', 'Per-action levels', 'amber'),
        ('10.9', 'Cost and SLOs', 'Cache, cascade', 'amber'), ('10.10', 'Reference agents', 'Three shapes', 'green')], cols=5, cls='ts')


def m11_project():
    return t_flow([('1 · Graph', 'nodes and edges', 'teal'), ('2 · Split', 'code vs model', 'teal'), ('3 · Gates', 'and escalation', 'purple'), ('4 · Guards', 'retries, checks', 'purple'), ('5 · Budget', 'cost and SLO', 'amber')],
                  details=[['Enumerate', 'paths'], ['Checklist', 'per step'], ['Thresholds', 'from data'], ['Jitter,', 'schema'], ['Autonomy', 'level stated']],
                  banner=('MINI PROJECT · ABOUT 5 HOURS', 'Design one process from your work as a reference architecture: graph, code/model split, gates, guardrails, budget and a stated autonomy level per action.', 'amber'))


def m11_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the ten notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 11: Multi-agent', ['Decomposition, topologies, communication, roles, coordination, shared state'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter keeps its full depth in a folded section'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Design an agent architecture with the right control layers, orchestration, safety, oversight, autonomy and budgets.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 10 turns single agents into production architectures: patterns, control, orchestration, safety, oversight, autonomy and economics."),
        S(title='Phase 10 Map: 12 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="Long chapters; each keeps full depth in a folded Go deeper section."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'Purple = <b>gate</b> or risk', 'Numbers from <b>notebooks</b>', 'Prices <b>illustrative</b>'], notes="Stand-ins with stated error rates make the architecture visible."),
    ]),
    mod(1, 'Four Patterns', 'blue', 'Patterns', 'What are the core agentic design patterns, and why do they compound?',
        tp(1, [('The four patterns', 'and what each removes', 'blue'), ('Compounding', '1,000 questions', 'green'), ('When to add one', 'measure first', 'purple')]),
        ['Name the <b>four patterns</b>', 'Link to <b>Phase 8</b>', 'Know what each <b>removes</b>', 'Explain <b>compounding</b>'], "Most production designs are combinations of these four.",
        [S(title='Four Patterns', svg=m1_table, acc='blue', bullets=['<b>Reflection</b>', '<b>Tool use</b>', '<b>Planning</b>', '<b>Multi-agent</b>'], notes="Andrew Ng's series in The Batch, March to April 2024."),
         S(title='How They Compound', svg=m1_compound, acc='green', bullets=['One pass: <b>55.9%</b>', '+ tools: <b>71.4%</b>', '+ reflection: <b>85.4%</b>', '+ planning: <b>93.8%</b>'], notes="From the 10.1 notebook."),
         S(title='Add a Pattern for a Reason', svg=m1_when, acc='purple', bullets=['<b>Measure</b>', '<b>Match</b>', '<b>Pay</b>', 'Ground the <b>critic</b>'], notes="Each pass adds cost; add only for a measured failure.")],
        [('Patterns without a failure', 'Cost, no gain', 'Add for measured errors'), ('Ungrounded reflection', 'Self-approved mistakes', 'Tests, tools or sources'),
         ('Multi-agent by default', 'Coordination overhead', 'Start single-agent'), ('Model arithmetic', 'Money errors', 'Tool use'),
         ('No planning on long tasks', 'Skipped steps', 'Plan, then check')],
        ['Each removes an <b>error</b>', '<b>Measure</b> first', '<b>Ground</b> reflection', 'Single <b>first</b>'], "Ask: which error dominates your agent today?"),
    mod(2, 'Control Layers', 'blue', 'Control', 'How should an agent’s control be layered for speed and thought?',
        tp(2, [('Three architectures', 'reactive to hybrid', 'blue'), ('Alerts and disputes', 'results', 'green'), ('LLM mapping', 'three layers', 'teal')]),
        ['Describe <b>three architectures</b>', 'Trace their <b>origins</b>', 'Map to <b>LLM agents</b>', 'Route <b>events</b>'], "Some decisions take milliseconds; others deserve minutes.",
        [S(title='Reactive, Deliberative, Hybrid', svg=m2_three, acc='blue', bullets=['<b>Reactive</b>: rules', '<b>Deliberative</b>: plans', '<b>Hybrid</b>: both', '<b>Sequencer</b> between'], notes="Not 8.7 again: this is about the whole control system."),
         S(title='Alerts and Disputes', svg=m2_results, acc='green', bullets=['Reactive: <b>0%</b> disputes', 'Deliberative: <b>0%</b> on time', 'Hybrid: <b>both</b>', 'Safe <b>reflex</b>'], notes="From the 10.2 notebook."),
         S(title='Three Layers in an LLM Agent', svg=m2_map, acc='teal', bullets=['Reactive: <b>code</b>', 'Deliberative: <b>LLM</b>', 'Sequencer: <b>graph</b>', 'Log <b>both</b>'], notes="The sequencer is usually the orchestration graph.")],
        [('LLM on the fast path', 'Missed deadlines', 'Rules for milliseconds'), ('Rules for judgment', 'Brittle decisions', 'Plan complex cases'),
         ('No safe default', 'Risky guess or delay', 'Reversible hold, then review'), ('No sequencer', 'Ad hoc routing', 'Explicit routing rules'),
         ('One layer for all', 'Too slow or too shallow', 'Layer deliberately')],
        ['<b>Reflex</b> for urgent', '<b>Plan</b> for complex', '<b>Sequence</b>', 'Safe <b>default</b>'], "Ask: which of your events can’t wait?"),
    mod(3, 'Graphs', 'teal', 'Graphs', 'How do you orchestrate an agent as a graph you can test and resume?',
        tp(3, [('Graph or loop', 'trade-offs', 'teal'), ('A claim', 'pause and resume', 'teal'), ('Every path', 'listed and tested', 'green')]),
        ['Model <b>states</b> and <b>guards</b>', 'Build <b>cycles</b>', '<b>Checkpoint</b> and resume', 'Enumerate <b>paths</b>'], "Regulated processes need every path visible and resumable.",
        [S(title='Explicit Graph or Freeform Loop', svg=m3_compare, acc='teal', bullets=['Graph: <b>known paths</b>', 'Loop: <b>flexible</b>', '<b>Checkpoint</b>', '<b>Combine</b> them'], notes="LangGraph and AWS Step Functions both implement this idea."),
         S(title='Claim C-88', svg=m3_claim, acc='teal', bullets=['<b>Cycle</b> for docs', '<b>Pause</b> at approval', '<b>Checkpoint</b> saved', '<b>Resume</b>, pay'], notes="From the 10.3 notebook."),
         S(title='Four Paths, Four Tests', svg=m3_paths, acc='green', bullets=['Small: <b>direct</b>', 'Large: <b>approval</b>', 'Missing: <b>loop</b>', '<b>Both</b>'], notes="Enumerating paths is the testability advantage.")],
        [('Unbounded cycles', 'Infinite loops', 'Cap repeats, then a person'), ('No checkpoints', 'Lost progress', 'Save state each node'),
         ('Branching inside nodes', 'Graph hides real paths', 'Branch on edges'), ('Untested paths', 'Surprises in production', 'Test every path'),
         ('Graph for open exploration', 'Too rigid', 'Small loops inside nodes')],
        ['<b>Draw</b> the moves', '<b>Bound</b> cycles', '<b>Checkpoint</b>', '<b>Test</b> paths'], "Ask learners to draw one process as a graph."),
    mod(4, 'Hybrid Orchestration', 'teal', 'Hybrid', 'Which steps should be code, and which the model?',
        tp(4, [('Checklist', 'per step', 'teal'), ('Results', '2,000 cases', 'green'), ('Failure modes', 'both extremes', 'purple')]),
        ['Use <b>scaffold and islands</b>', 'Apply the <b>checklist</b>', 'Avoid both <b>extremes</b>', 'Test <b>each side</b>'], "The code/model split is the biggest lever on reliability.",
        [S(title='A Checklist per Step', svg=m4_checklist, acc='teal', bullets=['Known rule → <b>code</b>', 'Identical → <b>code</b>', 'Open → <b>model</b>', 'Regulated → <b>+ gate</b>'], notes="Passport control: fixed procedure, human judgment for secondary screening."),
         S(title='All-Model vs Hybrid', svg=m4_results, acc='green', bullets=['All-LLM: <b>186</b> rule errors', 'Hybrid: <b>0</b>', 'Open steps: <b>same</b>', '<b>3/5</b> unit-testable'], notes="From the 10.4 notebook."),
         S(title='Two Failure Modes', svg=m4_fail, acc='purple', bullets=['<b>Over-hard-coding</b>', '<b>Over-delegating</b>', 'Test code <b>exhaustively</b>', 'Evaluate model <b>statistically</b>'], notes="Auditors examine this split first.")],
        [('Model checks limits', 'Random breaches', 'Hard-code limits'), ('Regex for free text', 'Misrouted cases', 'Model reads open input'),
         ('Unvalidated model output', 'Bad data downstream', 'Validate every model step'), ('One test approach', 'Mis-trusted steps', 'Unit tests + evals'),
         ('No regulated-output gate', 'Unreviewed letters', 'Model + validation + gate')],
        ['<b>Code</b> for rules', '<b>Model</b> for open input', '<b>Validate</b>', '<b>Test</b> both'], "Ask: which of your model steps could be code?"),
    mod(5, 'Sandboxing', 'purple', 'Sandbox', 'How do you run model-written code safely?',
        tp(5, [('Four boundaries', 'and their strength', 'purple'), ('Five programs', 'stopped or run', 'purple'), ('Always apply', 'network, limits, secrets', 'red')]),
        ['Explain the <b>threat model</b>', 'Compare <b>boundaries</b>', 'Apply <b>limits</b>', 'Choose a <b>boundary</b>'], "Prompt injection can make model-written code hostile.",
        [S(title='Four Boundaries', svg=m5_bounds, acc='purple', bullets=['<b>Containers</b>', '<b>gVisor</b>', '<b>Firecracker</b>', '<b>WebAssembly</b>'], notes="Containers alone are the weakest boundary."),
         S(title='Five Programs in a Sandbox', svg=m5_results, acc='purple', bullets=['Loop: <b>killed</b>', 'Memory: <b>stopped</b>', 'File: <b>too large</b>', 'Secrets: <b>none</b>'], notes="From the 10.5 notebook."),
         S(title='Always Apply', svg=m5_always, acc='red', bullets=['No <b>network</b>', 'Hard <b>limits</b>', '<b>Destroy</b> after', 'No <b>secrets</b>'], notes="Mount only the data the task needs, read-only.")],
        [('Code in the agent process', 'Secrets exposed', 'Separate boundary'), ('Open network', 'Exfiltration', 'No network by default'),
         ('Containers only', 'Kernel escapes', 'gVisor or microVM'), ('Persistent sandboxes', 'State leaks between runs', 'Destroy after each run'),
         ('Credentials inside', 'Stolen keys', 'Empty environment')],
        ['<b>Isolate</b>', '<b>Limit</b>', '<b>Cut</b> network', '<b>Destroy</b>'], "Ask: which tools of yours execute code, even indirectly?"),
    mod(6, 'Human in the Loop', 'purple', 'HITL', 'How do people stay meaningfully in control?',
        tp(6, [('Three patterns', 'gate, escalate, oversee', 'purple'), ('Thresholds', 'workload vs errors', 'blue'), ('Calibration', 'and logging', 'amber')]),
        ['Distinguish <b>three patterns</b>', 'Set a <b>threshold</b>', 'Design <b>gates</b>', 'Close the <b>loop</b>'], "Oversight must be both real and sustainable.",
        [S(title='Gates, Escalation, Oversight', svg=m6_three, acc='purple', bullets=['<b>Gate</b>: rule', '<b>Escalate</b>: unsure', '<b>Oversee</b>: review', '<b>Timeouts</b>'], notes="Show the approver everything on one screen."),
         S(title='Choosing a Threshold', svg=m6_threshold, acc='blue', bullets=['0.80: <b>118</b> wrong', '0.90: <b>23</b> wrong', 'But <b>1,518</b> to people', 'Oversight <b>tunes</b>'], notes="From the 10.6 notebook."),
         S(title='Calibrate and Log', svg=m6_calib, acc='amber', bullets=['<b>Calibrate</b>', 'Other <b>triggers</b>', '<b>Log</b> all', 'Watch <b>load</b>'], notes="Rubber-stamping is a sign of overload.")],
        [('Gating everything', 'Rubber-stamping', 'Gate by rule; escalate by doubt'), ('Uncalibrated confidence', 'Wrong auto decisions', 'Check calibration'),
         ('No timeout rule', 'Stalls or silent actions', 'Define the default'), ('No oversight', 'Drifting error rates', 'Sample and tune'),
         ('Thin approval context', 'Uninformed approvals', 'Action, evidence, risk together')],
        ['<b>Gate</b> by rule', '<b>Escalate</b> by doubt', '<b>Calibrate</b>', '<b>Oversee</b>'], "Ask: what does your approver actually see?"),
    mod(7, 'Guardrails', 'purple', 'Guardrails', 'How do you stop failures and unsafe output reaching users?',
        tp(7, [('Error taxonomy', 'handling by type', 'teal'), ('Retries', 'backoff and jitter', 'green'), ('Guardrails', 'rules and classifiers', 'red')]),
        ['<b>Classify</b> errors', 'Retry with <b>jitter</b>', '<b>Validate</b> and correct', 'Place <b>guardrails</b>'], "Layered handling turns failures into recoveries or clean escalations.",
        [S(title='Match Handling to the Error', svg=m7_taxonomy, acc='teal', bullets=['<b>Retry</b> transient', '<b>Correct</b> malformed', '<b>Block</b> unsafe', '<b>Escalate</b> permanent'], notes="Constrained decoding (5.4) prevents malformed output."),
         S(title='Retries Done Right', svg=m7_retry, acc='green', bullets=['No retry: <b>23%</b>', 'Fixed: <b>87.5%</b>', 'Backoff: <b>87.5%</b>', '+ jitter: <b>98%</b>'], notes="From the 10.7 notebook."),
         S(title='Independent Guardrails', svg=m7_guard, acc='red', bullets=['<b>Rules</b>', '<b>Classifiers</b>', '<b>Rails</b>', 'In and <b>out</b>'], notes="Llama Guard and NeMo Guardrails are common choices.")],
        [('Retrying everything', 'Duplicate payments', 'Transient only; idempotency'), ('Backoff without jitter', 'Retry stampede', 'Add jitter'),
         ('Guardrails in prompt only', 'Unsafe fluent output', 'Independent checks'), ('No validation', 'Malformed data downstream', 'Schema + correction'),
         ('Silent failures', 'Users see nothing useful', 'Escalate with context')],
        ['<b>Classify</b>', '<b>Jitter</b>', '<b>Validate</b>', '<b>Guard</b>'], "Ask: which of your tool calls are not idempotent?"),
    mod(8, 'Autonomy Levels', 'amber', 'Autonomy', 'How autonomous is an agent, step by step?',
        tp(8, [('L0 to L5', 'who signs off', 'amber'), ('Three systems', 'profiles', 'amber'), ('Claims', 'over and under', 'purple')]),
        ['Describe <b>L0–L5</b>', 'Use the <b>two knobs</b>', 'Describe <b>mixed</b> systems', 'Avoid <b>mis-claiming</b>'], "A clear level per action makes accountability explicit.",
        [S(title='Six Levels', svg=m8_levels, acc='amber', bullets=['L1: <b>suggests</b>', 'L2: <b>approve each</b>', 'L3: <b>exceptions</b>', 'L4: <b>review after</b>'], notes="SAE J3016, 2021 revision, inspired the numbering."),
         S(title='Three Systems, Profiled', svg=m8_systems, acc='amber', bullets=['<b>Gate</b> density', '<b>Hard-coded</b> ratio', 'Highest <b>impact</b>', 'Not “<b>L4</b>”'], notes="From the 10.8 notebook."),
         S(title='Over- and Under-Claiming', svg=m8_claims, acc='purple', bullets=['<b>Over</b>: controls lag', '<b>Under</b>: rubber stamps', 'Per-<b>action</b>', '<b>Measure</b> reviews'], notes="Marketing claims often outrun approvals.")],
        [('One number per system', 'Hidden risky steps', 'Highest-impact level + profile'), ('Over-claiming', 'Mismatched controls', 'Claim what is approved'),
         ('Under-claiming', 'Rubber-stamped approvals', 'Describe reality'), ('Raising all steps at once', 'Lost oversight', 'Raise one step at a time'),
         ('Confusing with 8.8', 'Wrong axis', 'Who decides vs who signs off')],
        ['<b>Per-action</b> levels', '<b>Two</b> knobs', 'Highest <b>impact</b>', '<b>Honest</b> claims'], "Ask learners to label one agent’s steps."),
    mod(9, 'Cost and Reliability', 'amber', 'Cost', 'How do you keep an agent affordable, fast and reliable?',
        tp(9, [('Cost', 'loops, caching, cascades', 'amber'), ('Latency', 'percentiles', 'amber'), ('Reliability', 'SLOs and budgets', 'green')]),
        ['Price the <b>loop</b>', '<b>Cache</b> and <b>cascade</b>', 'Read <b>percentiles</b>', 'Use an <b>error budget</b>'], "These are the numbers a business owner signs off on.",
        [S(title='Price the Loop', svg=m9_cost, acc='amber', bullets=['No cache: <b>0.2018</b>', 'Cache: <b>0.0693</b>', 'Cascade: <b>half</b> cost', 'Same <b>accuracy</b>'], notes="From the 10.9 notebook; illustrative prices."),
         S(title='The Mean Hides the Tail', svg=m9_latency, acc='amber', bullets=['p50: <b>3.4 s</b>', 'p95: <b>6.1 s</b>', 'p99: <b>11.3 s</b>', '<b>Stream</b> output'], notes="Parallelize independent calls (8.4)."),
         S(title='SLOs and Error Budgets', svg=m9_slo, acc='green', bullets=['SLO <b>99.5%</b>', 'Budget <b>1,500</b>', 'Used <b>73%</b>', 'Freeze at <b>75%</b>'], notes="Error budgets turn reliability into a decision.")],
        [('Pricing one call', 'Budget overruns', 'Price the whole loop'), ('Averages only', 'Hidden slow tails', 'p95, p99'),
         ('Large model for all', 'Cost without gain', 'Cascade'), ('No caching', 'Paying for repeats', 'Prompt and semantic caching'),
         ('No SLO', 'Endless debates', 'Agree SLO and budget')],
        ['Price the <b>loop</b>', '<b>Cache</b>, cascade', '<b>Percentiles</b>', '<b>Budgets</b>'], "Ask: what is your agent’s cost per completed task?"),
    mod(10, 'Reference Agents', 'green', 'Reference', 'What do complete RAG, tool-using and research agents look like?',
        tp(10, [('Three shapes', 'permission levels', 'green'), ('End-to-end runs', 'results', 'green'), ('Shared controls', 'what all need', 'purple')]),
        ['Describe the <b>RAG agent</b>', 'Describe the <b>tool agent</b>', 'Describe the <b>research agent</b>', 'Name <b>shared</b> controls'], "Most production agents are one of these shapes.",
        [S(title='Three Reference Shapes', svg=m10_three, acc='green', bullets=['<b>RAG</b>: reads', '<b>Tool</b>: acts, gated', '<b>Research</b>: decides', 'Different <b>permission</b>'], notes="Librarian, clerk, reporter."),
         S(title='Three Agents, Run', svg=m10_runs, acc='green', bullets=['<b>Cited</b> answer', '<b>Paused</b> payment', '<b>Rejected</b> tool', '<b>Gap</b> flagged'], notes="From the 10.10 notebook."),
         S(title='What They Share', svg=m10_shared, acc='purple', bullets=['<b>Guards</b>', '<b>Logs</b>', '<b>Budgets</b>', '<b>Honesty</b>'], notes="Reference shapes put controls in the right places.")],
        [('RAG agent with write tools', 'Q&A that changes records', 'Keep RAG read-only'), ('One gate for all', 'Too slow or too loose', 'Gate by action class'),
         ('Unbudgeted research', 'Runaway cost', 'Caps and honest gaps'), ('A super-agent', 'Hard to secure or approve', 'Split by shape'),
         ('No citation check', 'Unsupported answers', 'Check before answering')],
        ['<b>Pick</b> a shape', '<b>Gate</b> by class', '<b>Budget</b>', '<b>Cite</b>'], "Ask: which shape is your first production agent?"),
    dict(id=11, name='Wrap-up', c='gray', slides=[
        S(title='Phase 10 in One Slide', svg=m11_recap, acc='amber', bullets=['Ten chapters, <b>ten ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>multi-agent</b>'], notes="Ask learners to explain one idea per chapter."),
        S(title='Mini Project: An Architecture', svg=m11_project, acc='amber', bullets=['<b>Graph</b>', '<b>Split</b>', '<b>Gates</b>', '<b>Budget</b>'], notes="The design document is what an architecture board would expect."),
        S(title='What’s Next', svg=m11_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 11</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'], notes="Phase 11 covers multi-agent systems."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

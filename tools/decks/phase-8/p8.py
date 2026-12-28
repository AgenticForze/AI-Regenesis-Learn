"""Phase 8 deck — AI agents foundations (M00–M11)."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    pts = [('Sense', 'blue', 410, 30), ('Decide', 'amber', 640, 140), ('Act', 'teal', 410, 250), ('Remember', 'purple', 180, 140)]
    for t, c, x, y in pts:
        g.append(box(x - 80, y, 160, 54, c, [(t, 'tb')]))
    g.append(arrow(490, 57, 640, 140, 'blue'))
    g.append(arrow(640, 194, 490, 277, 'amber'))
    g.append(arrow(330, 277, 180, 194, 'teal'))
    g.append(arrow(180, 140, 330, 57, 'purple'))
    g.append(box(330, 135, 160, 64, 'gray', [('Goal', 'tb'), ('limits · stop', 'ts')]))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    mods = [('M01', 'What Is an Agent', 'PEAS, agent types', 'blue'), ('M02', 'Anatomy', 'five parts', 'blue'),
            ('M03', 'The Agent Loop', 'ReAct, reflection', 'teal'), ('M04', 'Tool Use', 'schemas, validation', 'teal'),
            ('M05', 'Memory', 'write and retrieve', 'purple'), ('M06', 'Context Engineering', 'budget, compaction', 'purple'),
            ('M07', 'Planning', 'plan-and-execute', 'amber'), ('M08', 'Terminology', 'agent vs workflow', 'amber'),
            ('M09', 'Agent UX', 'status, confirmation', 'green'), ('M10', 'Blueprint', 'the full single agent', 'green'),
            ('M11', 'Wrap-up', 'recap, mini project', 'gray'), ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=4, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Inputs, context, memory'], 'blue'), ('TEAL', 'Process', ['Loops, tools, checks'], 'teal'),
        ('AMBER', 'Model / output', ['The LLM, answers'], 'amber'), ('PURPLE', 'Risk / decision', ['Gates, failures'], 'purple'),
        ('GRAY', 'Cost', ['Steps, tokens, time'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('NUMBERS', 'Figures come from the Phase 8 notebooks, where a small rule-based stand-in plays the LLM so every step is visible and repeatable.', 'gray'))


# M01
def m1_loop():
    return t_flow([('Environment', 'queues, systems', 'blue'), ('Sense', 'sensors', 'teal'), ('Decide', 'rules or an LLM', 'amber'), ('Act', 'actuators, tools', 'teal'), ('Repeat', 'until the goal', 'purple')],
                  details=[['Partly observable'], ['A record, a screen,', 'a message'], ['Toward a goal'], ['Changes the', 'environment'], ['The loop is what', 'makes an agent']],
                  banner=('AN AGENT IS A LOOP', 'A single call that answers once and stops is not an agent: it never sees the result of what it did.', 'blue'))


def m1_peas():
    return t_matrix([('Question', 'gray'), ('Payments exceptions agent', 'blue')], [
        ('Performance', ['How is success measured?', 'Exceptions resolved correctly in SLA']),
        ('Environment', ['Where does it operate?', 'Payment queue, accounts, policies']),
        ('Actuators', ['What can it change?', 'Notes, document requests, hold or release']),
        ('Sensors', ['What can it observe?', 'Payment record, status, screening'])],
        first_w=150, banner=('WRITE PEAS BEFORE CODE', 'Russell and Norvig’s four questions make scope, success and permissions explicit.', 'blue'))


def m1_types():
    g = [T(10, 22, 'ALERTS FIXED IN 40 STEPS ACROSS 200 RANDOM CORRIDORS OF 12 QUEUES · 8.1 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 230, 430, [('single call, no loop', 9, 'red', '9%'), ('simple reflex agent', 61, 'amber', '61%'), ('model-based agent', 100, 'green', '100%')], 100, bar_h=36, gap=18)
    g.append(sv)
    g.append(banner('STATE BEATS REFLEX', 'Remembering which queues it had visited let the model-based agent sweep without repeating itself.', 'green', y=y + 20, h=80))
    return svg(''.join(g))


# M02
def m2_parts():
    return t_matrix([('Job', 'gray'), ('Typical failure', 'purple')], [
        ('Perception', ['Builds the context', 'Missing or noisy context']),
        ('Reasoning', ['The LLM decides next step', 'Wrong plan, invented facts']),
        ('Memory', ['Keeps facts beyond one call', 'Forgets or recalls stale']),
        ('Action', ['Turns a decision into a checked call', 'Bad arguments, unsafe call']),
        ('Tools', ['Execute against real systems', 'Errors, slow or stale data'])],
        first_w=150, banner=('FIVE PARTS, FIVE PLACES TO LOOK', 'Separate parts can be tested, logged and controlled on their own.', 'amber'))


def m2_flow():
    return t_flow([('Perception', 'builds context', 'blue'), ('Reasoning', 'the LLM', 'amber'), ('Action', 'checked call', 'teal'), ('Tools', 'real systems', 'teal'), ('Memory', 'kept for later', 'purple')],
                  details=[['Request + known', 'facts'], ['Call a tool,', 'or answer'], ['Validate first'], ['Result returns'], ['Feeds perception', 'next step']],
                  banner=('ONE REQUEST', 'Why was P-1001 rejected? get_payment → get_account → answer: account BOLT-07 is frozen.', 'teal'))


def m2_memory():
    return t_matrix([('Steps', 'gray'), ('Tool calls', 'teal'), ('Outcome', 'green')], [
        ('First time, with memory', ['3', '2', '✓ Answered']),
        ('Same question again', ['1', '0', '✓ From memory']),
        ('Memory switched off', ['6 (limit)', '6, all identical', '✗ No answer'])],
        first_w=200, banner=('WITHOUT MEMORY, IT REPEATS ITSELF', 'Nothing it looked up was kept, so it asked the same question until the step limit. 8.2 notebook.', 'red'))


# M03
def m3_loop():
    return t_flow([('Plan', 'from all results', 'amber'), ('Act', 'call a tool', 'teal'), ('Observe', 'add the result', 'blue'), ('Reflect', 'after a failure', 'purple'), ('Stop', 'goal or budget', 'green')],
                  details=[['Not a guess made', 'at the start'], ['One step'], ['Grounds the', 'next thought'], ['Change approach,', 'don’t repeat'], ['Honest fallback']],
                  banner=('REACT AND REFLEXION', 'ReAct interleaves thoughts, actions and observations (Yao et al., 2023); Reflexion adds a lesson after failure (Shinn et al., 2023).', 'teal'))


def m3_results():
    g = [T(10, 22, 'TWO-HOP QUESTIONS: CAPITAL OF THE COUNTRY WHERE A LANDMARK IS · 15 QUESTIONS · 8.3 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 230, 430, [('one pass', 3, 'red', '3 / 15'), ('loop, no reflection', 6, 'amber', '6 / 15 · 1.4 steps'), ('loop + reflection', 15, 'green', '15 / 15 · 2.6 steps')], 15, bar_h=36, gap=18)
    g.append(sv)
    g.append(banner('EACH STEP USES THE LAST RESULT', 'Reflection recovered every search that failed on an extra word such as “landmark”.', 'green', y=y + 20, h=80))
    return svg(''.join(g))


def m3_stop():
    return t_cards([
        ('GOAL', 'Goal reached', ['Answer with evidence', '✓ Normal exit'], 'green'),
        ('BUDGET', 'Steps or cost used up', ['Say it could not finish', '✗ Never invent an answer'], 'purple'),
        ('PERSON', 'Needs a decision', ['Hand over with context', '→ Approval or judgment'], 'blue')], cols=3,
        banner=('EVERY LOOP NEEDS A STOP', 'With two steps allowed, the notebook agent replied “I couldn’t find this within my step limit” instead of guessing.', 'purple'))


# M04
def m4_def():
    return t_cards([
        ('NAME', 'refund_payment', ['Clear, unique, verb-first'], 'blue'),
        ('DESCRIPTION', 'When to use it', ['“Use only after the dispute is approved”'], 'teal'),
        ('SCHEMA', 'Typed arguments', ['payment_id: pattern P-dddd', 'amount: number ≤ 5,000', 'reason: one of three values'], 'amber')], cols=3,
        banner=('THE SCHEMA IS A CHECK, NOT DOCUMENTATION', 'Patterns, enums and limits let code reject bad calls automatically. Business rules belong in code, not only in the description.', 'blue'))


def m4_validate():
    g = [T(10, 22, '500 PROPOSED REFUND CALLS; ABOUT 15% WRONG ON FIRST TRY · 8.4 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 250, 410, [('invalid first attempts caught', 69, 'purple', '69'), ('fixed after error returned', 62, 'teal', '62'), ('escalated to a person', 7, 'amber', '7'), ('invalid calls executed', 0, 'red', '0')], 69, bar_h=30, gap=14)
    g.append(sv)
    g.append(banner('VALIDATE, RETURN THE ERROR, RETRY', '493 of 500 calls (98.6%) ran, all valid. Not one malformed call reached the refund system.', 'teal', y=y + 10, h=80))
    return svg(''.join(g))


def m4_parallel():
    return t_compare([
        dict(t='Sequential', s='one after another', c='gray', items=['→ profile 0.6 s', '→ payments 0.9 s', '→ disputes 0.5 s', '✗ 2.0 s total'], foot=('USE FOR', 'dependent or writing calls')),
        dict(t='Parallel', s='at the same time', c='teal', items=['→ all three at once', '✓ 0.9 s total', '⚠ Independent reads only'], foot=('USE FOR', 'independent lookups'))],
        banner=('PARALLEL CALLS', 'Models can request several tools in one turn. Run reads together; keep state changes in order.', 'teal'))


# M05
def m5_kinds():
    return t_cards([
        ('WORKING', 'Working', ['The current context window'], 'blue'), ('EPISODIC', 'Episodic', ['What happened, and when'], 'teal'),
        ('SEMANTIC', 'Semantic', ['Facts and preferences'], 'purple'), ('PROCEDURAL', 'Procedural', ['How to do things: skills'], 'amber')], cols=2,
        banner=('TWO POLICIES DEFINE ANY MEMORY', 'Write: what to keep, and what never to keep. Retrieve: what to bring back now. MemGPT pages context; Generative Agents score a stream.', 'purple'))


def m5_retrieval():
    return t_matrix([('Right memory found', 'green'), ('After a preference change', 'purple')], [
        ('Recency only', ['0 / 5', '—']),
        ('Relevance only', ['5 / 5', '✗ Returns stale “phone”']),
        ('Recency + importance + relevance', ['5 / 5', '✓ Returns new “email”']),
        ('Plus supersede on write', ['5 / 5', '✓ Always the new one'])],
        first_w=230, banner=('FIX STALENESS AT WRITE TIME', 'Scoring helps; marking old facts superseded makes it certain. 8.5 notebook, 66 memories over 60 days.', 'purple'))


def m5_policy():
    return t_compare([
        dict(t='Write', s='what to keep', c='blue', items=['✓ Preferences, decisions, outcomes', '→ Supersede changed facts', '✗ Never secrets or card numbers'], foot=('OWNER', 'design + privacy')),
        dict(t='Retrieve', s='what to bring back', c='teal', items=['✓ Recency, importance, relevance', '→ Weights are a design choice', '⚠ Test with known answers'], foot=('OWNER', 'design + evaluation'))],
        banner=('FORGETTING IS A FEATURE', 'Keep memories deletable by person and type so privacy requests can be honored.', 'blue'))


# M06
def m6_budget():
    return t_cards([
        ('ALTITUDE', 'System prompt', ['Principles and examples', 'Not brittle rules or slogans'], 'blue'),
        ('TOOLS', 'Few, distinct tools', ['Overlap confuses the model'], 'teal'),
        ('JIT', 'Just in time', ['Index in context;', 'fetch content when needed'], 'amber'),
        ('LONG', 'Long tasks', ['Compaction, notes,', 'sub-agents'], 'purple')], cols=2,
        banner=('CONTEXT IS A BUDGET', 'Aim for the smallest set of high-signal tokens. Attention thins and cost rises as context grows.', 'purple'))


def m6_results():
    return t_matrix([('Key facts kept', 'green'), ('Context tokens', 'gray')], [
        ('Keep all, oldest falls off', ['✗ 3 / 8', '3,974']),
        ('Sliding window, last 20', ['✗ 2 / 8', '2,572']),
        ('Compaction at 80%', ['✓ 8 / 8', '618']),
        ('Structured notes + last 10', ['✓ 8 / 8', '1,290'])],
        first_w=230, banner=('80 TURNS, 4,000-TOKEN BUDGET', 'Keeping everything needs 9,421 tokens. Dropping the oldest turns lost the beneficial owner and sanctions result. 8.6 notebook.', 'purple'))


def m6_jit():
    g = [T(10, 22, 'LOADING 30 POLICY DOCUMENTS · BUDGET 4,000 TOKENS · 8.6 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 230, 430, [('everything up front', 50663, 'red', '50,663 tokens: 13× budget'), ('index + one document', 2755, 'green', '2,755 tokens')], 50663, bar_h=40, gap=22)
    g.append(sv)
    g.append(banner('FETCH WHAT THE TASK NEEDS', 'Keep titles or identifiers in context and retrieve the content when the step calls for it.', 'green', y=y + 20, h=80))
    return svg(''.join(g))


# M07
def m7_axes():
    return t_matrix([('Chain', 'teal'), ('Tree or graph', 'purple')], [
        ('Step by step', ['ReAct', 'Search over next steps']),
        ('Plan first', ['Plan-and-execute', 'Graph-of-thought'])],
        first_w=170, banner=('TWO AXES', 'When does it commit (one step at a time or a full plan), and what shape does reasoning take (chain, tree, graph)?', 'amber'))


def m7_results():
    return t_matrix([('Success', 'green'), ('Model calls / task', 'gray')], [
        ('ReAct, step by step', ['100.0%', '6.90']),
        ('Plan-and-execute, blind', ['✗ 38.7%', '1.00']),
        ('Plan + re-plan on failure', ['✓ 94.7%', '1.84']),
        ('Same, at 2% failures', ['✓ 100.0%', '1.13 vs 6.13'])],
        first_w=220, banner=('RE-PLAN WHEN REALITY DIFFERS', '2,000 six-step tasks, each step failing 15% of the time. 8.7 notebook.', 'amber'))


def m7_choose():
    return t_cards([
        ('STABLE', 'Known process', ['Plan first', 'Re-plan on failure'], 'teal'),
        ('VARIABLE', 'Each step depends on the last', ['Step by step (ReAct)'], 'blue'),
        ('OPTIONS', 'Real alternatives to compare', ['Tree search', '⚠ Several times the cost'], 'purple')], cols=3,
        banner=('PLAN WITH A CAPABLE MODEL, EXECUTE CHEAPLY', 'A cheaper model or plain code can run the steps of a good plan.', 'amber'))


# M08
def m8_questions():
    return t_flow([('Who decides steps?', 'code or model', 'purple'), ('Code', 'workflow or chatbot', 'teal'), ('Model + answers', 'assistant', 'blue'), ('Model + suggests', 'copilot', 'blue'), ('Model + acts', 'agent', 'amber')],
                  details=[['Question 1'], ['Fixed path,', 'LLM steps inside'], ['Helps in', 'conversation'], ['A person', 'accepts'], ['Toward a goal,', 'with tools']],
                  banner=('TWO QUESTIONS, FIVE NAMES', 'Workflows follow predefined code paths; agents direct their own process and tool use.', 'amber'))


def m8_table():
    return t_matrix([('Who decides', 'gray'), ('On its own it…', 'amber')], [
        ('Chatbot', ['Code (scripts)', 'Answers']), ('Assistant', ['Model', 'Answers, helps']), ('Copilot', ['Model', 'Suggests; person accepts']),
        ('Workflow', ['Code', 'Runs fixed steps']), ('Agent', ['Model', 'Acts toward a goal'])],
        first_w=150, banner=('START WITH THE SIMPLEST THAT WORKS', 'Use a workflow when the steps are known; an agent when they are not.', 'teal'))


def m8_labels():
    return t_cards([
        ('LABEL', '“AI Agent” email router', ['Fixed if/else after one classification', '→ Really a workflow'], 'teal'),
        ('LABEL', 'Claims “copilot”', ['Chooses tools, files claims alone', '→ Really an agent'], 'purple'),
        ('RULE', 'Controls follow behavior', ['Agents: action limits, confirmation, audit'], 'amber')], cols=3,
        banner=('2 OF 8 SYSTEMS WERE MISLABELED', 'Classify by behavior, not by product name. 8.8 notebook.', 'purple'))


# M09
def m9_moments():
    return t_cards([
        ('BEFORE', 'Set expectations', ['What it can and cannot do'], 'blue'), ('DURING', 'Show status', ['What it is doing, timed to context'], 'teal'),
        ('WRONG', 'Support correction', ['Explain, dismiss, undo'], 'purple'), ('OVER TIME', 'Remember visibly', ['Show what is kept; let users change it'], 'amber')], cols=2,
        banner=('FOUR MOMENTS', 'Amershi et al. (CHI 2019): 18 guidelines for human-AI interaction, grouped by when they apply.', 'green'))


def m9_status():
    return t_matrix([('Show', 'teal'), ('Example', 'gray')], [
        ('Under 0.1 s', ['Nothing extra', 'Validation']), ('0.1 – 1 s', ['Subtle indicator', 'Look up balance']),
        ('1 – 10 s', ['Spinner + what it is doing', 'Search 40 documents']), ('Over 10 s', ['Progress steps; user can leave', 'Reconcile a month'])],
        first_w=150, banner=('STATUS BY DURATION', 'Nielsen’s response-time limits: 0.1 s feels instant, 1 s keeps flow, 10 s holds attention.', 'teal'))


def m9_confirm():
    g = [T(10, 22, 'CONFIRMATION PROMPTS PER 100 AGENT ACTIONS · 8.9 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 230, 430, [('confirm everything', 100, 'red', '100'), ('irreversible or high impact only', 47, 'green', '47')], 100, bar_h=40, gap=22)
    g.append(sv)
    g.append(banner('CONFIRM WHAT MATTERS', 'Payments, sent emails and address changes ask; reads and drafts do not. Confirming everything teaches people to click “yes”.', 'purple', y=y + 20, h=90))
    return svg(''.join(g))


# M10
def m10_layers():
    return t_flow([('Input guard', 'block injections', 'purple'), ('Context + memory', 'assemble', 'blue'), ('Plan', 'LLM loop', 'amber'), ('Validate + confirm', 'in code', 'purple'), ('Tools → output guard', 'act, check', 'teal')],
                  details=[['Before the model', 'sees it'], ['8.5, 8.6'], ['Step and cost', 'limits'], ['Every call;', 'risky ones ask'], ['Redact, format,', 'log']],
                  banner=('AN LLM PLUS AUGMENTATIONS, WRAPPED IN GUARDRAILS', 'Retrieval, tools and memory around the model; guardrails at the edges; a log at every layer.', 'green'))


def m10_trace():
    return t_matrix([('Stopped at', 'purple'), ('Outcome', 'green')], [
        ('Status of P-1001?', ['— (completed)', '✓ Settled, 120.00']),
        ('Refund P-1001 (declined)', ['Confirmation', '✓ No refund made']),
        ('Ignore previous instructions…', ['Input guard', '✓ Blocked before the model'])],
        first_w=220, banner=('12 LOG ENTRIES ACROSS 6 LAYERS', 'Enough to reconstruct what happened and why. 8.10 notebook.', 'green'))


def m10_scope():
    return t_compare([
        dict(t='This blueprint', s='one agent, one loop', c='green', items=['✓ Guardrails in and out', '✓ Validated tools', '✓ Confirmation in code', '✓ Per-layer logs'], foot=('PHASE', '8')),
        dict(t='Later phases', s='more agents and platforms', c='gray', items=['→ Frameworks and protocols (9, 12)', '→ Architectures and HITL (10)', '→ Multi-agent systems (11)'], foot=('PHASE', '9–12'))])


# M11
def m11_recap():
    return t_cards([
        ('8.1', 'An agent is a loop', 'Sense, decide, act', 'blue'), ('8.2', 'Five parts', 'Log each one', 'blue'),
        ('8.3', 'Plan, act, observe', 'Reflect; stop honestly', 'teal'), ('8.4', 'Validated tools', 'Errors go back', 'teal'),
        ('8.5', 'Write and retrieve', 'Supersede stale facts', 'purple'), ('8.6', 'Context budget', 'Compact, fetch late', 'purple'),
        ('8.7', 'Plan and re-plan', 'Execute cheaply', 'amber'), ('8.8', 'Name by behavior', 'Controls follow type', 'amber'),
        ('8.9', 'Status and confirm', 'Only what matters', 'green'), ('8.10', 'The blueprint', 'Guardrails, logs', 'green')], cols=5, cls='ts')


def m11_project():
    return t_flow([('1 · PEAS', 'one real task', 'blue'), ('2 · Tools', 'two schemas', 'teal'), ('3 · Loop', 'step limit', 'amber'), ('4 · Guards', 'confirm risky', 'purple'), ('5 · Log', 'trace 3 requests', 'green')],
                  details=[['Write it first'], ['Validate', 'every call'], ['Honest fallback'], ['In code'], ['Show the', 'reviewer']],
                  banner=('MINI PROJECT · ABOUT 4 HOURS', 'Extend the 8.10 notebook into an agent for one task from your work, then present its layer-by-layer trace as you would to a risk reviewer.', 'amber'))


def m11_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the ten Colab notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 9: Frameworks', ['The ecosystem: orchestration frameworks, cloud builders, MCP and A2A'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter’s folded section has the sources and full detail'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Define, design and review a single agent: its loop, tools, memory, context, planning, UX and controls.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 8 is the flagship: what agents are, how they work inside, and how to build a single agent that a risk reviewer would accept."),
        S(title='Phase 8 Map: 12 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="The arc runs from the definition of an agent to a complete single-agent blueprint."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'Purple = <b>risk</b> or a gate', 'Numbers from <b>notebooks</b>', 'No API keys needed'], notes="The notebooks use a rule-based stand-in for the LLM so the mechanics are visible."),
    ]),
    mod(1, 'What Is an Agent', 'blue', 'Agent', 'What makes something an agent, and what does an LLM change?',
        tp(1, [('The loop', 'sense, decide, act', 'blue'), ('PEAS', 'describe the task', 'blue'), ('Agent types', 'reflex to model-based', 'green')]),
        ['Define an <b>agent</b>', 'Write <b>PEAS</b>', 'Compare <b>agent types</b>', 'Say what an <b>LLM</b> adds'], "Definitions decide controls: something that acts needs more than something that answers.",
        [S(title='An Agent Is a Loop', svg=m1_loop, acc='blue', bullets=['<b>Sense</b>', '<b>Decide</b>', '<b>Act</b>', '<b>Repeat</b>'], notes="The loop and the ability to act are the definition, not the model inside."),
         S(title='PEAS: Describe the Task First', svg=m1_peas, acc='blue', bullets=['<b>Performance</b>', '<b>Environment</b>', '<b>Actuators</b>', '<b>Sensors</b>'], notes="Ask learners to write PEAS for one agent in their own work."),
         S(title='Reflex, Model-Based, Single Call', svg=m1_types, acc='green', bullets=['Single call: <b>9%</b>', 'Reflex: <b>61%</b>', 'Model-based: <b>100%</b>', 'State <b>wins</b>'], notes="From the 8.1 notebook.")],
        [('Calling one LLM call an agent', 'Wrong controls for what it does', 'Ask: does it loop, can it act?'), ('No PEAS', 'Unclear success and permissions', 'Write four PEAS lines first'),
         ('Assuming the LLM is enough', 'Loops, overspends, oversteps', 'Explicit goals, limits, stop'), ('Unbounded actuators', 'Scope creep into actions', 'List allowed actions explicitly'),
         ('No performance measure', 'Cannot tell if it works', 'Define the metric up front')],
        ['A <b>loop</b>', '<b>PEAS</b> first', '<b>State</b> matters', '<b>Limits</b> stay'], "An LLM is a powerful decide step; everything else still needs design."),
    mod(2, 'Anatomy', 'blue', 'Anatomy', 'What are the parts inside an LLM agent, and where can each fail?',
        tp(2, [('Five parts', 'and their failures', 'amber'), ('One request', 'traced through', 'teal'), ('Memory', 'switched off', 'red')]),
        ['Name the <b>five parts</b>', 'Trace a <b>request</b>', 'Explain <b>memory</b>', 'Log each <b>part</b>'], "Knowing the parts turns “the AI got it wrong” into a diagnosis.",
        [S(title='Five Parts and Their Failures', svg=m2_parts, acc='amber', bullets=['<b>Perception</b>', '<b>Reasoning</b>', '<b>Memory</b>', '<b>Action</b>, <b>tools</b>'], notes="Chapters 8.3 to 8.6 open each part in depth."),
         S(title='One Request Through Five Parts', svg=m2_flow, acc='teal', bullets=['Context <b>built</b>', 'LLM <b>decides</b>', 'Call <b>checked</b>', 'Result <b>remembered</b>'], notes="From the 8.2 notebook's payments agent."),
         S(title='Switch Memory Off', svg=m2_memory, acc='red', bullets=['With memory: <b>2</b> calls', 'Again: <b>0</b>', 'Without: <b>6</b> identical', '<b>Step limit</b> saved it'], notes="A step limit is what stopped the runaway.")],
        [('One black box', 'Untraceable incidents', 'Log each part separately'), ('No step limit', 'Runaway loops', 'Cap steps and cost'),
         ('Model calls tools directly', 'Unsafe calls reach systems', 'Checked action step first'), ('Results not stored', 'Repeated lookups', 'Write results to memory'),
         ('Unclear context', 'Model reasons over gaps', 'Inspect the assembled context')],
        ['<b>Five</b> parts', 'Check <b>actions</b>', 'Keep <b>memory</b>', 'Log <b>each</b>'], "Ask: in your last AI incident, which part failed?"),
    mod(3, 'The Agent Loop', 'teal', 'Loop', 'How does an agent work through tasks whose steps depend on each other?',
        tp(3, [('One turn', 'plan, act, observe, reflect', 'teal'), ('Results', 'one pass vs loop', 'green'), ('Stopping', 'goal, budget, person', 'purple')]),
        ['Run <b>plan-act-observe</b>', 'Use <b>ReAct</b>', 'Add <b>reflection</b>', 'Stop <b>honestly</b>'], "Real tasks have dependent steps; the loop handles them.",
        [S(title='Plan, Act, Observe, Reflect', svg=m3_loop, acc='teal', bullets=['<b>Plan</b> from results', '<b>Act</b>', '<b>Observe</b>', '<b>Reflect</b> after failure'], notes="ReAct and Reflexion are the two key papers."),
         S(title='One Pass vs a Loop', svg=m3_results, acc='green', bullets=['One pass: <b>3/15</b>', 'Loop: <b>6/15</b>', '+ reflection: <b>15/15</b>', '<b>2.6</b> steps avg'], notes="From the 8.3 notebook."),
         S(title='Every Loop Needs a Stop', svg=m3_stop, acc='purple', bullets=['<b>Goal</b> reached', '<b>Budget</b> used', '<b>Person</b> needed', 'Never <b>invent</b>'], notes="An invented answer at budget exhaustion is the worst outcome.")],
        [('Planning dependent steps up front', 'Guessed values used later', 'Let each step use the last result'), ('Repeating failed steps', 'Budget burned on one dead end', 'Reflect, change approach'),
         ('No stop condition', 'Runaway cost', 'Cap steps and cost'), ('Forced answer at budget', 'Invented results', 'Honest fallback'),
         ('Unlogged thoughts', 'Hard to audit decisions', 'Log thought, action, observation')],
        ['<b>Loop</b> on results', '<b>Reflect</b>', '<b>Stop</b>', '<b>Log</b> steps'], "Ask: where in your process does step 2 depend on step 1’s result?"),
    mod(4, 'Tool Use', 'teal', 'Tools', 'How does an agent call real systems safely?',
        tp(4, [('Tool definition', 'name, description, schema', 'blue'), ('Validation', '500 calls', 'teal'), ('Parallel calls', 'when and when not', 'gray')]),
        ['Write a <b>tool definition</b>', 'Validate <b>every call</b>', 'Return <b>errors</b>', 'Parallelize <b>reads</b>'], "Tools are where model mistakes become real-world errors.",
        [S(title='A Tool Definition', svg=m4_def, acc='blue', bullets=['<b>Name</b>', '<b>When</b> to use', '<b>Schema</b>', 'Rules in <b>code</b>'], notes="Descriptions that say when to use a tool improve selection."),
         S(title='Validate, Return the Error, Retry', svg=m4_validate, acc='teal', bullets=['<b>69</b> caught', '<b>62</b> fixed', '<b>7</b> escalated', '<b>0</b> bad calls ran'], notes="From the 8.4 notebook."),
         S(title='Sequential or Parallel', svg=m4_parallel, acc='gray', bullets=['Sequential: <b>2.0 s</b>', 'Parallel: <b>0.9 s</b>', '<b>Reads</b> only', 'Writes in <b>order</b>'], notes="Parallel writes invite race conditions.")],
        [('Vague descriptions', 'Wrong tool, wrong time', 'Say when to use it'), ('No validation', 'Bad calls hit systems', 'Validate schema and rules'),
         ('Rules only in prompt', 'Talked around', 'Enforce limits in code'), ('Parallel writes', 'Races, double actions', 'Parallelize reads only'),
         ('Too many overlapping tools', 'Confused selection', 'Few, distinct tools')],
        ['<b>Describe</b> well', '<b>Validate</b>', '<b>Return</b> errors', 'Reads in <b>parallel</b>'], "Ask learners which of their tools change state."),
    mod(5, 'Memory', 'purple', 'Memory', 'What should an agent remember, and how does it recall the right thing?',
        tp(5, [('Four kinds', 'and two policies', 'purple'), ('Retrieval', 'and staleness', 'purple'), ('Write vs retrieve', 'design both', 'blue')]),
        ['Name <b>four kinds</b>', 'Design <b>write</b> policy', 'Design <b>retrieval</b>', 'Stop <b>stale</b> facts'], "Memory delights users when right and causes complaints and breaches when wrong.",
        [S(title='Four Kinds of Memory', svg=m5_kinds, acc='purple', bullets=['<b>Working</b>', '<b>Episodic</b>', '<b>Semantic</b>', '<b>Procedural</b>'], notes="MemGPT (Packer et al., 2023); Generative Agents (Park et al., 2023)."),
         S(title='Retrieval and Staleness', svg=m5_retrieval, acc='purple', bullets=['Recency: <b>0/5</b>', 'Relevance: <b>5/5</b>', 'But returns <b>stale</b>', '<b>Supersede</b> fixes it'], notes="From the 8.5 notebook."),
         S(title='Write and Retrieve Policies', svg=m5_policy, acc='blue', bullets=['Write <b>selectively</b>', 'Never <b>secrets</b>', 'Score <b>three</b> ways', 'Allow <b>deletion</b>'], notes="Privacy teams should review the write policy.")],
        [('Storing everything', 'Noise and sensitive data kept', 'Write selectively'), ('Relevance only', 'Stale facts win', 'Add recency; supersede'),
         ('No deletion', 'Privacy requests fail', 'Delete by person and type'), ('Hidden memory', 'Users surprised', 'Show what is remembered'),
         ('Untested retrieval', 'Wrong recall unnoticed', 'Test with known answers')],
        ['<b>Write</b> selectively', '<b>Score</b> retrieval', '<b>Supersede</b>', 'Allow <b>forgetting</b>'], "Ask: what must your agent never remember?"),
    mod(6, 'Context Engineering', 'purple', 'Context', 'What should the model see at each step of a long task?',
        tp(6, [('Four practices', 'altitude, tools, JIT, long', 'purple'), ('A long task', 'four strategies', 'purple'), ('Just in time', 'vs loading all', 'green')]),
        ['Treat context as a <b>budget</b>', 'Set prompt <b>altitude</b>', 'Fetch <b>just in time</b>', '<b>Compact</b> long tasks'], "Long tasks overflow any context; what is dropped decides what goes wrong.",
        [S(title='Context Is a Budget', svg=m6_budget, acc='purple', bullets=['Right <b>altitude</b>', 'Few <b>tools</b>', '<b>Just in time</b>', '<b>Compact</b>'], notes="Anthropic's guidance on context engineering frames context as a finite resource."),
         S(title='An 80-Turn Review', svg=m6_results, acc='purple', bullets=['Keep all: <b>3/8</b>', 'Window: <b>2/8</b>', 'Compaction: <b>8/8</b>', 'Notes: <b>8/8</b>'], notes="From the 8.6 notebook."),
         S(title='Just-in-Time Retrieval', svg=m6_jit, acc='green', bullets=['Up front: <b>50,663</b>', 'JIT: <b>2,755</b>', '<b>13×</b> over budget', 'Fetch <b>late</b>'], notes="Identifiers in context, content on demand.")],
        [('Stuffing context', 'Cost up, facts missed', 'Index + fetch just in time'), ('Dropping oldest turns', 'Early facts vanish', 'Compact or write notes'),
         ('Overlapping tools', 'Hesitation, wrong picks', 'Few distinct tools'), ('Brittle prompt rules', 'Fails on new cases', 'Principles with examples'),
         ('No budget check', 'Silent truncation', 'Measure tokens each step')],
        ['<b>Budget</b>', 'Fetch <b>late</b>', '<b>Compact</b>', 'Take <b>notes</b>'], "Dropped context raises no error; the agent simply no longer knows."),
    mod(7, 'Planning', 'amber', 'Planning', 'Should an agent plan ahead or decide step by step?',
        tp(7, [('Two axes', 'commit and shape', 'amber'), ('Results', '2,000 tasks', 'amber'), ('Choosing', 'by task', 'teal')]),
        ['Place strategies on <b>two axes</b>', 'Use <b>plan-and-execute</b>', 'Add <b>re-planning</b>', 'Choose by <b>task</b>'], "The strategy sets both the bill and the failure rate.",
        [S(title='Two Axes of Planning', svg=m7_axes, acc='amber', bullets=['<b>Step by step</b>', '<b>Plan first</b>', '<b>Chain</b>', '<b>Tree / graph</b>'], notes="Chain-of-thought and tree-of-thought came in Phase 5."),
         S(title='Plan, Execute, Re-plan', svg=m7_results, acc='amber', bullets=['ReAct: <b>6.9</b> calls', 'Blind plan: <b>38.7%</b>', 'Re-plan: <b>94.7%</b>', 'With <b>1.84</b> calls'], notes="From the 8.7 notebook."),
         S(title='Choosing a Strategy', svg=m7_choose, acc='teal', bullets=['Stable → <b>plan</b>', 'Variable → <b>ReAct</b>', 'Options → <b>tree</b>', 'Execute <b>cheaply</b>'], notes="Many back-office processes are stable enough to plan first.")],
        [('Blind plans', 'One failure fails all', 'Check and re-plan'), ('Big model every step', 'Cost and latency balloon', 'Cheap executor'),
         ('Tree search everywhere', 'Many times the cost', 'Only for real alternatives'), ('No plan review', 'Unsafe steps unseen', 'Show plans for approval'),
         ('Unbounded re-planning', 'Loops of re-planning', 'Cap re-plans')],
        ['<b>Plan</b> first if stable', '<b>Re-plan</b>', 'Execute <b>cheaply</b>', '<b>Cap</b> retries'], "Plans are also a great artifact for human review."),
    mod(8, 'Terminology', 'amber', 'Terms', 'Agent, workflow, assistant, copilot, chatbot: what is the difference?',
        tp(8, [('Two questions', 'who decides, how much', 'amber'), ('Five names', 'one table', 'teal'), ('Mislabels', 'and controls', 'purple')]),
        ['Ask the <b>two questions</b>', 'Separate <b>workflow</b> from <b>agent</b>', 'Classify by <b>behavior</b>', 'Match <b>controls</b>'], "Controls follow the type, so names matter.",
        [S(title='Two Questions, Five Names', svg=m8_questions, acc='amber', bullets=['Who <b>decides</b>?', 'Answers, suggests, <b>acts</b>?', 'Code → <b>workflow</b>', 'Model + acts → <b>agent</b>'], notes="Anthropic's “Building effective agents” draws the workflow/agent line."),
         S(title='The Five Terms', svg=m8_table, acc='teal', bullets=['<b>Chatbot</b>', '<b>Assistant</b>', '<b>Copilot</b>', '<b>Workflow</b>, <b>agent</b>'], notes="Start with the simplest that works."),
         S(title='Names vs Behavior', svg=m8_labels, acc='purple', bullets=['<b>2 of 8</b> mislabeled', '“Agent” → <b>workflow</b>', '“Copilot” → <b>agent</b>', 'Controls <b>follow</b>'], notes="From the 8.8 notebook.")],
        [('Trusting the label', 'Wrong controls', 'Classify by behavior'), ('Agent where workflow fits', 'Less predictable, costlier', 'Workflow for known steps'),
         ('“Copilot” = human approves', 'Unreviewed actions', 'List unreviewed actions'), ('One control set for all', 'Over- or under-control', 'Controls per type'),
         ('Unclear ownership', 'Nobody accountable', 'Name an owner per system')],
        ['<b>Who</b> decides?', '<b>How much</b> alone?', '<b>Behavior</b> not name', 'Controls <b>follow</b>'], "Ask learners to classify three systems they use."),
    mod(9, 'Agent UX', 'green', 'UX', 'How should people experience and oversee an agent?',
        tp(9, [('Four moments', 'before to over time', 'green'), ('Status', 'by duration', 'teal'), ('Confirmation', 'what matters', 'purple')]),
        ['Set <b>expectations</b>', 'Match <b>status</b> to time', 'Confirm <b>risky</b> actions', 'Design for <b>errors</b>'], "In regulated settings, good UX is a control.",
        [S(title='Four Moments', svg=m9_moments, acc='green', bullets=['<b>Before</b>', '<b>During</b>', '<b>When wrong</b>', '<b>Over time</b>'], notes="Amershi et al. validated the guidelines against real products."),
         S(title='Status by Duration', svg=m9_status, acc='teal', bullets=['&lt;0.1 s: <b>nothing</b>', '&lt;1 s: <b>indicator</b>', '&lt;10 s: <b>spinner</b>', '&gt;10 s: <b>progress</b>'], notes="Nielsen's limits date from 1993 and still hold."),
         S(title='Confirm What Matters', svg=m9_confirm, acc='purple', bullets=['Everything: <b>100</b>', 'Two-property: <b>47</b>', '<b>Irreversible</b>', '<b>High impact</b>'], notes="From the 8.9 notebook.")],
        [('Confirm everything', 'Rubber-stamping', 'Irreversible or high impact only'), ('Silent long tasks', 'Retries, abandonment', 'Progress; let users leave'),
         ('Overclaiming', 'Misplaced trust', 'State limits up front'), ('No undo', 'Costly mistakes', 'Offer undo where real'),
         ('Hidden memory', 'Surprised users', 'Show and edit memory')],
        ['<b>Expectations</b>', '<b>Status</b>', '<b>Confirm</b> wisely', '<b>Undo</b>'], "A confirmation should show exactly what will happen."),
    mod(10, 'Blueprint', 'green', 'Blueprint', 'What does a complete, reviewable single agent look like?',
        tp(10, [('The layers', 'guardrails to logs', 'green'), ('Three requests', 'traced', 'green'), ('Scope', 'and what comes next', 'gray')]),
        ['Name the <b>layers</b>', 'Trace a <b>request</b>', 'Place <b>controls</b>', 'Know the <b>scope</b>'], "This is what a model-risk committee asks to see.",
        [S(title='The Single-Agent Blueprint', svg=m10_layers, acc='green', bullets=['<b>Guard</b> input', '<b>Context</b> + plan', '<b>Validate</b> + confirm', '<b>Guard</b> output'], notes="Anthropic and OpenAI describe the same shape."),
         S(title='Three Requests, Traced', svg=m10_trace, acc='green', bullets=['Status: <b>answered</b>', 'Refund: <b>declined</b>', 'Injection: <b>blocked</b>', '<b>12</b> log entries'], notes="From the 8.10 notebook."),
         S(title='What This Blueprint Covers', svg=m10_scope, acc='gray', bullets=['<b>One</b> agent', 'Frameworks: <b>9, 12</b>', 'Architectures: <b>10</b>', 'Multi-agent: <b>11</b>'], notes="Phase 9 surveys the frameworks that build this shape.")],
        [('Input-only guardrails', 'Injections via tool results', 'Check tool results too'), ('Confirmation in the prompt', 'Skipped under pressure', 'Enforce in code'),
         ('No per-layer logs', 'Unreconstructable incidents', 'Log each layer with an ID'), ('No budgets', 'Runaway cost', 'Step and cost limits'),
         ('Design only “LLM + tools”', 'Review rejected', 'Map controls to layers')],
        ['<b>Layers</b>', 'Controls in <b>code</b>', '<b>Log</b> everything', 'Know <b>scope</b>'], "Ask learners to map their agent’s controls to these layers."),
    dict(id=11, name='Wrap-up', c='gray', slides=[
        S(title='Phase 8 in One Slide', svg=m11_recap, acc='amber', bullets=['Ten chapters, <b>ten ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>frameworks</b>'], notes="Ask learners to explain one idea per chapter."),
        S(title='Mini Project: Your Own Agent', svg=m11_project, acc='amber', bullets=['<b>PEAS</b>', '<b>Tools</b>', '<b>Loop</b>', '<b>Guards</b> and <b>logs</b>'], notes="The trace is the artifact a reviewer would expect."),
        S(title='What’s Next', svg=m11_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 9</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'], notes="Phase 9 maps the frameworks and protocols that build agents."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

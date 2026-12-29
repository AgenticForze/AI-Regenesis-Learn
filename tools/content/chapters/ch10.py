import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from mkch import write, fd
D = 'phase-10-agentic-architectures.html'
P = WORK + '/new/10-agentic-architectures/'
U = '/docs/agentic-architectures/'
A = '/docs/agents-foundations/'
F = '/docs/agentic-frameworks-landscape/'
NB = 'notebooks/phase-10/'

write(P + '10-1-the-four-core-agentic-design-patterns.mdx', dict(
    ch='10.1', deck=D, n=4, level='Intermediate', minutes=15, hands=15,
    summary='Andrew Ng’s four agentic design patterns (reflection, tool use, planning and multi-agent collaboration), what each one fixes, and why they compound when combined.',
    prereqs=[('8.3 The agent loop', A + '8-3-the-agent-loop-plan-act-observe-reflect-react-and-beyond'), ('8.10 Single-agent blueprint', A + '8-10-single-agent-reference-architecture-blueprint')],
    objectives=['Name the four agentic design patterns', 'Link each pattern to the Phase 8 mechanism behind it', 'Explain which errors each pattern removes', 'Explain why the patterns compound'],
    minute=['Four patterns (Ng, 2024): **reflection** (check and improve), **tool use** (call what the model can’t do reliably), **planning** (think several steps ahead), **multi-agent collaboration** (split work across roles).',
            'Three are labels for Phase 8 machinery; multi-agent collaboration is new and gets Phase 11.',
            'They **compound** because each removes a different kind of error.'],
    why="Most agent designs in production are combinations of these four patterns. Naming them gives teams a shared vocabulary for design reviews, and knowing what each fixes stops teams adding a pattern that cannot help with the failure they actually have.",
    idea='''### Writing with a backspace

Andrew Ng compared a single model call to writing an essay "with no backspacing allowed". Agentic workflows give the model several passes.

| Pattern | What it adds | Phase 8 link | Removes |
| --- | --- | --- | --- |
| **Reflection** | Critique and retry | Reflexion (8.3) | Errors a checker can spot |
| **Tool use** | Calculators, search, APIs | Tools and function calling (8.2, 8.4) | Errors in what models do badly (arithmetic, lookups) |
| **Planning** | Several steps ahead | ReAct, plan-and-execute (8.3, 8.7) | Skipped or out-of-order steps |
| **Multi-agent** | Specialized roles | New: Phase 11 | Overloaded prompts and contexts |

### Why they compound

Each pattern targets a **different** failure, so their gains stack. Adding the same kind of fix twice gives little.

### When not to add one

Every pattern costs latency and tokens. Add one only when evaluation shows the failure it removes.

Step through the patterns stacking.''',
    flow=fd('Four patterns, four kinds of error',
            [('one', 'One pass', 'no backspace', 90, 130, 140, 'model'), ('tu', 'Tool use', 'arithmetic, lookups', 270, 60, 170, 'process'),
             ('rf', 'Reflection', 'check and retry', 460, 60, 160, 'process'), ('pl', 'Planning', 'no skipped steps', 650, 60, 170, 'process'),
             ('ma', 'Multi-agent', 'Phase 11', 460, 210, 150, 'data'), ('ok', 'Fewer errors', None, 720, 210, 140, 'output')],
            [('one', 'tu'), ('tu', 'rf'), ('rf', 'pl'), ('pl', 'ok'), ('ma', 'ok', ", dashed: true")],
            [('One pass', 'The model answers in one go; any slip survives.', ['one'], []),
             ('Tool use', 'A calculator or API does what the model does badly.', ['tu'], ['one>tu']),
             ('Reflection and planning', 'A check catches remaining errors; a plan stops skipped steps.', ['rf', 'pl'], ['tu>rf', 'rf>pl']),
             ('Combined', 'Each removes a different error, so gains stack. Multi-agent comes in Phase 11.', ['ok', 'ma'], ['pl>ok', 'ma>ok'])]),
    ex_title='1,000 multi-step fee questions',
    example='''The stand-in model slips on 4% of reasoning steps, 6% of arithmetic steps, and skips a step on a quarter of long tasks.

| Design | Correct |
| --- | --- |
| One pass | 55.9% |
| + tool use (calculator) | 71.4% |
| + reflection (a critic catches 70% of wrong answers; one retry) | 85.4% |
| + planning | **93.8%** |

Each step up removes a different kind of error.''',
    nb=NB + '10-1-four-patterns-compound.ipynb', nb_min=15, nb_title='The four patterns, and how they compound',
    nb_text='You will add tool use, reflection and planning one at a time and see which errors each removes. Then weaken the critic.',
    mistakes=[('Adding patterns without a measured failure.', 'more latency and cost for no gain.', 'add a pattern only for an error you can see in evaluation.'),
              ('Reflection without an external check.', 'the model approves its own mistakes.', 'ground the critic in tests, tools or sources.'),
              ('Multi-agent by default.', 'coordination overhead on a simple task.', 'start single-agent; split only when needed (Phase 11).')],
    uc=dict(finance=[('A fee calculator that stopped guessing', 'A client-service assistant computed account fees in its head and was wrong often enough to cause complaints.', 'Tool use moved arithmetic to the fee engine; a reflection step compares the answer with the fee schedule before replying.', 'Model arithmetic on money is a predictable source of small, costly errors.')],
            healthcare=[('Planning a discharge checklist', 'A discharge assistant sometimes skipped medication reconciliation on complex cases.', 'A planning step lists every required section before drafting; reflection checks the draft against the list.', 'A skipped step in a discharge summary can harm a patient after they leave.')]),
    quiz=[('Which four patterns did Ng name?', ['Train, test, tune, deploy', 'Reflection, tool use, planning, multi-agent collaboration', 'RAG, fine-tuning, prompting, caching', 'Graph, crew, handoff, chain'], 1, 'From The Batch, 2024.'),
          ('Which pattern removes arithmetic slips?', ['Reflection', 'Tool use', 'Planning', 'Multi-agent'], 1, 'A calculator never slips.'),
          ('Which pattern is genuinely new to this course?', ['Reflection', 'Tool use', 'Planning', 'Multi-agent collaboration'], 3, 'Phase 11 covers it.'),
          ('In the notebook, what did all three patterns reach?', ['55.9%', '71.4%', '93.8%', '100%'], 2, 'From 55.9% with one pass.'),
          ('Why do the patterns compound?', ['They use bigger models', 'Each removes a different kind of error', 'They are cheaper', 'They skip evaluation'], 1, 'Different errors, stacked gains.')],
    takeaways=['Reflection, tool use, planning, multi-agent.', 'Each removes a different error.', 'Add a pattern only for a measured failure.'],
    next='[10.2 Reactive vs Deliberative vs Hybrid](./10-2-reactive-vs-deliberative-vs-hybrid-agent-architectures.mdx).',
    deeper='each pattern traced to its source, and the evidence for compounding'))

write(P + '10-2-reactive-vs-deliberative-vs-hybrid-agent-architectures.mdx', dict(
    ch='10.2', deck=D, n=9, level='Intermediate', minutes=15, hands=12,
    summary='Three ways to structure an agent’s control: reactive (fast rules, no world model), deliberative (model the world and plan) and hybrid (both, in layers). Where the ideas came from in robotics and how they map onto LLM agents.',
    prereqs=[('8.7 Planning strategies', A + '8-7-planning-and-reasoning-strategies-for-agents'), ('10.1 Four patterns', U + '10-1-the-four-core-agentic-design-patterns')],
    objectives=['Describe reactive, deliberative and hybrid control', 'Trace each to its robotics origin', 'Map the three layers onto an LLM agent', 'Decide which events belong in which layer'],
    minute=['**Reactive**: fast condition-action rules, no world model (a thermostat; Brooks’ subsumption).',
            '**Deliberative**: build a model and plan before acting (Shakey and STRIPS): thorough but slow.',
            '**Hybrid**: a fast reactive layer for what can’t wait, a planning layer for what needs thought, and a sequencer between them.'],
    why="Some decisions must happen in milliseconds (blocking a fraudulent card), others deserve minutes of reasoning (resolving a dispute). An agent that plans everything is too slow; one that only reacts can’t handle anything complex. Production systems need both, deliberately layered.",
    idea='''### Three architectures

| | Reactive | Deliberative | Hybrid |
| --- | --- | --- | --- |
| World model | None | Explicit | In the planning layer |
| Speed | Milliseconds | Seconds to minutes | Both |
| Strength | Never waits | Handles complex goals | Both |
| Origin | Brooks’ subsumption (1986) | Shakey, STRIPS (1966–72) | Three-layer architectures (Gat 1998) |

### Not the same as 8.7

Chapter 8.7 compared reasoning strategies **inside** one plan step. This chapter is about how the **whole control system** is layered.

### In LLM agents

- **Reactive layer**: code, rules or a small classifier: block, hold, route.
- **Deliberative layer**: the LLM loop that plans and reasons.
- **Sequencer**: the orchestration that decides which layer handles an event (Chapter 10.3).

A useful hybrid trick: take a **safe reflex now** (hold the card) and **deliberate after** (review and release).

Step through the layers.''',
    flow=fd('A hybrid agent in three layers',
            [('ev', 'Event', 'alert or dispute', 90, 130, 150, 'data'), ('sq', 'Sequencer', 'which layer?', 280, 130, 140, 'decision'),
             ('re', 'Reactive layer', 'rules, ms', 480, 50, 170, 'process'), ('de', 'Deliberative layer', 'LLM plan, seconds', 480, 210, 190, 'model'),
             ('ac', 'Action', None, 720, 130, 120, 'output')],
            [('ev', 'sq'), ('sq', 're', ", label: 'urgent'"), ('sq', 'de', ", label: 'complex'"), ('re', 'ac'), ('de', 'ac'), ('re', 'de', ", dashed: true, label: 'review'")],
            [('An event arrives', 'A fraud alert or a customer dispute.', ['ev'], []),
             ('The sequencer routes it', 'Urgent and clear goes to the reactive layer; complex goes to planning.', ['sq'], ['ev>sq']),
             ('React or deliberate', 'Rules act in milliseconds; the LLM plans in seconds.', ['re', 'de'], ['sq>re', 'sq>de']),
             ('Safe reflex, then review', 'Ambiguous alerts get a safe immediate action, then a planned review.', ['ac'], ['re>ac', 'de>ac', 're>de'])]),
    ex_title='fraud alerts and disputes',
    example='''1,000 events: 70% fraud alerts that must be acted on within 0.2 s (15% of them ambiguous), 30% disputes that need 2 to 6 s of planning.

| Design | Alerts acted on in 0.2 s | Alerts handled correctly | Disputes solved |
| --- | --- | --- | --- |
| Reactive only | 100% | 91.6% | 0% |
| Deliberative only | 0% | 98.9% | 100% |
| Hybrid | **100%** | **98.3%** | **100%** |

The hybrid holds ambiguous cards at once (a safe reflex), then reviews them with the planning layer.''',
    nb=NB + '10-2-reactive-deliberative-hybrid.ipynb', nb_min=12, nb_title='Reactive, deliberative and hybrid control',
    nb_text='You will run three control designs on alerts and disputes and compare speed and correctness. Then map your own agent’s steps onto the layers.',
    mistakes=[('Putting the LLM on the fast path.', 'deadlines missed on urgent events.', 'use rules or a small classifier for millisecond decisions.'),
              ('Rules for complex judgment.', 'brittle decisions on cases nobody anticipated.', 'send complex cases to the planning layer.'),
              ('No safe default for ambiguous events.', 'either a risky guess or a missed deadline.', 'take a reversible safe action, then deliberate.')],
    uc=dict(finance=[('Card holds within milliseconds, reviews within minutes', 'A card issuer’s LLM-based fraud agent could not respond inside the authorization window.', 'Rules now hold or allow at authorization time; the LLM agent reviews held transactions and releases or escalates them.', 'An LLM on the authorization path either times out or forces a guess.')],
            healthcare=[('Alarm handling in a monitoring agent', 'A ward-monitoring assistant tried to reason about every vital-sign alarm before notifying anyone.', 'Hard thresholds page a nurse immediately; the planning layer summarizes context and trends for the responder.', 'Deliberating before a critical alarm delays care.')]),
    quiz=[('What does a reactive architecture lack?', ['Speed', 'A world model', 'Rules', 'Sensors'], 1, 'It acts on the current input only.'),
          ('Which classic system is deliberative?', ['A thermostat', 'Shakey with STRIPS planning', 'Subsumption robots', 'A light switch'], 1, 'Sense, model, plan, act.'),
          ('What does a hybrid add between the layers?', ['A database', 'A sequencer that routes events', 'A second LLM', 'Nothing'], 1, 'It decides which layer handles what.'),
          ('In the notebook, what did the hybrid achieve on alerts?', ['0% within 0.2 s', '100% within 0.2 s and 98.3% correct', '50% correct', '100% wrong'], 1, 'Fast and accurate.'),
          ('What should an ambiguous urgent event get?', ['A slow plan', 'A safe reversible action now, then review', 'Nothing', 'A random choice'], 1, 'Safe reflex, then deliberate.')],
    takeaways=['Reactive for what can’t wait.', 'Deliberative for what needs thought.', 'Hybrid layers both, with a sequencer.'],
    next='[10.3 State Machines and Graph Orchestration](./10-3-state-machine-and-graph-based-agent-orchestration.mdx).',
    deeper='subsumption, Shakey and STRIPS, three-layer architectures and the LLM mapping'))

write(P + '10-3-state-machine-and-graph-based-agent-orchestration.mdx', dict(
    ch='10.3', deck=D, n=14, level='Intermediate', minutes=15, hands=15,
    summary='Orchestrating agents as state machines and graphs: nodes, conditional edges, cycles and shared state; checkpointing so a run can pause for a person and resume; and how LangGraph and AWS Step Functions implement the idea.',
    prereqs=[('8.3 The agent loop', A + '8-3-the-agent-loop-plan-act-observe-reflect-react-and-beyond'), ('9.2 Orchestration frameworks', F + '9-2-orchestration-frameworks-at-a-glance')],
    objectives=['Model a process as states and guarded transitions', 'Build a graph with conditional edges and a bounded cycle', 'Checkpoint state to pause and resume', 'Compare explicit graphs with a freeform ReAct loop'],
    minute=['Draw the possible next moves **in advance**: nodes for steps, edges for allowed transitions, some conditional.',
            '**Cycles** let a step repeat (request a missing document); **checkpoints** save state so a run can pause for approval and resume.',
            'Every path is visible and **testable** before a case runs: the main advantage over a freeform loop.'],
    why="Regulated processes need to show, in advance, every path a case can take, and to stop for a signature and pick up exactly where they left off, sometimes days later. Graph orchestration gives both, which is why it is the default for claims, onboarding and approvals.",
    idea='''### From state machines to graphs

- **State machine**: named states, transitions between them, and **guards** (conditions) on each transition.
- **Graph orchestration** adds **shared state** passed between nodes, nodes that call models or tools, and **cycles**.

### LangGraph and Step Functions

**LangGraph** builds a `StateGraph`: you add nodes (functions), edges and conditional edges, then compile it. A **checkpointer** saves state after each step, so a run can be interrupted and resumed. **AWS Step Functions** offers the same idea as managed infrastructure: states, choices, retries and waits for a callback.

### Explicit graph or freeform loop?

| | Explicit graph | Freeform ReAct loop |
| --- | --- | --- |
| Possible paths | Known in advance | Open-ended |
| Testing | Every path enumerable | Sample-based |
| Flexibility | Limited to drawn edges | High |
| Best for | Regulated processes | Open exploration |

Many systems combine them: a graph whose nodes may contain small loops (Chapter 10.4).

Step through one claim.''',
    flow=fd('A claims graph with a cycle and a checkpoint',
            [('in', 'Intake', None, 80, 130, 110, 'data'), ('rq', 'Request docs', None, 230, 220, 150, 'process'),
             ('as', 'Assess', None, 330, 130, 110, 'model'), ('ap', 'Approval', 'pause, checkpoint', 520, 50, 170, 'risk'),
             ('pay', 'Pay', None, 520, 210, 100, 'process'), ('end', 'End', None, 720, 130, 90, 'output')],
            [('in', 'as', ", label: 'docs ok'"), ('in', 'rq', ", label: 'missing'"), ('rq', 'in', ", dashed: true"), ('as', 'ap', ", label: '> 5,000'"), ('as', 'pay'), ('ap', 'pay'), ('pay', 'end')],
            [('Intake checks documents', 'A guard on the edge decides: documents complete, or request what is missing.', ['in', 'rq'], ['in>rq']),
             ('A bounded cycle', 'Requesting a document loops back to intake until the set is complete.', ['rq', 'in'], ['rq>in', 'in>as']),
             ('Pause for approval', 'Large payouts stop at approval; state is saved to a checkpoint.', ['as', 'ap'], ['as>ap']),
             ('Resume and finish', 'After a person approves, a new process loads the checkpoint and pays.', ['pay', 'end'], ['ap>pay', 'as>pay', 'pay>end'])]),
    ex_title='claim C-88, paused and resumed',
    example='''Before running anything, the notebook lists all **4 paths** through the graph (with the document loop bounded to one repeat), so each can have a test.

Then claim C-88 (7,500 claimed, one of three documents provided) runs:

intake → request docs → intake → request docs → intake → assess → **approval (paused, checkpoint saved)**

A new process loads the checkpoint ("resuming C-88 at approval after 2 document requests"), records the approver and runs **pay → end**. Final status: paid.''',
    nb=NB + '10-3-claims-graph-checkpoint.ipynb', nb_min=15, nb_title='A claims graph that loops, pauses and resumes',
    nb_text='You will build a claims graph, enumerate its paths, pause a case for approval and resume it from a checkpoint. Then add a fraud-check node.',
    mistakes=[('Unbounded cycles.', 'a case loops forever requesting documents.', 'cap repeats and route to a person after the limit.'),
              ('No checkpointing.', 'a restart or approval wait loses the case’s progress.', 'save state after every node.'),
              ('Hiding decisions inside nodes.', 'the drawn graph no longer shows the real paths.', 'put branching on edges, not buried in node code.')],
    uc=dict(finance=[('Onboarding that waits days for documents', 'A corporate-onboarding agent lost its progress whenever a client took days to send documents.', 'The flow became a graph with a document-request cycle and a checkpoint; it resumes when the document arrives.', 'Without checkpoints, long waits mean restarts, duplicate requests and frustrated clients.')],
            healthcare=[('Prior-authorization paths you can test', 'A prior-authorization agent’s freeform loop produced paths nobody had reviewed.', 'The process was drawn as a graph with every path enumerated and tested, including the peer-review pause.', 'Unreviewed paths in authorization decisions risk wrongful denials.')]),
    quiz=[('What does a guard on a transition do?', ['Encrypts it', 'Sets the condition for taking it', 'Deletes state', 'Calls the LLM'], 1, 'Conditions choose the edge.'),
          ('What lets a step repeat in a graph?', ['A checkpoint', 'A cycle', 'A guard', 'A prompt'], 1, 'An edge back to an earlier node.'),
          ('What does checkpointing allow?', ['Faster models', 'Pausing and resuming exactly where a run stopped', 'Fewer nodes', 'Parallel calls'], 1, 'State is saved after each step.'),
          ('In the notebook, how many paths did the graph have?', ['1', '2', '4', 'Infinite'], 2, 'With the loop bounded to one repeat.'),
          ('When is a freeform loop better than a graph?', ['Regulated approvals', 'Open-ended exploration', 'Payments', 'Never'], 1, 'Graphs suit known processes.')],
    takeaways=['Nodes, conditional edges, bounded cycles.', 'Checkpoint to pause and resume.', 'Enumerate and test every path.'],
    next='[10.4 Hybrid Deterministic and Non-Deterministic Orchestration](./10-4-hybrid-deterministic-non-deterministic-orchestration.mdx).',
    deeper='state machines, LangGraph’s StateGraph, conditional edges, checkpointing and Step Functions'))

write(P + '10-4-hybrid-deterministic-non-deterministic-orchestration.mdx', dict(
    ch='10.4', deck=D, n=19, level='Intermediate', minutes=15, hands=12,
    summary='Deciding, step by step, what to hard-code and what to hand to the model: a deterministic scaffold with non-deterministic islands, a checklist for each step, the failure modes at both extremes, and how to test the result.',
    prereqs=[('8.8 Workflow vs agent', A + '8-8-terminology-untangled-agent-workflow-assistant-copilot-chatbot'), ('10.3 Graph orchestration', U + '10-3-state-machine-and-graph-based-agent-orchestration')],
    objectives=['Explain the scaffold-and-islands design', 'Decide per step: hard-code or model', 'Recognize over-hard-coding and over-delegating', 'Test deterministic and model steps differently'],
    minute=['Real systems are a **deterministic scaffold** (code that always behaves the same) with **model islands** where inputs are too open for rules.',
            'Hard-code steps with enumerable inputs, known rules and outputs that must be identical every time; give the model genuinely open-ended steps.',
            'Over-hard-coding makes brittle rules; over-delegating adds random errors to steps code would never get wrong.'],
    why="Every step given to a model adds a small error rate and makes testing harder; every open-ended step forced into rules breaks on the first unusual case. Getting the split right is the single biggest lever on an agent’s reliability, and it is what auditors examine first.",
    idea='''### Scaffold and islands

Like passport control: the procedure is fixed for every traveler, but the officer’s judgment on who gets secondary screening is not a checklist. Code runs the procedure; the model makes the judgment calls.

### A checklist per step

| Question | If yes |
| --- | --- |
| Are the inputs enumerable and the rule known? | Hard-code |
| Must the output be identical every time (limits, calculations)? | Hard-code |
| Is the input open-ended (free text, documents)? | Model |
| Is the output regulated or customer-facing? | Model **plus** validation and a human gate |

### Two failure modes

- **Over-hard-coding**: endless rules for free text; breaks on new phrasing.
- **Over-delegating**: the model checks limits or routes by amount; occasional random errors on trivial steps.

### Testing

Unit-test deterministic steps exhaustively; evaluate model steps statistically with test sets; test the graph’s paths (10.3).

Step through one case.''',
    flow=fd('Deterministic scaffold, model islands',
            [('v', 'Validate format', 'code', 90, 130, 150, 'process'), ('l', 'Check limit', 'code', 250, 130, 130, 'process'),
             ('r', 'Read reason', 'model', 410, 60, 140, 'model'), ('rt', 'Route by amount', 'code', 410, 210, 160, 'process'),
             ('n', 'Draft note', 'model + check', 600, 130, 150, 'model'), ('o', 'Done', None, 750, 130, 90, 'output')],
            [('v', 'l'), ('l', 'r'), ('l', 'rt'), ('r', 'n'), ('rt', 'n'), ('n', 'o')],
            [('Code for clear rules', 'Format and limit checks always behave the same and can be fully tested.', ['v', 'l'], ['v>l']),
             ('Model for open input', 'Reading a free-text reason needs the model.', ['r'], ['l>r']),
             ('Code again for routing', 'Routing by amount is a rule: no reason to risk a model error.', ['rt'], ['l>rt']),
             ('Model with a check', 'The note is drafted by the model and validated before use.', ['n', 'o'], ['r>n', 'rt>n', 'n>o'])]),
    ex_title='2,000 payment exceptions, two designs',
    example='''Five steps per case: three rule-able (format, limit, routing) and two open-ended (read the reason, draft a note). The stand-in model is wrong 3% of the time on any step.

| Design | Errors on rule-able steps | Errors on open steps | Unit-testable steps |
| --- | --- | --- | --- |
| Everything to the model | 186 | 127 | 0 of 5 |
| Hybrid scaffold | **0** | 126 | **3 of 5** |

The hybrid removes every error on steps that never needed a model, and makes three steps exhaustively testable.''',
    nb=NB + '10-4-hybrid-orchestration.ipynb', nb_min=12, nb_title='Hard-code it or hand it to the model?',
    nb_text='You will compare an all-model design with a hybrid and apply the checklist to three steps. Then move one rule-able step back to the model.',
    mistakes=[('Letting the model do arithmetic and limits.', 'rare but random errors on trivial steps.', 'hard-code calculations, limits and routing.'),
              ('Regex for free text.', 'brittle rules break on new phrasing.', 'give open-ended input to the model, with validation.'),
              ('One test strategy for both.', 'model steps over-trusted or code steps under-tested.', 'unit-test code; evaluate model steps statistically.')],
    uc=dict(finance=[('Taking limit checks away from the model', 'A payments agent occasionally approved transfers above the client’s limit after long conversations.', 'Limit checks moved into code before the model sees the case; the model only explains the decision to the client.', 'A 1-in-300 error on a limit check is a regulatory breach at scale.')],
            healthcare=[('Free-text referral reasons, structured routing', 'A referral router used keyword rules that missed most real referral wording.', 'The model reads the free text into a fixed set of categories; code routes by category and urgency rules.', 'Rule-only routing silently misclassified urgent referrals with unusual wording.')]),
    quiz=[('What is the scaffold-and-islands design?', ['All model', 'Deterministic code with model steps where input is open-ended', 'All rules', 'Two models'], 1, 'Code runs the procedure; the model judges.'),
          ('Which step should be hard-coded?', ['Reading a complaint', 'Checking an amount against a limit', 'Drafting a letter', 'Summarizing a call'], 1, 'Enumerable, known, must be identical.'),
          ('What is over-delegating?', ['Too many people', 'Giving rule-able steps to the model', 'Too many tests', 'Too few tools'], 1, 'Adds needless random errors.'),
          ('In the notebook, how many rule-able errors did the hybrid make?', ['186', '127', '0', '3'], 2, 'Code does not slip.'),
          ('How should model steps be tested?', ['Not at all', 'Statistically, with evaluation sets', 'One example', 'In production only'], 1, 'Model outputs vary.')],
    takeaways=['Code for clear rules; model for open input.', 'Regulated outputs: model plus validation plus a gate.', 'Unit-test code; evaluate model steps.'],
    next='[10.5 Agent Sandboxing](./10-5-agent-sandboxing-and-code-execution-environments.mdx).',
    deeper='the decision checklist, failure modes, testing and documented patterns'))

write(P + '10-5-agent-sandboxing-and-code-execution-environments.mdx', dict(
    ch='10.5', deck=D, n=24, level='Intermediate', minutes=15, hands=15,
    summary='Why agents that run code need a sandbox, and four ways to build one: OS containers, gVisor, Firecracker microVMs and WebAssembly. What each boundary stops, where it fails, and how production systems combine them.',
    prereqs=[('8.4 Tool use', A + '8-4-tool-use-and-function-calling-deep-dive'), ('8.10 Single-agent blueprint', A + '8-10-single-agent-reference-architecture-blueprint')],
    objectives=['Explain why code execution is a different risk from a fixed tool', 'Compare containers, gVisor, Firecracker and WebAssembly', 'Apply time, memory, file and network limits', 'Choose a boundary for an agent’s code tool'],
    minute=['A fixed tool does only what it was built for; **code execution** runs an arbitrary program with whatever reach its process has.',
            'A **sandbox** restricts that program: little or no network, CPU and memory ceilings, a short life, nothing else reachable.',
            'Boundaries differ in strength: **containers** share the host kernel; **gVisor** and **Firecracker** add kernel or hardware isolation; **WebAssembly** grants only explicit capabilities.'],
    why="Data-analysis agents, coding assistants and spreadsheet tools all execute model-written code, and prompt injection can make that code malicious. Without a strong sandbox, one poisoned document can read secrets, reach internal systems or exhaust a shared server.",
    idea='''### The threat model

Model-written code can be wrong (an infinite loop), greedy (a memory bomb) or hostile (steered by injected text to read secrets or call out to the internet). Assume all three.

### Four boundaries

| Boundary | How it isolates | Strength |
| --- | --- | --- |
| **Containers** | Linux namespaces and cgroups; shared kernel | Weakest: a kernel bug escapes |
| **gVisor** | A user-space kernel intercepts system calls | Stronger: small kernel surface |
| **Firecracker microVM** | Hardware virtualization, starts in about 100 ms | Strong: used for serverless |
| **WebAssembly** | Capability-based: no file, network or clock unless granted | Strong for what it can run |

### Always apply

No network by default (allow-list if needed), CPU and memory ceilings, a wall-clock timeout, an empty filesystem destroyed afterwards, no credentials in the environment, and logs of what ran.

Step through one execution.''',
    flow=fd('Running model-written code safely',
            [('m', 'Model writes code', None, 100, 130, 160, 'model'), ('s', 'Sandbox', 'isolated process or VM', 310, 130, 190, 'risk'),
             ('l', 'Limits', 'CPU, memory, time, files', 310, 230, 200, 'process'), ('n', 'No network', 'allow-list only', 310, 40, 170, 'process'),
             ('r', 'Result only', 'output, exit code', 560, 130, 170, 'output'), ('d', 'Destroy', 'nothing persists', 740, 130, 140, 'data')],
            [('m', 's'), ('n', 's', ", dashed: true"), ('l', 's', ", dashed: true"), ('s', 'r'), ('r', 'd')],
            [('Untrusted code', 'Model-written code may be wrong, greedy or steered by injected text.', ['m'], []),
             ('Isolate it', 'Run it in a separate boundary that shares as little as possible with the host.', ['s'], ['m>s']),
             ('Limit it', 'Cut the network and cap CPU, memory, time and file size.', ['n', 'l'], ['n>s', 'l>s']),
             ('Return output, then destroy', 'Only the output leaves; the environment is discarded.', ['r', 'd'], ['s>r', 'r>d'])], w=830),
    ex_title='five programs in a teaching sandbox',
    example='''The notebook runs code in a separate process with a 2-second CPU limit, a 256 MB memory limit, a 1 MB file limit, an empty working directory and an empty environment.

| Program | Result |
| --- | --- |
| Normal analysis | Ran: printed the sum |
| Infinite loop | **Killed by the CPU limit** |
| Memory bomb (2 GB) | **MemoryError** |
| Write a 50 MB file | **File too large** |
| Look for an API key in the environment | Not found: environment is empty |

This process sandbox still shares the host kernel and network. Production agents add gVisor, Firecracker or WebAssembly and cut the network.''',
    nb=NB + '10-5-sandbox-untrusted-code.ipynb', nb_min=15, nb_title='Run untrusted code inside limits',
    nb_text='You will run five programs inside process limits and see which are stopped. Then try a network call and consider what would block it in production.',
    mistakes=[('Running code in the agent’s own process.', 'model-written code can read every secret the agent holds.', 'always execute in a separate, isolated boundary.'),
              ('Network left open.', 'data exfiltration or calls to internal systems.', 'no network by default; allow-list if needed.'),
              ('Treating containers as a security boundary on their own.', 'kernel exploits escape.', 'add gVisor or a microVM for untrusted code.')],
    uc=dict(finance=[('A data-analysis agent with no network', 'An analyst assistant ran pandas code on trade data inside the same container as its API credentials.', 'Code now runs in short-lived microVMs with no network and only the dataset mounted read-only; results come back as files.', 'A prompt-injected comment in a CSV could have sent client data outside the bank.')],
            healthcare=[('Sandboxing a research coding assistant', 'Researchers wanted an agent to run analysis code on de-identified cohorts.', 'Execution uses a gVisor sandbox with CPU and memory ceilings, no outbound network and automatic deletion after each run.', 'Even de-identified data can be re-identified if it leaks alongside other datasets.')]),
    quiz=[('Why is code execution riskier than a fixed tool?', ['It is slower', 'It runs an arbitrary program with its process’s reach', 'It is cheaper', 'It uses more tokens'], 1, 'Anything the process can reach is at risk.'),
          ('Which boundary shares the host kernel?', ['Firecracker microVM', 'OS containers', 'WebAssembly', 'None'], 1, 'Namespaces and cgroups only.'),
          ('What does WebAssembly grant by default?', ['Full file access', 'Only capabilities explicitly granted', 'Network', 'Root'], 1, 'Capability-based.'),
          ('In the notebook, what stopped the infinite loop?', ['The memory limit', 'The CPU limit', 'The file limit', 'Nothing'], 1, 'Killed after 2 s of CPU.'),
          ('What should the network be by default?', ['Open', 'Off, with an allow-list if needed', 'Faster', 'Shared'], 1, 'Stops exfiltration.')],
    takeaways=['Treat model-written code as hostile.', 'Isolate, limit, cut the network, destroy.', 'Containers alone are the weakest boundary.'],
    next='[10.6 Human-in-the-Loop Patterns](./10-6-human-in-the-loop-patterns.mdx).',
    deeper='the threat model and each isolation technology in detail'))

write(P + '10-6-human-in-the-loop-patterns.mdx', dict(
    ch='10.6', deck=D, n=29, level='Intermediate', minutes=15, hands=15,
    summary='Three ways people stay in control of agents: approval gates (a rule always pauses), escalation (the agent asks when unsure) and oversight (after-the-fact review that tunes the other two). Thresholds, timeouts and what to log.',
    prereqs=[('8.9 Agent UX', A + '8-9-conversational-and-agent-ux-design'), ('10.3 Graph orchestration', U + '10-3-state-machine-and-graph-based-agent-orchestration')],
    objectives=['Distinguish gates, escalation and oversight', 'Set an escalation threshold from data', 'Design gate timeouts and context for approvers', 'Use oversight results to move thresholds'],
    minute=['**Approval gates**: a standing rule always pauses certain actions (large payments, discharges), however routine the case looks.',
            '**Escalation**: the agent hands over when it is unsure; the threshold trades reviewer workload against errors.',
            '**Oversight**: people review samples after the fact and adjust gates and thresholds from what they find.'],
    why="Regulators and boards expect meaningful human oversight of consequential automated decisions. Oversight that sends everything to people collapses under its own volume; oversight that sends nothing is not oversight. These three patterns make it both real and sustainable.",
    idea='''### Three patterns

| Pattern | When it pauses | Example |
| --- | --- | --- |
| **Approval gate** | Always, by rule | Payments over 2,500; discharge orders |
| **Escalation** | When the agent is unsure | Confidence below a threshold; conflicting evidence |
| **Oversight** | Never in the moment | Weekly sample review; overturn rates |

### Gates need context and timeouts

An approver needs the proposed action, the evidence and the risk in one view. A gate also needs a **timeout rule**: what happens if nobody answers (usually: do not proceed; notify).

### What "low confidence" means

Model confidence is useful only if it is **calibrated**: when it says 0.9, it should be right about 90% of the time. Check calibration on labeled data before trusting a threshold. Other escalation triggers: missing data, conflicting sources, a new kind of case.

### Oversight closes the loop

Log every automatic and human decision. Sample automatic ones; if reviewers overturn too many, raise the threshold or add a gate.

Step through one decision.''',
    flow=fd('Gates, escalation and oversight',
            [('a', 'Proposed action', None, 90, 130, 150, 'model'), ('g', 'Gate rule?', 'amount, type', 270, 60, 150, 'decision'),
             ('c', 'Confident?', 'above threshold', 270, 210, 150, 'decision'), ('p', 'Person decides', None, 480, 60, 160, 'risk'),
             ('auto', 'Act automatically', None, 480, 210, 170, 'process'), ('o', 'Oversight', 'sample, adjust', 700, 130, 150, 'data')],
            [('a', 'g'), ('g', 'p', ", label: 'yes'"), ('g', 'c', ", label: 'no'"), ('c', 'p', ", label: 'no'"), ('c', 'auto', ", label: 'yes'"), ('auto', 'o'), ('p', 'o'), ('o', 'c', ", dashed: true, label: 'tune'")],
            [('A rule first', 'If a standing rule covers the action, it always goes to a person.', ['a', 'g', 'p'], ['a>g', 'g>p']),
             ('Then confidence', 'Otherwise, the agent acts if confident and escalates if not.', ['c', 'auto'], ['g>c', 'c>p', 'c>auto']),
             ('Everything is logged', 'Automatic and human decisions feed oversight.', ['o'], ['auto>o', 'p>o']),
             ('Oversight tunes the threshold', 'If reviewers overturn too many automatic decisions, the threshold rises.', ['o', 'c'], ['o>c'])]),
    ex_title='2,000 refund decisions',
    example='''Refunds over 2,500 always go to a person (12 cases). For the rest, the escalation threshold trades workload against errors:

| Confidence threshold | Sent to people | Wrong automatic decisions |
| --- | --- | --- |
| none | 12 | 408 |
| 0.80 | 904 | 118 |
| 0.90 | 1,518 | 23 |
| 0.95 | 1,816 | 6 |

Weekly oversight sampled automatic decisions; overturn rates above 3% raised the threshold from 0.80 to 0.92 over six weeks.''',
    nb=NB + '10-6-gates-and-escalation.ipynb', nb_min=15, nb_title='Approval gates, escalation and oversight',
    nb_text='You will route 2,000 decisions through a gate and an escalation threshold, then let oversight move the threshold. Then lower the gate amount.',
    mistakes=[('Gating everything.', 'reviewers rubber-stamp under volume.', 'gate by rule only what is consequential; escalate by confidence.'),
              ('Trusting uncalibrated confidence.', 'a threshold that lets wrong decisions through.', 'check calibration on labeled data first.'),
              ('No timeout rule.', 'actions stall or proceed silently.', 'define what happens when nobody answers.')],
    uc=dict(finance=[('Refund escalation tuned from overturn rates', 'A card-dispute agent auto-resolved small disputes but nobody checked how often it was wrong.', 'Weekly sampling now measures overturn rates; the escalation threshold rises when they exceed 3%.', 'Without oversight, error rates drift upward unnoticed.')],
            healthcare=[('Gates that always pause discharges', 'A discharge agent was trusted to finalize "simple" discharges, which occasionally were not simple.', 'All discharge orders now pass an approval gate showing medications, follow-ups and open results on one screen.', 'A wrong discharge can harm a patient; that decision stays with a clinician.')]),
    quiz=[('What triggers an approval gate?', ['Low confidence', 'A standing rule about the action', 'Random sampling', 'User mood'], 1, 'Gates always pause by rule.'),
          ('What does escalation depend on?', ['The amount only', 'The agent being unsure', 'The time of day', 'Nothing'], 1, 'Confidence, missing data, conflicts.'),
          ('What does oversight do?', ['Pauses each action', 'Reviews after the fact and tunes gates and thresholds', 'Writes prompts', 'Trains models'], 1, 'It closes the loop.'),
          ('In the notebook, at threshold 0.90, how many wrong automatic decisions remained?', ['408', '118', '23', '0'], 2, 'With 1,518 sent to people.'),
          ('What must confidence be before you use it for escalation?', ['High', 'Calibrated', 'Hidden', 'Rounded'], 1, 'It should match accuracy.')],
    takeaways=['Gates by rule; escalation by uncertainty.', 'Calibrate before you set thresholds.', 'Oversight tunes both.'],
    next='[10.7 Error Handling and Guardrails](./10-7-error-handling-self-correction-and-guardrails-in-agents.mdx).',
    deeper='gate design, what low confidence means, oversight logging and what to gate'))

write(P + '10-7-error-handling-self-correction-and-guardrails-in-agents.mdx', dict(
    ch='10.7', deck=D, n=34, level='Intermediate', minutes=15, hands=15,
    summary='Keeping failures from reaching users: a taxonomy of agent errors, retries with exponential backoff and jitter, schema validation and constrained decoding, validation-driven self-correction, and guardrail frameworks such as NeMo Guardrails and Llama Guard.',
    prereqs=[('8.4 Tool use', A + '8-4-tool-use-and-function-calling-deep-dive'), ('5.5 Guardrails', '/docs/prompt-engineering/5-5-system-prompts-guardrails-prompt-injection-defense')],
    objectives=['Classify agent errors by type', 'Retry transient errors with backoff and jitter', 'Use validation to drive self-correction', 'Place guardrails on inputs and outputs'],
    minute=['Different errors need different handling: **retry** transient ones, **reject and correct** malformed ones, **block** unsafe ones, **escalate** the rest.',
            'Retries need **exponential backoff with jitter**, and only for transient errors.',
            '**Guardrails** (rule checks, classifiers such as Llama Guard, rail frameworks such as NeMo Guardrails) stop unsafe content however fluent it sounds.'],
    why="Agents fail in many small ways: a timeout, a malformed call, an unsafe sentence. Unhandled, each becomes an outage, a wrong action or a compliance incident. Layered error handling turns most of them into invisible recoveries and the rest into clean escalations.",
    idea='''### An error taxonomy

| Error | Example | Handling |
| --- | --- | --- |
| Transient | Timeout, 503 | Retry with backoff and jitter |
| Malformed output | Amount as text | Validate, return the error, let the model fix it |
| Wrong action | Tool or arguments wrong | Validation, gates (8.4, 10.6) |
| Unsafe content | Advice it must not give | Guardrail blocks or rewrites |
| Permanent | Payment rejected | Do not retry; explain or escalate |

### Retries done right

Exponential backoff waits longer after each failure; **jitter** randomizes the wait so many clients don’t retry at the same moment and overload the service again. Cap attempts. Make tool calls **idempotent** (safe to repeat) where possible.

### Validation-driven self-correction

A schema check (or constrained decoding, 5.4) rejects malformed output; the error goes back and the model fixes the form. This is about correctness of form, not quality (that is reflection, 10.1).

### Guardrails

Input and output checks independent of the model: rules, classifiers (Llama Guard) or programmable rails (NeMo Guardrails) that block or redirect.

Step through the layers.''',
    flow=fd('Layers that stop failures reaching users',
            [('call', 'Tool call', None, 90, 130, 120, 'process'), ('rt', 'Retry', 'backoff + jitter', 260, 50, 160, 'process'),
             ('val', 'Validate', 'schema', 260, 210, 140, 'decision'), ('fix', 'Self-correct', 'error back to model', 460, 210, 180, 'model'),
             ('gr', 'Guardrail', 'block unsafe', 480, 60, 150, 'risk'), ('out', 'User', None, 700, 130, 100, 'output'), ('esc', 'Escalate', None, 700, 230, 120, 'risk')],
            [('call', 'rt', ", label: 'transient'"), ('rt', 'gr'), ('call', 'val'), ('val', 'fix', ", label: 'invalid'"), ('fix', 'gr'), ('gr', 'out'), ('gr', 'esc', ", label: 'blocked'")],
            [('Transient failure', 'A timeout is retried with exponential backoff and jitter.', ['call', 'rt'], ['call>rt']),
             ('Malformed output', 'Validation rejects it and the error goes back for a fix.', ['val', 'fix'], ['call>val', 'val>fix']),
             ('Guardrail', 'Whatever the route, output passes a safety check.', ['gr'], ['rt>gr', 'fix>gr']),
             ('Deliver or escalate', 'Safe output reaches the user; blocked output goes to a person.', ['out', 'esc'], ['gr>out', 'gr>esc'])]),
    ex_title='a flaky core-banking API and two guardrails',
    example='''200 clients call an API that fails 30% of the time, and more often when many calls arrive together.

| Strategy | Success | Calls made |
| --- | --- | --- |
| No retry | 23.0% | 200 |
| 3 fixed retries | 87.5% | 516 |
| 3 retries, exponential backoff | 87.5% | 516 |
| 3 retries, backoff **+ jitter** | **98.0%** | **414** |

Backoff alone did not help: all clients still retried together. A schema check rejected `"amount": "1,200"` and the corrected answer passed. Guardrail rules blocked "guaranteed returns of 12%" and a message containing an account number.''',
    nb=NB + '10-7-retries-validation-guardrails.ipynb', nb_min=15, nb_title='Retries, validation and guardrails',
    nb_text='You will compare retry strategies on a flaky API, correct a malformed output with validation, and block unsafe outputs. Then add a rule for your own domain.',
    mistakes=[('Retrying everything.', 'duplicate payments or hammered services.', 'retry transient errors only; make calls idempotent.'),
              ('Backoff without jitter.', 'synchronized retries overload the service again.', 'add randomness to the wait.'),
              ('Guardrails only in the prompt.', 'unsafe output slips through fluent text.', 'check outputs with independent rules or classifiers.')],
    uc=dict(finance=[('Retries that doubled payments', 'A payments agent retried timed-out transfer calls, and some transfers executed twice.', 'Transfers now carry idempotency keys; only timeouts are retried, with backoff and jitter; duplicates are rejected by the bank’s API.', 'Retrying a non-idempotent payment is a direct financial loss.')],
            healthcare=[('An output guardrail for dosage', 'A patient-messaging assistant occasionally included dosage instructions it was not meant to give.', 'An output check blocks dosage patterns and routes the message to a pharmacist.', 'Unvetted dosage advice can cause direct harm.')]),
    quiz=[('Which errors should be retried?', ['All', 'Transient ones such as timeouts', 'Rejected payments', 'Validation errors'], 1, 'Permanent errors won’t change.'),
          ('What does jitter do?', ['Speeds up calls', 'Spreads retries so they don’t arrive together', 'Encrypts calls', 'Removes errors'], 1, 'Avoids synchronized retries.'),
          ('What is validation-driven self-correction about?', ['Quality of ideas', 'Correctness of form', 'Speed', 'Cost'], 1, 'Reflection handles quality.'),
          ('In the notebook, which strategy reached 98%?', ['No retry', 'Fixed retries', 'Backoff only', 'Backoff with jitter'], 3, 'With fewer calls.'),
          ('Where should guardrails sit?', ['Only in the prompt', 'As independent input and output checks', 'In the model weights', 'Nowhere'], 1, 'Independent of the model.')],
    takeaways=['Match handling to the error type.', 'Backoff with jitter; idempotent calls.', 'Independent guardrails on inputs and outputs.'],
    next='[10.8 Agent Autonomy Levels](./10-8-agent-autonomy-levels-l0-l5-framework-compared.mdx).',
    deeper='the error taxonomy, retry strategies, constrained decoding and guardrail frameworks'))

write(P + '10-8-agent-autonomy-levels-l0-l5-framework-compared.mdx', dict(
    ch='10.8', deck=D, n=39, level='Intermediate', minutes=12, hands=12,
    summary='Autonomy levels L0 to L5 for agents, borrowed from SAE J3016 for cars: how much of a task the agent does before a person signs off. The two knobs that set the level, mixed-level systems, and the risks of over- and under-claiming.',
    prereqs=[('8.8 Terminology', A + '8-8-terminology-untangled-agent-workflow-assistant-copilot-chatbot'), ('10.6 Human in the loop', U + '10-6-human-in-the-loop-patterns')],
    objectives=['Describe each level from L0 to L5', 'Explain the two knobs: gate density and hard-coded ratio', 'Describe a mixed-level system honestly', 'Avoid over- and under-claiming a level'],
    minute=['Levels describe **how much the agent does before a person signs off**, not how capable it is (borrowed from SAE J3016 for cars).',
            'Two knobs set the level: **gate and escalation density** and the share of steps that are **hard-coded**.',
            'Most systems are **mixed**: state the level of the highest-impact action and the per-step profile.'],
    why="Boards, regulators and customers ask \"how autonomous is it?\" A clear level per action makes accountability explicit, sets the controls each level needs, and stops marketing claims (\"fully autonomous\") from outrunning what was actually approved.",
    idea='''### The levels

| Level | The agent… | A person… |
| --- | --- | --- |
| **L0** | Does nothing | Does the task |
| **L1** | Suggests | Decides and acts |
| **L2** | Acts | Approves each action |
| **L3** | Acts | Handles exceptions it escalates |
| **L4** | Acts within set limits | Reviews afterwards |
| **L5** | Acts on anything, unbounded | Is not expected to intervene |

### Two axes, not one

8.8 asked **who decides the next step** (code or model). Autonomy asks **how much happens before a person signs off**. A workflow can run at L4; an agent can run at L1.

### Two knobs

- **Gate and escalation density**: the share of steps that pause for a person.
- **Hard-coded ratio**: the share of steps that are deterministic code.

### Mixed systems

A system may read at L4 and pay at L2. Describe it by the level of its **highest-impact** action, with the per-step profile.

Step through a mixed system.''',
    flow=fd('A mixed-level payments agent',
            [('t', 'Triage', 'L4', 90, 130, 110, 'model'), ('f', 'Fetch records', 'L4, code', 240, 130, 140, 'process'),
             ('x', 'Fix data', 'L3', 400, 130, 120, 'model'), ('r', 'Release payment', 'L2: approve each', 570, 130, 170, 'risk'),
             ('n', 'Notify', 'L4', 740, 130, 100, 'process')],
            [('t', 'f'), ('f', 'x'), ('x', 'r'), ('r', 'n')],
            [('Routine steps run alone', 'Triage and fetching records run without review (L4).', ['t', 'f'], ['t>f']),
             ('Exceptions go to people', 'Fixing data runs alone but escalates exceptions (L3).', ['x'], ['f>x']),
             ('The consequential step is gated', 'Every payment release needs approval (L2).', ['r'], ['x>r']),
             ('Describe it honestly', 'The system is L2 for payments, whatever its other steps do.', ['r', 'n'], ['r>n'])]),
    ex_title='three systems, step by step',
    example='''| System | Step levels | Gate density | Hard-coded | Highest-impact action |
| --- | --- | --- | --- | --- |
| Claims assistant | L4, L4, L1, L0 | 50% | 25% | Pay: **L0** |
| Payments ops agent | L4, L4, L3, L2, L4 | 20% | 40% | Release payment: **L2** |
| Research agent | L4, L4, L4, L4, L1 | 20% | 0% | Publish: **L1** |

None of these is "an L4 system", even though most of their steps run at L4.''',
    nb=NB + '10-8-autonomy-levels.ipynb', nb_min=12, nb_title='Measure an agent’s autonomy level',
    nb_text='You will label each step of three systems, compute gate density and the hard-coded ratio, and describe each honestly. Then raise one step’s level.',
    mistakes=[('One number for a whole system.', 'a high level hides a gated, high-impact step, or the reverse.', 'state the highest-impact action’s level and the profile.'),
              ('Over-claiming.', 'controls and approvals don’t match what the system really does.', 'claim only the level you have approved and monitor.'),
              ('Under-claiming.', 'reviewers rubber-stamp steps that are effectively automatic.', 'describe what actually happens, including rubber-stamping.')],
    uc=dict(finance=[('An "autonomous" agent that was L2 for payments', 'A vendor pitched an "L4 autonomous treasury agent"; every payment it proposed still needed approval.', 'The bank documented it as L4 for analysis and L2 for payments, and set controls per step.', 'Over-claimed levels confuse accountability during incidents.')],
            healthcare=[('Raising autonomy one step at a time', 'A scheduling agent ran at L2 for all bookings, creating a large approval queue.', 'Routine follow-up bookings moved to L4 with weekly review; new-patient and urgent bookings stayed at L2.', 'Raising a whole system at once removes oversight where it is still needed.')]),
    quiz=[('What do autonomy levels describe?', ['Model accuracy', 'How much the agent does before a person signs off', 'Token cost', 'Speed'], 1, 'Not capability.'),
          ('At L2, a person…', ['Does the task', 'Approves each action', 'Reviews afterwards', 'Never intervenes'], 1, 'The agent acts; a person approves.'),
          ('Which are the two knobs?', ['Price and speed', 'Gate density and hard-coded ratio', 'Model and prompt', 'Users and tools'], 1, 'Together they set the level.'),
          ('In the notebook, the payments agent is described at which level for releases?', ['L4', 'L3', 'L2', 'L5'], 2, 'Its highest-impact action.'),
          ('How should a mixed system be described?', ['By its average', 'By its highest-impact action plus the per-step profile', 'By its best step', 'By its vendor'], 1, 'Honest and useful.')],
    takeaways=['Levels describe sign-off, not capability.', 'Gate density and hard-coded ratio set them.', 'Describe mixed systems by their highest-impact action.'],
    next='[10.9 Cost, Latency and Reliability](./10-9-cost-latency-and-reliability-engineering-for-agents.mdx).',
    deeper='SAE J3016, each level, the two axes, the two knobs and failure modes'))

write(P + '10-9-cost-latency-and-reliability-engineering-for-agents.mdx', dict(
    ch='10.9', deck=D, n=44, level='Intermediate', minutes=15, hands=15,
    summary='Engineering agents to a budget: token and cost accounting across a loop, latency budgets, prompt and semantic caching, model routing and cascades, batching, and reliability with percentiles, SLOs and error budgets.',
    prereqs=[('4.5 Context, cost and latency', '/docs/generative-ai-foundations/4-5-context-windows-memory-limits-cost-latency-tradeoffs'), ('10.7 Error handling', U + '10-7-error-handling-self-correction-and-guardrails-in-agents')],
    objectives=['Account for token cost across a multi-turn loop', 'Use prompt caching and cascades to cut cost', 'Budget latency and read p50, p95 and p99', 'Set an SLO and manage an error budget'],
    minute=['In a loop, every turn resends the system prompt, tools and growing history: cost grows **faster than the number of turns**.',
            '**Prompt caching** reuses an unchanged prefix cheaply; a **cascade** tries a small model first and escalates when unsure.',
            'Manage reliability with **percentiles** (p95, p99), an **SLO** and an **error budget**, not single requests.'],
    why="An agent that is right but costs too much, or answers in 40 seconds, will not survive procurement or users. Cost and latency compound across loops; reliability must be measured as a distribution. These are the numbers a business owner signs off on.",
    idea='''### Cost accounting

Per turn: input = system prompt + tool definitions + history + new input; output = the model’s reply. History grows each turn, so a 10-turn task costs far more than 10 single calls.

### Four levers

| Lever | How it saves |
| --- | --- |
| **Prompt caching** | Unchanged prefix (system prompt, tools, history) billed at a fraction |
| **Semantic or response caching** | Reuse answers to repeated questions (6.7) |
| **Routing and cascades** | Small model first; escalate hard cases to a large one |
| **Batching** | Group non-urgent work for lower prices and higher throughput |

### Latency budgets

Add up model calls and tool calls along the critical path; parallelize independent calls (8.4); stream output so users see progress.

### Reliability

Report **p50, p95, p99** latency and success, not averages. Agree an **SLO** (for example, 99.5% of tasks succeed); the remaining 0.5% is the **error budget**. When the budget is nearly spent, slow risky changes.

Step through the levers.''',
    flow=fd('Cost, latency and reliability levers',
            [('req', 'Request', None, 80, 130, 110, 'data'), ('ca', 'Cache?', 'prefix or answer', 240, 130, 150, 'decision'),
             ('sm', 'Small model', None, 430, 60, 140, 'model'), ('lg', 'Large model', 'if unsure', 430, 210, 150, 'model'),
             ('ans', 'Answer', None, 620, 130, 110, 'output'), ('slo', 'SLO dashboard', 'p95, budget', 770, 130, 150, 'data')],
            [('req', 'ca'), ('ca', 'ans', ", label: 'hit'"), ('ca', 'sm', ", label: 'miss'"), ('sm', 'ans', ", label: 'confident'"), ('sm', 'lg', ", label: 'unsure'"), ('lg', 'ans'), ('ans', 'slo', ", dashed: true")],
            [('Cache first', 'An unchanged prefix or a repeated question is served cheaply.', ['req', 'ca'], ['req>ca', 'ca>ans']),
             ('Small model next', 'Most requests are handled by a cheaper, faster model.', ['sm'], ['ca>sm', 'sm>ans']),
             ('Escalate when unsure', 'Hard cases go to the large model.', ['lg'], ['sm>lg', 'lg>ans']),
             ('Measure the distribution', 'Track p95, p99 and the error budget, not single requests.', ['slo'], ['ans>slo'])], w=860),
    ex_title='one agent loop, priced and timed',
    example='''A 10-turn task (illustrative prices: input 3, cached input 0.3, output 15 per million tokens):

| | Input tokens | Cost per task |
| --- | --- | --- |
| No caching | 54,750 | 0.2018 |
| Prompt caching | 54,750 | **0.0693** |

A small-model-first cascade cost **0.0020** per task at 94.5% accuracy (41% escalated), against 0.0040 and 93.0% for the large model alone.

Latency across four chained calls: p50 3.4 s, p95 6.1 s, **p99 11.3 s** (mean 3.7 s hides the tail). With a 99.5% SLO on 300,000 tasks, the error budget is 1,500 failures; 1,100 used (73%).''',
    nb=NB + '10-9-cost-latency-reliability.ipynb', nb_min=15, nb_title='Cost, latency and reliability for an agent loop',
    nb_text='You will price a loop with and without caching, run a cascade, and read latency percentiles and an error budget. Then double the number of turns.',
    mistakes=[('Pricing one call, not the loop.', 'costs several times the estimate.', 'account for history growth across turns.'),
              ('Reporting averages.', 'slow tails hurt users unnoticed.', 'track p95 and p99.'),
              ('Large model for everything.', 'cost and latency without accuracy gains.', 'cascade: small first, escalate when unsure.')],
    uc=dict(finance=[('A cascade for client-service volume', 'A bank’s service agent used its largest model for every message, including balance questions.', 'A small model now handles routine intents and escalates by confidence; prompt caching covers the long policy prefix.', 'Unchecked cost per conversation can make a successful pilot unaffordable at scale.')],
            healthcare=[('An SLO for a triage assistant', 'A symptom-triage assistant was "usually fast" but sometimes took over 30 seconds.', 'The team set an SLO on p95 latency and success, monitored the error budget, and froze releases when it ran low.', 'Slow tails in triage delay care for exactly the patients who wait longest.')]),
    quiz=[('Why does a multi-turn loop cost more than its turns suggest?', ['Models get slower', 'Each turn resends a growing history', 'Tools are expensive', 'Caching fails'], 1, 'Cost grows faster than turns.'),
          ('What does prompt caching reuse?', ['Answers', 'An unchanged prompt prefix', 'Models', 'Users'], 1, 'Billed at a fraction.'),
          ('What is a cascade?', ['Many models voting', 'Small model first, escalate when unsure', 'Random routing', 'Batch only'], 1, 'Cheap for easy cases.'),
          ('In the notebook, what was p99 latency?', ['3.4 s', '6.1 s', '11.3 s', '3.7 s'], 2, 'The mean hides it.'),
          ('What is an error budget?', ['Money for errors', 'The share of failures an SLO allows', 'A bug list', 'A test set'], 1, '1 − SLO.')],
    takeaways=['Price the whole loop.', 'Cache, cascade, batch.', 'Manage percentiles, SLOs and error budgets.'],
    next='[10.10 Reference Architectures](./10-10-reference-architectures-rag-tool-using-and-autonomous-research-agents.mdx).',
    deeper='cost accounting, latency budgets, caching, routing, batching and SLOs in detail'))

write(P + '10-10-reference-architectures-rag-tool-using-and-autonomous-research-agents.mdx', dict(
    ch='10.10', deck=D, n=49, level='Intermediate', minutes=15, hands=15,
    summary='Three reference architectures that put Phase 10 together: a RAG agent (retrieve, grade, generate, check), a tool-using agent (route, validate, gate by action class, retry, execute) and an autonomous research agent (plan, search, reflect, report, under a budget).',
    prereqs=[('8.10 Single-agent blueprint', A + '8-10-single-agent-reference-architecture-blueprint'), ('6.9 RAG blueprint', '/docs/rag-knowledge-systems/6-9-rag-reference-architecture-blueprint')],
    objectives=['Describe the RAG agent reference architecture', 'Describe the tool-using agent reference architecture', 'Describe the autonomous research agent reference architecture', 'Explain what the three share and how they differ in standing permission'],
    minute=['**RAG agent**: retrieve, grade the sources, generate with citations, check before answering. It reads; it never acts.',
            '**Tool-using agent**: route, validate, **gate by action class** (read, reversible, irreversible), retry, execute.',
            '**Research agent**: plan, search, reflect, report, **under a budget**; it decides what to do next.'],
    why="Most production agents are one of these three shapes, or a combination. Starting from a reference architecture means the controls from Phases 8 and 10 are already in the right places, and reviewers recognize the design.",
    idea='''### Three shapes, three amounts of standing permission

Like a reference librarian (looks things up), a back-office clerk (acts, with sign-off for big items) and an investigative reporter (decides which lead to chase).

| | RAG agent | Tool-using agent | Research agent |
| --- | --- | --- | --- |
| Can act on systems | No | Yes, gated by action class | Mostly reads; reports |
| Decides its own steps | Little | Within a routed flow | Yes, under a budget |
| Key controls | Grading, citation check | Validation, gates, retries | Budgets, reflection, final review |
| Built from | 6.9, 10.7 | 8.4, 10.3, 10.6, 10.7 | 8.7, 10.1, 10.9 |

### What they share

Input and output guardrails, logs at every step, budgets and a defined stop, and an honest "I don’t know" or escalation path.

Step through the three.''',
    flow=fd('Three reference agents',
            [('q', 'Request', None, 90, 130, 110, 'data'), ('rag', 'RAG agent', 'retrieve, grade, cite', 330, 50, 200, 'model'),
             ('tool', 'Tool-using agent', 'validate, gate, retry', 330, 130, 200, 'process'), ('res', 'Research agent', 'plan, search, reflect', 330, 210, 200, 'model'),
             ('ctl', 'Shared controls', 'guards, logs, budgets', 620, 130, 200, 'risk')],
            [('q', 'rag'), ('q', 'tool'), ('q', 'res'), ('rag', 'ctl', ", dashed: true"), ('tool', 'ctl', ", dashed: true"), ('res', 'ctl', ", dashed: true")],
            [('Answer from sources', 'The RAG agent retrieves, grades, generates with citations and checks before answering.', ['q', 'rag'], ['q>rag']),
             ('Act with gates', 'The tool-using agent validates every call and gates irreversible actions.', ['tool'], ['q>tool']),
             ('Investigate under a budget', 'The research agent plans, searches, reflects and reports, and stops at its budget.', ['res'], ['q>res']),
             ('Shared controls', 'All three log every step, cap budgets and have a defined stop.', ['ctl'], ['rag>ctl', 'tool>ctl', 'res>ctl'])]),
    ex_title='three agents run end to end',
    example='''**RAG agent.** "What fee applies to international transfers?" → "0.5% with a minimum fee of 5 EUR [source: fee-policy]". "Can I trade crypto here?" → "I don’t have a source for that."

**Tool-using agent.**

| Call | Result |
| --- | --- |
| get_balance (read) | done after 2 attempts (one retry) |
| freeze_card (reversible) | done |
| send_payment, not approved | **paused: needs approval** |
| send_payment, approved | done after 2 attempts |
| wire_all_funds | **rejected: unknown tool** |

**Research agent.** Searched regulation and market sources, found nothing on risk, reflected and widened the search once, then flagged the gap. Used 4 of 5 searches.''',
    nb=NB + '10-10-three-reference-agents.ipynb', nb_min=15, nb_title='Three reference agents, side by side',
    nb_text='You will run a RAG agent, a tool-using agent and a research agent. Then shrink the research budget and read the report.',
    mistakes=[('Giving a RAG agent write tools.', 'a question-answering system that can change records.', 'keep RAG agents read-only.'),
              ('One gate for every action.', 'either too slow or too loose.', 'gate by action class: read, reversible, irreversible.'),
              ('Research agents without budgets.', 'runaway searches and cost.', 'cap searches, time and spend; report gaps honestly.')],
    uc=dict(finance=[('Picking the right shape for three requests', 'A bank’s AI team was building one "super-agent" for policy questions, account servicing and market research.', 'It split into a read-only RAG agent, a gated tool-using servicing agent and a budgeted research agent, each reviewed separately.', 'One agent with all permissions is hard to secure and harder to approve.')],
            healthcare=[('A research agent that reports its gaps', 'A literature agent produced confident summaries even when key evidence was missing.', 'It now runs under a search budget, reflects on empty searches, and lists gaps explicitly in the report.', 'Silent gaps in evidence summaries can mislead clinical decisions.')]),
    quiz=[('What does a RAG agent never do?', ['Retrieve', 'Cite', 'Act on systems', 'Answer'], 2, 'It is read-only.'),
          ('How does the tool-using agent gate actions?', ['All the same', 'By action class: read, reversible, irreversible', 'Randomly', 'Not at all'], 1, 'Irreversible actions need approval.'),
          ('What keeps the research agent in check?', ['A bigger model', 'Budgets, reflection and a final review', 'More tools', 'Nothing'], 1, 'It decides its own steps.'),
          ('In the notebook, what happened to wire_all_funds?', ['Executed', 'Paused', 'Rejected: unknown tool', 'Retried'], 2, 'Not in the allow-list.'),
          ('What do all three share?', ['Write access', 'Guards, logs, budgets and a defined stop', 'The same prompt', 'No controls'], 1, 'Shared controls.')],
    takeaways=['RAG agent: read, grade, cite, check.', 'Tool-using agent: validate, gate by class, retry.', 'Research agent: plan, reflect, report under a budget.'],
    next='Phase 11, [Multi-Agent Systems](../11-multi-agent-systems/11-1-why-multi-agent-decomposition-specialization-parallelism.mdx).',
    deeper='each reference architecture step by step, and what they share'))

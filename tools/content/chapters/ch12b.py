import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys, json
from mkch import write, fd
D = 'phase-12-frameworks-protocols-deep-dive.html'
P = ROOT + '/docs/12-agentic-frameworks-protocols-deep-dive/'
U = '/docs/agentic-frameworks-protocols-deep-dive/'
NB = 'notebooks/phase-12/'
js = lambda s: json.dumps(s, ensure_ascii=False)


def fm(title, label, pos, ch, pre, tags):
    return (f'title: {js(title)}\nsidebar_label: {js(label)}\nsidebar_position: {pos}\nphase: 12\nchapter: "{ch}"\n'
            f'prerequisites: {js(pre)}\ntags: {js(tags)}\n')


def ct(cols, rows, caption):
    r = ',\n'.join('    {aspect: %s, values: [%s]%s}' % (js(a), ', '.join(js(v) for v in vals), ', decisive: true' if dec else '') for a, vals, dec in rows)
    return '<ComparisonTable\n  columns={[%s]}\n  rows={[\n%s,\n  ]}\n  caption=%s\n/>' % (', '.join(js(c) for c in cols), r, js(caption))


write(P + '12-2-langchain-and-langgraph-deep-dive.mdx', dict(
    fm=fm('LangChain & LangGraph: A Deep Dive', '12.2 LangChain & LangGraph', 2, '12.2', ['10.3', '12.1'], ['agents', 'langgraph', 'langchain', 'durable-execution', 'human-in-the-loop']),
    ch='12.2', deck=D, n=10, level='Advanced', minutes=15, hands=15,
    summary='LangGraph as a durable agent runtime: typed state and reducers, nodes and conditional edges, checkpointers, interrupts for human approval, and how LangChain 1.0 agents and middleware sit on top.',
    prereqs=[('10.3 Graph orchestration', '/docs/agentic-architectures/10-3-state-machine-and-graph-based-agent-orchestration'), ('12.1 Selection criteria', U + '12-1-framework-landscape-recap-and-selection-criteria')],
    objectives=['Model an agent as typed state, nodes and edges', 'Use reducers so parallel updates don’t overwrite each other', 'Pause for a person with interrupt and resume with Command', 'Know what checkpointing does and does not guarantee'],
    minute=['**LangGraph** is a low-level agent runtime: you declare **state**, **nodes** and **edges** (some conditional), and it runs the graph.',
            'A **checkpointer** saves state after every step under a thread ID, so a run can **pause** (`interrupt`) for a person and **resume** later (`Command`).',
            '**LangChain 1.0** builds higher-level agents (`create_agent`) with **middleware** on top of LangGraph. Both reached 1.0 in October 2025.'],
    why="Regulated workflows need to stop for a signature, survive restarts and show exactly which path a case took. LangGraph makes those properties explicit in code, which is why it is a common default for claims, onboarding and approval agents that must pass review.",
    idea='''### The building blocks

| Concept | What it is | Example |
| --- | --- | --- |
| **State** | A typed dictionary passed between nodes | claim ID, amount, decision, log |
| **Reducer** | How updates to one key combine | `operator.add` appends to the log |
| **Node** | A function (or an LLM call) that returns state updates | `assess`, `approval`, `pay` |
| **Edge / conditional edge** | Which node runs next, fixed or decided by a function | amount > 5,000 → approval |
| **Checkpointer** | Saves state after each step under a `thread_id` | in-memory for tests, a database in production |
| **Interrupt** | Pauses a node and returns a question to the caller | “Approve payout of 7,500?” |

### LangGraph 1.0 and after

LangGraph 1.0 (October 2025) kept the graph APIs stable and committed to durable execution, checkpointing, streaming and human-in-the-loop as first-class features. Later 1.x releases added per-node timeouts, error handlers and graceful shutdown. `createReactAgent` gave way to LangChain 1.0’s `create_agent`, which adds **middleware** hooks (for example, to mask personal data or insert an approval).

### What checkpoints do not do

A checkpoint saves **data**, not the running **process**. If the process dies mid-step, something must restart it from the last checkpoint. Teams that need guaranteed completion add a durable-execution engine (for example, Temporal’s LangGraph integration) or a job queue.

Step through a claim.''',
    flow=fd('A LangGraph run that pauses for approval',
            [('s', 'State', 'claim, amount, log', 100, 130, 170, 'data'), ('a', 'assess', 'node', 290, 130, 120, 'process'),
             ('i', 'approval', 'interrupt()', 480, 50, 150, 'risk'), ('p', 'pay', 'node', 480, 210, 110, 'process'),
             ('c', 'Checkpointer', 'thread C-88', 690, 130, 160, 'data')],
            [('s', 'a'), ('a', 'i', ", label: '> 5,000'"), ('a', 'p', ", label: 'else'"), ('i', 'p', ", label: 'resume'"), ('i', 'c', ", dashed: true")],
            [('Typed state in', 'The run starts with a claim; the log key uses an appending reducer.', ['s', 'a'], ['s>a']),
             ('Conditional edge', 'A function picks the next node: large claims go to approval.', ['i', 'p'], ['a>i', 'a>p']),
             ('Interrupt and save', 'The approval node pauses; state is saved under the thread ID.', ['c'], ['i>c']),
             ('Resume later', 'Command(resume="yes") continues the same thread from the approval node.', ['p'], ['i>p'])]),
    ex_title='claim C-88 with a real LangGraph graph',
    example='''The notebook builds the graph with plain Python nodes (no API key).

| Run | Path | Log |
| --- | --- | --- |
| Claim C-11, 800 | assess → pay | assessed 800, paid |
| Claim C-88, 7,500 | assess → approval **(paused)** | waiting for: “Approve payout of 7,500 for C-88?” |
| Resume C-88 with “yes” | approval → pay | assessed 7,500, approver said yes, paid |

The thread kept **5 checkpoints**, enough to audit every step.''',
    nb=NB + '12-2-langgraph-durable-approval.ipynb', nb_min=15, nb_title='LangGraph: state, branches, checkpoints and a human approval',
    nb_text='You will build a typed claims graph, branch it, pause for approval and resume the same thread. Then decline a claim and add a fraud check.',
    mistakes=[('In-memory checkpointers in production.', 'paused cases vanish on restart.', 'use a database-backed checkpointer and keep thread IDs.'),
              ('Overwriting lists in state.', 'parallel nodes lose each other’s updates.', 'declare reducers for keys that accumulate.'),
              ('Assuming checkpoints make runs durable.', 'a crashed process leaves a case stuck mid-step.', 'add a durable-execution engine or a resume job.')],
    uc=dict(finance=[('Loan exceptions that wait for a credit officer', 'A lending agent had to stop for credit-officer approval on exceptions, sometimes for days, and lost context when servers restarted.', 'A LangGraph graph with a Postgres checkpointer interrupts at the exception node; officers approve in their workflow tool, which resumes the thread.', 'Thread IDs must be tied to the case record, or resumed runs attach to the wrong application.')],
            healthcare=[('Prior-authorization with a clinician pause', 'A prior-authorization assistant needed a clinician to confirm medical necessity before submission.', 'The graph interrupts before submission with the evidence summary; the clinician’s decision resumes it, and every checkpoint is kept for audit.', 'Checkpoints may hold patient data: encrypt them and apply retention rules.')]),
    comparison=ct(['LangGraph (graph API)', 'LangChain create_agent', 'Plain ReAct loop (8.3)'], [
        ('Control flow', ['Explicit nodes and edges', 'Prebuilt agent loop with middleware', 'Model decides each step'], True),
        ('Human approval', ['interrupt + Command, per node', 'Middleware can insert approvals', 'Hand-built'], False),
        ('Durability', ['Checkpointer per thread', 'Inherits LangGraph runtime', 'None unless you add it'], True),
        ('Best for', ['Regulated, reviewable processes', 'Tool-using agents quickly', 'Prototypes and teaching'], False)],
        'Use the graph API when the path must be visible and resumable; create_agent when a standard agent loop is enough.'),
    quiz=[('What does a reducer control?', ['Model choice', 'How updates to a state key combine', 'Edge order', 'Logging'], 1, 'For example, appending instead of overwriting.'),
          ('What does interrupt() do?', ['Crashes the run', 'Pauses the node and returns a question to the caller', 'Retries a tool', 'Deletes state'], 1, 'Resume with Command.'),
          ('What is a checkpointer keyed by?', ['Model name', 'Thread ID', 'User name', 'Node name'], 1, 'One thread per case or conversation.'),
          ('Do checkpoints alone guarantee a crashed process finishes?', ['Yes', 'No: they save data, not the running process', 'Only on weekends', 'Only in JavaScript'], 1, 'Add durable execution or a resume job.'),
          ('In the notebook, how many checkpoints did thread C-88 keep?', ['1', '3', '5', '11'], 2, 'One per step.')],
    takeaways=['State, nodes, edges, reducers.', 'Checkpoint per thread; interrupt and resume.', 'Checkpoints save data, not processes.'],
    next='[12.3 CrewAI Deep Dive](./12-3-crewai-deep-dive.mdx).',
    deeper='the runtime model, persistence options, streaming, middleware and production notes',
    deeper_md='''### The runtime model

LangGraph executes a graph in **supersteps**: all nodes triggered in one step run (possibly in parallel), their updates are merged into state by the reducers, and the next set of nodes is chosen from the edges. Keys without a reducer are overwritten by the last writer; keys with a reducer (for example `operator.add` or the built-in `add_messages`) are combined. This is LangGraph’s built-in answer to the lost-update problem from Chapter 11.6.

### Persistence

A checkpointer stores a snapshot after each superstep, keyed by `thread_id`. The same mechanism powers **time travel** (inspect or re-run from an earlier checkpoint with `get_state_history`), **human-in-the-loop** (interrupts), and **memory** across turns. In-memory savers are for tests; production uses database-backed savers (for example Postgres or SQLite packages). Long-term, cross-thread memory uses a separate **store**.

### Interrupts and resumption

`interrupt(value)` raises inside a node; the caller receives `__interrupt__` with the value. Resuming with `Command(resume=answer)` re-runs the interrupted node from its start, with `interrupt()` now returning the answer, so code before an interrupt should be idempotent. `Command` can also update state or jump to another node.

### LangChain 1.0 on top

LangChain 1.0’s `create_agent` builds a standard tool-calling agent on the LangGraph runtime and adds **middleware**: hooks before and after model and tool calls for tasks such as summarizing history, masking personal data, or requiring approval for a tool.

### Production notes

- Version your graph: a resumed thread must run against compatible code.
- Encrypt checkpoints and set retention when state contains personal or patient data.
- Pair checkpoints with durable execution (a workflow engine or a supervised resume job) when runs must complete after crashes.
- Trace runs (LangSmith or OpenTelemetry, 12.8) and evaluate them (18.1).

**Sources:** [LangChain and LangGraph 1.0 announcement](https://www.langchain.com/blog/langchain-langgraph-1dot0) · [LangGraph v1 release notes](https://docs.langchain.com/oss/python/releases/langgraph-v1) · [Temporal’s LangGraph integration](https://temporal.io/blog/temporal-langgraph-plugin-durable-execution)'''))

write(P + '12-3-crewai-deep-dive.mdx', dict(
    fm=fm('CrewAI: A Deep Dive', '12.3 CrewAI', 3, '12.3', ['11.4', '12.1'], ['agents', 'crewai', 'flows', 'multi-agent']),
    ch='12.3', deck=D, n=15, level='Advanced', minutes=15, hands=15,
    summary='CrewAI’s two building blocks: Crews (role-based agents that collaborate on tasks) and Flows (event-driven, stateful control with start, listen and router steps), how they combine, and how to make crews reviewable.',
    prereqs=[('11.4 Role design', '/docs/multi-agent-systems/11-4-role-design-and-prompt-specialization-for-sub-agents'), ('12.1 Selection criteria', U + '12-1-framework-landscape-recap-and-selection-criteria')],
    objectives=['Define agents by role, goal and backstory, and tasks with expected outputs', 'Pass context between tasks in a crew', 'Build a Flow with start, router and listen steps', 'Decide when to use a Crew, a Flow or both'],
    minute=['A **Crew** is a team: agents with a **role, goal and backstory**, tasks with an **expected output**, and a **process** (sequential or hierarchical).',
            'A **Flow** is deterministic, event-driven control: `@start`, `@listen`, `@router`, with typed **state**. A crew can be one step in a flow.',
            'Use Flows for the parts that must be predictable and auditable; Crews for the parts that benefit from autonomous collaboration.'],
    why="CrewAI makes it quick to describe a team of specialist agents, which suits research and drafting work. Regulated processes also need predictable routing and approvals, which is what Flows add. Knowing which to use where avoids autonomous behavior in places that need control.",
    idea='''### Crews

| Piece | What you define |
| --- | --- |
| **Agent** | role, goal, backstory, tools, model |
| **Task** | description, expected output, agent, context (other tasks’ outputs) |
| **Process** | sequential, or hierarchical with a manager agent |

### Flows

A Flow is a class with typed state and decorated methods: `@start()` runs first, `@listen(step_or_label)` runs when a step finishes or a label is emitted, and `@router(step)` returns a label to choose the branch. Flows support human-in-the-loop steps and can run crews inside them.

### Combining them

The common production shape: a **Flow** owns routing, state, approvals and error handling; **Crews** do the open-ended work inside specific steps. CrewAI’s 1.x releases describe this “Flows and Crews” architecture as their production pattern.

Step through a dispute.''',
    flow=fd('A Flow that routes, with a Crew inside',
            [('st', '@start classify', None, 110, 130, 170, 'process'), ('r', '@router', 'fraud, small, review', 320, 130, 180, 'decision'),
             ('f', '@listen fraud', 'block card', 560, 40, 160, 'risk'), ('s', '@listen small', 'auto-refund', 560, 130, 160, 'process'),
             ('c', '@listen review', 'crew of analysts', 560, 220, 180, 'model'), ('o', 'State + log', None, 760, 130, 120, 'data')],
            [('st', 'r'), ('r', 'f'), ('r', 's'), ('r', 'c'), ('f', 'o', ", dashed: true"), ('s', 'o', ", dashed: true"), ('c', 'o', ", dashed: true")],
            [('Start', 'The flow classifies the dispute into typed state.', ['st'], []),
             ('Route', 'A router returns a label; only the matching listener runs.', ['r'], ['st>r']),
             ('Deterministic or autonomous', 'Fraud and small refunds follow fixed steps; complex cases go to a crew.', ['f', 's', 'c'], ['r>f', 'r>s', 'r>c']),
             ('State and log', 'Every step writes to the flow’s state for audit.', ['o'], ['f>o', 's>o', 'c>o'])], w=840),
    ex_title='an onboarding crew and a dispute flow',
    example='''With a scripted stand-in for the LLM (no key), the notebook runs a three-role crew for Acme Ltd:

| Agent | Output |
| --- | --- |
| Sanctions Screener | No sanctions match (EU, UN and OFAC lists) |
| Credit Analyst | Revenue 12.4m, leverage 2.1x: within appetite |
| Onboarding Lead (uses both outputs) | Recommend approval; analyst to sign off |

Then a Flow routes three disputes: a 120 hotel double-charge → **automatic refund**; “I did not make this purchase” → **card blocked**; a 2,400 invoice dispute → **sent to an analyst**.''',
    nb=NB + '12-3-crewai-crews-and-flows.ipynb', nb_min=15, nb_title='CrewAI: a crew of roles and a flow that routes',
    nb_text='You will run a three-role crew with shared context and a Flow that routes disputes. Then put the crew inside the flow’s review branch.',
    mistakes=[('Crews for steps that must be deterministic.', 'unpredictable routing in regulated steps.', 'put routing and approvals in a Flow.'),
              ('Vague expected outputs.', 'tasks return unusable prose.', 'state the format, like a schema or one-line answer.'),
              ('Hierarchical crews by default.', 'an extra manager model adds cost and drift.', 'start sequential; add a manager only when needed.')],
    uc=dict(finance=[('Research crews inside a controlled flow', 'An equity-research team used a crew to draft sector notes, but publication had to follow compliance review.', 'A Flow runs the research crew, then routes the draft to a compliance check and a human approval before publication.', 'Autonomous drafting without the review step risks publishing unapproved views.')],
            healthcare=[('Literature crews, clinical flows', 'A clinical-guidelines team used agents to summarize new studies.', 'A crew summarizes and grades evidence; a Flow routes any change in recommendations to a clinician panel.', 'Agents must never change clinical guidance without expert sign-off.')]),
    comparison=ct(['Crew', 'Flow'], [
        ('Control', ['Agents collaborate toward a goal', 'Explicit start, listen and router steps'], True),
        ('State', ['Task outputs passed as context', 'Typed state object'], False),
        ('Predictability', ['Lower: model-driven', 'High: code-driven'], True),
        ('Best for', ['Research, drafting, analysis', 'Routing, approvals, integration'], False)],
        'Most production systems use a Flow for control with Crews inside specific steps.'),
    quiz=[('What three fields describe a CrewAI agent’s role?', ['Name, age, tone', 'Role, goal, backstory', 'Model, temperature, seed', 'Input, output, error'], 1, 'Plus tools and model.'),
          ('What does @router do in a Flow?', ['Calls a model', 'Returns a label that selects the next step', 'Stores memory', 'Retries'], 1, 'Listeners run on that label.'),
          ('How does a later task use an earlier task’s output?', ['It can’t', 'Through context', 'Through email', 'Through a database only'], 1, 'Task context passes outputs forward.'),
          ('In the notebook, what happened to “I did not make this purchase”?', ['Auto-refund', 'Card blocked', 'Analyst', 'Ignored'], 1, 'The fraud route.'),
          ('Where should approvals live?', ['Inside a crew’s backstory', 'In a Flow step', 'In the model', 'Nowhere'], 1, 'Deterministic control.')],
    takeaways=['Crews: roles, tasks, process.', 'Flows: start, listen, router, state.', 'Flow for control; Crew for open-ended work.'],
    next='[12.4 Microsoft Agent Framework](./12-4-microsoft-agent-framework-autogen-semantic-kernel-deep-dive.mdx).',
    deeper='crews, processes, flows, memory, knowledge and production notes',
    deeper_md='''### Crews in detail

An **Agent** combines a role, goal and backstory (which shape its system prompt), a model, tools and options such as memory, delegation and maximum iterations. A **Task** has a description, an expected output, an assigned agent, optional tools and **context** (the tasks whose outputs it receives). Outputs can be validated against a Pydantic model or JSON schema, which makes downstream steps reliable.

**Processes:** *sequential* runs tasks in order; *hierarchical* adds a manager agent (or manager model) that plans, delegates and reviews. Hierarchical crews cost more and are harder to predict; use them when the work genuinely needs dynamic delegation.

### Flows in detail

A Flow is a Python class whose state is either unstructured (a dict) or structured (a Pydantic model). Methods decorated with `@start()` begin execution; `@listen(x)` runs after method `x` or when label `x` is emitted; `@router(x)` returns a label; `and_` and `or_` combine conditions. Flows can persist state, include human-feedback steps and call crews or single agents. In notebooks or other async code, use `kickoff_async`.

### Memory and knowledge

Crews can use short-term, long-term and entity memory, and **knowledge sources** (documents) for retrieval. Treat these as data stores under your retention and access rules (8.5).

### Production notes

- Pin versions: CrewAI releases frequently (many 1.x releases through 2026).
- Validate task outputs with schemas.
- Keep approvals, payments and other irreversible actions in Flow steps with explicit checks.
- Trace runs and evaluate crews (12.8, 18.1); turn off telemetry if policy requires.

**Sources:** [CrewAI changelog](https://docs.crewai.com/en/changelog) · [Flows in Studio](https://docs-platform.crewai.com/platform/en/features/studio-flows)'''))

write(P + '12-4-microsoft-agent-framework-autogen-semantic-kernel-deep-dive.mdx', dict(
    fm=fm('Microsoft Agent Framework (AutoGen & Semantic Kernel): A Deep Dive', '12.4 Microsoft Agent Framework', 4, '12.4', ['9.2', '12.1'], ['agents', 'microsoft-agent-framework', 'autogen', 'semantic-kernel', 'workflows']),
    ch='12.4', deck=D, n=20, level='Advanced', minutes=15, hands=15,
    summary='Microsoft Agent Framework, the successor to AutoGen and Semantic Kernel: agents, graph-based workflows with conditional edges, checkpointing, middleware, multi-agent orchestration patterns, declarative YAML, and MCP and A2A support.',
    prereqs=[('9.2 Orchestration frameworks', '/docs/agentic-frameworks-landscape/9-2-orchestration-frameworks-at-a-glance'), ('12.1 Selection criteria', U + '12-1-framework-landscape-recap-and-selection-criteria')],
    objectives=['Explain how Agent Framework succeeds AutoGen and Semantic Kernel', 'Build a workflow from executors and conditional edges', 'Use checkpointing and middleware for control', 'Choose among its orchestration patterns'],
    minute=['**Microsoft Agent Framework** (1.0 in April 2026, .NET and Python) merges AutoGen’s agent abstractions with Semantic Kernel’s enterprise features.',
            'Two orchestration styles: **agents** (model-driven) and **workflows** (graph-based, deterministic) with conditional edges, fan-out, checkpointing and human approvals.',
            '**Middleware** intercepts agent and tool calls for safety, logging and policy; **MCP** and **A2A** connect tools and other agents.'],
    why="Many banks, insurers and health systems standardize on Microsoft’s stack. Agent Framework gives them one supported SDK across .NET and Python, with workflows and middleware that map directly onto the controls their risk teams expect, and a path off the older AutoGen and Semantic Kernel projects.",
    idea='''### Where it came from

AutoGen (Microsoft Research’s multi-agent framework) and Semantic Kernel (Microsoft’s enterprise SDK) were combined into **Microsoft Agent Framework**. Version 1.0 shipped on 3 April 2026 for .NET and Python; the predecessors moved to maintenance.

### Main parts

| Part | What it does |
| --- | --- |
| **Agents** | Model-driven agents with tools, memory and context providers, from many model providers |
| **Workflows** | Graphs of executors (functions or agents) with edges, conditions, fan-out/fan-in, checkpointing and human-in-the-loop |
| **Middleware** | Hooks around agent, chat and function calls: content safety, logging, compliance policy |
| **Orchestration patterns** | Sequential, concurrent, handoff, group chat and Magentic-One style planning |
| **Declarative YAML** | Agents and workflows defined in version-controlled files |
| **MCP and A2A** | Tool discovery from MCP servers; agent-to-agent calls across runtimes |

### Agents or workflows?

Use **workflows** for business processes whose steps and branches you can name; use **agents** inside them where reasoning is needed. This is the scaffold-and-islands idea from Chapter 10.4, built in.

Step through a claims workflow.''',
    flow=fd('A checkpointed Agent Framework workflow',
            [('in', 'intake', 'executor', 100, 130, 130, 'process'), ('as', 'assess', 'executor or agent', 310, 60, 170, 'model'),
             ('rd', 'request_docs', None, 310, 210, 150, 'process'), ('ap', 'approval', 'human request', 540, 40, 160, 'risk'),
             ('pa', 'pay', None, 540, 140, 100, 'process'), ('cp', 'Checkpoints', 'after each superstep', 720, 220, 200, 'data')],
            [('in', 'as', ", label: 'docs ok'"), ('in', 'rd', ", label: 'missing'"), ('as', 'ap', ", label: '> 5,000'"), ('as', 'pa'), ('rd', 'cp', ", dashed: true"), ('pa', 'cp', ", dashed: true")],
            [('Executors and edges', 'Each step is an executor; edges carry messages between them.', ['in'], []),
             ('Conditional edges', 'Conditions on edges choose the path: missing documents, or assessment.', ['as', 'rd'], ['in>as', 'in>rd']),
             ('Approval or payment', 'Large payouts go to a human request; small ones are paid.', ['ap', 'pa'], ['as>ap', 'as>pa']),
             ('Checkpointing', 'State is saved as the workflow runs, so long processes survive interruptions.', ['cp'], ['rd>cp', 'pa>cp'])], w=840),
    ex_title='three claims through a real workflow',
    example='''The notebook builds the workflow with the real `agent-framework` package and plain function executors (no key).

| Claim | Path | Output |
| --- | --- | --- |
| C-1, 800, documents complete | intake → assess → pay | pay 800 |
| C-2, 7,500, documents complete | intake → assess → approval | needs approval for 7,500 |
| C-3, 300, photo missing | intake → request_docs | request ['photo'] |

The in-memory checkpoint store held **11 checkpoints** after the three runs.''',
    nb=NB + '12-4-agent-framework-workflow.ipynb', nb_min=15, nb_title='Microsoft Agent Framework: a checkpointed workflow',
    nb_text='You will build a workflow from executors and conditional edges, run three claims and count checkpoints. Then add a fraud check and a parallel fan-out.',
    mistakes=[('Staying on AutoGen or Semantic Kernel for new work.', 'building on projects in maintenance mode.', 'start new work on Agent Framework; plan migrations.'),
              ('Agents where a workflow fits.', 'unpredictable paths in a known process.', 'use workflows for named steps, agents inside them.'),
              ('Policy in prompts.', 'controls that can be talked around.', 'put content safety and policy in middleware.')],
    uc=dict(finance=[('Migrating a Semantic Kernel claims assistant', 'An insurer’s Semantic Kernel assistant needed multi-step orchestration and approvals it was never designed for.', 'The team moved to Agent Framework workflows: deterministic steps for intake and limits, an agent for the free-text assessment, a human request for large payouts, and middleware for logging.', 'Migration changes behavior: rerun the full evaluation suite before switching traffic.')],
            healthcare=[('Middleware for clinical content safety', 'A hospital’s patient-messaging agents needed one safety policy applied to every model call.', 'A middleware layer applies content safety and PHI checks to all agents without changing their prompts.', 'Middleware must be tested like code: a misconfigured filter can silently block or allow messages.')]),
    comparison=ct(['Agent Framework workflows', 'Agent Framework agents', 'AutoGen / Semantic Kernel (legacy)'], [
        ('Control', ['Graph of executors, explicit edges', 'Model-driven with tools', 'Varied; now in maintenance'], True),
        ('Durability', ['Checkpointing and hydration', 'Sessions and memory providers', 'Limited'], False),
        ('Governance hooks', ['Human requests, approvals', 'Middleware pipeline', 'Filters (SK), custom (AutoGen)'], True),
        ('Use for', ['Business processes', 'Reasoning steps inside them', 'Existing systems only'], False)],
        'New work starts on Agent Framework; workflows give the structure, agents give the reasoning.'),
    quiz=[('Which projects does Agent Framework succeed?', ['LangChain and LlamaIndex', 'AutoGen and Semantic Kernel', 'CrewAI and Swarm', 'MCP and A2A'], 1, 'Both moved to maintenance.'),
          ('What is a workflow made of?', ['Prompts only', 'Executors connected by edges', 'Crews', 'Blackboards'], 1, 'Executors can be functions or agents.'),
          ('What is middleware for?', ['Training', 'Intercepting calls for safety, logging and policy', 'Storage', 'Billing'], 1, 'Without changing prompts.'),
          ('In the notebook, where did claim C-3 go?', ['Pay', 'Approval', 'Request documents', 'Fraud'], 2, 'A photo was missing.'),
          ('When should you choose a workflow over an agent?', ['Never', 'When the steps and branches can be named', 'Always', 'Only in .NET'], 1, 'Agents go inside steps that need reasoning.')],
    takeaways=['One SDK replacing AutoGen and Semantic Kernel.', 'Workflows for structure, agents for reasoning.', 'Middleware for policy; MCP and A2A for interoperability.'],
    next='[12.5 OpenAI Agents SDK and the Responses API](./12-5-openai-agents-sdk-and-responses-api-deep-dive.mdx).',
    deeper='lineage, workflow engine, orchestration patterns, middleware, declarative definitions and migration',
    deeper_md='''### Lineage and status

Microsoft announced Agent Framework in October 2025 as the successor to AutoGen and Semantic Kernel, reached Release Candidate in February 2026 and 1.0 general availability on 3 April 2026 for both .NET and Python. Microsoft describes it as combining AutoGen’s simple agent abstractions with Semantic Kernel’s session state, type safety, middleware and telemetry, plus graph-based workflows. The Agent Harness runtime and hosted agents on Microsoft Foundry followed later in 2026.

### Workflow engine

Workflows are built with `WorkflowBuilder` from **executors** (decorated functions, classes or agents) and **edges**: simple, conditional, switch-case, fan-out and fan-in. Executors receive typed messages, send messages to successors and yield outputs. A checkpoint storage records state as the workflow runs so long processes can be paused and resumed (checkpointing and hydration). Human-in-the-loop uses request/response messages that pause until a person answers.

### Orchestration patterns

Ready-made multi-agent patterns include sequential, concurrent, handoff, group chat and Magentic-One (a planner that tracks progress and delegates), each supporting streaming, checkpointing and approvals.

### Middleware, memory and declarative definitions

Middleware wraps agent runs, chat calls and function calls; use it for content safety, PII redaction, logging and policy. Context providers and memory plug in retrieval and long-term memory. Agents and workflows can be defined in YAML, version-controlled and loaded with one call.

### Interoperability

Agents can discover and call tools on MCP servers and call or expose agents over A2A. Telemetry uses OpenTelemetry (12.8).

### Migration notes

Map AutoGen agents and group chats to Agent Framework agents and group-chat orchestration; map Semantic Kernel plugins and filters to tools and middleware. Re-run evaluations (18.1) after migrating.

**Sources:** [Agent Framework 1.0 announcement](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) · [Inside Agent Framework 1.0](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/the-future-of-agentic-ai-inside-microsoft-agent-framework-1-0/4510698) · [Harness and hosted agents GA (InfoQ)](https://infoq.com/news/2026/08/agent-framework-harness-ga)'''))

write(P + '12-5-openai-agents-sdk-and-responses-api-deep-dive.mdx', dict(
    fm=fm('OpenAI Agents SDK & Responses API: A Deep Dive', '12.5 OpenAI Agents SDK', 5, '12.5', ['8.4', '12.1'], ['agents', 'openai-agents-sdk', 'responses-api', 'handoffs', 'guardrails']),
    ch='12.5', deck=D, n=25, level='Advanced', minutes=15, hands=15,
    summary='OpenAI’s agent stack after the Assistants API: the Responses API, and the Agents SDK’s small set of primitives (agents, tools, handoffs and agents-as-tools, guardrails, sessions, tracing), plus its 2026 harness and sandbox agents.',
    prereqs=[('8.4 Tool use', '/docs/agents-foundations/8-4-tool-use-and-function-calling-deep-dive'), ('12.1 Selection criteria', U + '12-1-framework-landscape-recap-and-selection-criteria')],
    objectives=['Explain why the Assistants API was retired and what replaced it', 'Build an agent with tools, a handoff and a guardrail', 'Use sessions to keep conversation history', 'Know when to use the SDK and when the Responses API alone'],
    minute=['The **Assistants API** was sunset on **26 August 2026**; the **Responses API** is OpenAI’s single core API for model calls with tools and state.',
            'The **Agents SDK** adds a runtime with a few primitives: **agents**, **tools**, **handoffs** or **agents-as-tools**, **guardrails**, **sessions** and **tracing**.',
            'An April 2026 update added a model-native **harness** and **sandbox agents** for long-running work with files and code.'],
    why="Teams with Assistants-era integrations had to migrate in 2026, and many new agents are built on OpenAI models. Knowing the SDK’s primitives, especially handoffs, guardrails and sessions, lets teams build quickly while keeping the controls regulated work needs.",
    idea='''### Responses API vs Agents SDK

| Use | When |
| --- | --- |
| **Responses API** directly | Short-lived calls that mainly return a model response, with hosted tools such as web or file search |
| **Agents SDK** | You want the runtime to manage turns, tool execution, handoffs, guardrails, sessions and tracing |

### The primitives

| Primitive | What it does |
| --- | --- |
| **Agent** | Instructions, model, tools, handoffs, guardrails |
| **Function tool** | A Python function with a schema generated from its signature and docstring |
| **Handoff** | Transfers the conversation to another agent |
| **Agent as tool** | Calls another agent like a tool and gets its answer back |
| **Guardrails** | Input and output checks that can stop a run (tripwires) |
| **Session** | Stores conversation history between runs |
| **Tracing** | Records each run’s model calls, tools and handoffs |

### 2026 additions

The April 2026 update added a model-native **harness** (approvals, tracing, resume bookkeeping around the loop) and **sandbox agents** that work in isolated container workspaces through pluggable sandbox providers. The SDK also works with many non-OpenAI models through Chat Completions-compatible endpoints.

Step through a run.''',
    flow=fd('An Agents SDK run with a guardrail and a handoff',
            [('u', 'User input', None, 90, 130, 130, 'data'), ('g', 'Input guardrail', 'card numbers?', 270, 130, 160, 'risk'),
             ('f', 'Front desk agent', 'tools, handoffs', 470, 130, 170, 'model'), ('t', 'get_payment', 'function tool', 680, 50, 150, 'process'),
             ('r', 'Refunds agent', 'handoff', 680, 210, 150, 'model')],
            [('u', 'g'), ('g', 'f', ", label: 'pass'"), ('f', 't', ", label: 'status'"), ('f', 'r', ", label: 'refund'")],
            [('Check the input', 'An input guardrail runs first and can trip the run.', ['u', 'g'], ['u>g']),
             ('The agent decides', 'The front desk agent picks a tool call or a handoff.', ['f'], ['g>f']),
             ('Call a tool', 'A status question calls the get_payment function tool.', ['t'], ['f>t']),
             ('Or hand off', 'A refund request transfers the conversation to the Refunds agent.', ['r'], ['f>r'])]),
    ex_title='front desk, refunds and a blocked card number',
    example='''The notebook uses the real `openai-agents` package with a scripted stand-in model (no key).

| Input | Agent that answered | Result |
| --- | --- | --- |
| “What is the status of P-1001?” | Front desk | Payment status: settled, 120.00 (via `get_payment`) |
| “I want a refund” | **Refunds** (handoff) | Refunds team here: which payment should we refund? |
| “My card number is 4111…” | none | **Blocked by the input guardrail** before the model ran |

Two runs in a session stored **6 items** of history for client-42.''',
    nb=NB + '12-5-openai-agents-sdk.ipynb', nb_min=15, nb_title='OpenAI Agents SDK: tools, handoffs, guardrails and sessions',
    nb_text='You will run tools, a handoff, an input guardrail and a session with the real SDK. Then add an output guardrail and try agents-as-tools.',
    mistakes=[('Building on retired APIs.', 'integrations stop working at sunset.', 'move Assistants-era code to the Responses API or the SDK.'),
              ('Handoffs where a tool call fits.', 'the user loses the original agent’s context.', 'use agents-as-tools when the first agent should keep control.'),
              ('Tracing sensitive data without a policy.', 'personal data stored in traces.', 'configure or disable tracing to match data rules.')],
    uc=dict(finance=[('Migrating an Assistants-based advisor tool', 'A wealth manager’s Assistants-based research tool had to move before the August 2026 sunset.', 'Threads became SDK sessions, assistants became agents with the same instructions and tools, and the move was verified against a saved evaluation set.', 'Migrations that skip evaluation can change answers clients rely on.')],
            healthcare=[('Guardrails at the front door', 'A patient-portal agent sometimes received full card numbers and clinical details it was not meant to process.', 'Input guardrails trip on card numbers and route clinical questions to a nurse line before the model runs.', 'Guardrail checks need their own tests; a missed pattern lets data through.')]),
    comparison=ct(['Responses API', 'Agents SDK', 'Assistants API (retired)'], [
        ('Status', ['Current core API', 'Current, open source (MIT)', 'Sunset 26 August 2026'], True),
        ('Agent loop', ['You run it', 'Runner manages turns and tools', 'Server-side runs'], True),
        ('Multi-agent', ['Hand-built', 'Handoffs and agents-as-tools', 'Not built in'], False),
        ('History', ['You pass state, or server-managed conversations', 'Sessions', 'Threads'], False)],
        'Use the Responses API for single calls; the Agents SDK when you want a managed loop with handoffs, guardrails and sessions.'),
    quiz=[('What replaced the Assistants API?', ['Chat Completions only', 'The Responses API', 'Nothing', 'Fine-tuning'], 1, 'Sunset 26 August 2026.'),
          ('What does a handoff do?', ['Calls a tool', 'Transfers the conversation to another agent', 'Ends the run', 'Stores history'], 1, 'Agents-as-tools keep control instead.'),
          ('When does an input guardrail run?', ['After the answer', 'Before or alongside the agent, and can stop the run', 'Never', 'Only in tracing'], 1, 'A tripwire stops it.'),
          ('In the notebook, which agent answered the refund request?', ['Front desk', 'Refunds', 'None', 'Both'], 1, 'Via a handoff.'),
          ('What did the April 2026 update add?', ['A new model', 'A model-native harness and sandbox agents', 'Crews', 'Blackboards'], 1, 'For long-running work.')],
    takeaways=['Responses API replaced Assistants.', 'Agents, tools, handoffs, guardrails, sessions, tracing.', 'Configure tracing to your data rules.'],
    next='[12.6 Model Context Protocol Deep Dive](./12-6-model-context-protocol-mcp-deep-dive-and-architecture.mdx).',
    deeper='migration from Assistants, the run loop, guardrails, sessions, tracing, sandbox agents and model providers',
    deeper_md='''### From Assistants to Responses

OpenAI announced the Assistants API deprecation in August 2025 with a one-year window; it was sunset on 26 August 2026. The migration maps assistants to prompts or agent definitions (instructions, model, tools kept in your application), threads to conversations or sessions, and runs to Responses calls or SDK runs.

### The run loop

`Runner.run(agent, input)` calls the model, executes any tool calls, follows handoffs, and repeats until the agent produces a final output (or a maximum number of turns is reached). Function tools get their JSON schema from the Python signature and docstring. A **handoff** is presented to the model as a tool named like `transfer_to_<agent>`; choosing it switches the active agent. `agent.as_tool()` instead calls another agent and returns its output to the caller.

### Guardrails

Input guardrails check the user input; output guardrails check the final output; tool guardrails check tool inputs and outputs. A guardrail returns a result with `tripwire_triggered`; if true, the run raises an exception the application handles. Guardrails can run in parallel with the agent to save time, or before it to save tokens.

### Sessions and tracing

Sessions (SQLite, Redis, OpenAI Conversations and others) store items between runs so the agent sees history without you passing it. Tracing records spans for agent runs, model calls, tools, handoffs and guardrails, sent to OpenAI’s dashboard by default or to other processors; disable or redirect it when data rules require.

### Harness, sandboxes and models

The April 2026 update separated the **harness** (the control plane: loop, tools, handoffs, approvals, tracing, resume) from the **compute** where generated code runs, with sandbox agents in isolated workspaces from providers such as E2B and Modal (10.5). The SDK supports other model providers through compatible endpoints.

**Sources:** [Assistants API retirement notice](https://developers.openai.com/api/docs/assistants) · [The next evolution of the Agents SDK](https://openai.com/index/the-next-evolution-of-the-agents-sdk/) · [Agents SDK documentation](https://openai.github.io/openai-agents-python/)'''))

write(P + '12-6-model-context-protocol-mcp-deep-dive-and-architecture.mdx', dict(
    fm=fm('Model Context Protocol (MCP): Deep Dive & Architecture', '12.6 Model Context Protocol (MCP)', 6, '12.6', ['9.4', '8.4'], ['mcp', 'protocols', 'tools', 'interoperability', 'security']),
    ch='12.6', deck=D, n=30, level='Advanced', minutes=15, hands=15,
    summary='MCP in depth: hosts, clients and servers; tools, resources and prompts; transports and authorization; the 2026-07-28 stateless revision; and how to secure and operate MCP servers in an enterprise.',
    prereqs=[('9.4 MCP and A2A at a glance', '/docs/agentic-frameworks-landscape/9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page'), ('8.4 Tool use', '/docs/agents-foundations/8-4-tool-use-and-function-calling-deep-dive')],
    objectives=['Describe MCP’s host, client and server roles', 'Use tools, resources and prompts correctly', 'Explain what the 2026-07-28 stateless revision changed', 'Secure and operate MCP servers'],
    minute=['An **MCP server** exposes **tools** (actions), **resources** (read-only data) and **prompts** (templates) to any MCP-capable **client** inside a **host** application.',
            'The **2026-07-28** revision made the protocol **stateless**: every request carries its version and capabilities, servers implement `server/discover`, and they scale behind ordinary load balancers.',
            'Treat every server as a trust boundary: **OAuth**, allow-lists, least-privilege tools and logged calls.'],
    why="MCP has become the standard way to connect agents to enterprise systems. A bank or hospital that exposes core systems once, through well-governed MCP servers, avoids dozens of custom connectors, but a poorly governed server becomes a direct path for data leaks and prompt injection.",
    idea='''### Roles

| Role | Example |
| --- | --- |
| **Host** | The AI application (an agent, an IDE, a chat app) |
| **Client** | The host’s connector to one server |
| **Server** | Exposes capabilities from a system (payments, EHR, market data) |

### Server primitives

| Primitive | Controlled by | Use |
| --- | --- | --- |
| **Tools** | The model | Actions and lookups with a JSON schema |
| **Resources** | The application | Read-only context such as policies or records |
| **Prompts** | The user | Reusable templates |

Clients can also offer servers features such as **elicitation** (ask the user for input) and **sampling** (ask the host’s model).

### The 2026-07-28 revision

- **Stateless core:** no protocol-level session; each request carries protocol version and client capabilities in `_meta`.
- **`server/discover`** advertises versions, capabilities and identity; version mismatches return a clear error.
- **Multi round-trip requests** for steps that need input mid-call.
- A **deprecation policy** with at least twelve months’ notice; the old HTTP+SSE transport is deprecated in favor of Streamable HTTP.

Step through a call.''',
    flow=fd('An MCP call in the stateless revision',
            [('h', 'Host + client', 'agent app', 100, 130, 160, 'model'), ('lb', 'Load balancer', 'any instance', 300, 130, 160, 'process'),
             ('s', 'MCP server', 'tools, resources, prompts', 520, 130, 200, 'data'), ('a', 'OAuth', 'token, scopes', 300, 40, 150, 'risk'),
             ('sys', 'Core system', 'payments, EHR', 730, 130, 150, 'data')],
            [('h', 'a', ", dashed: true"), ('h', 'lb', ", label: 'tools/call'"), ('lb', 's'), ('s', 'sys')],
            [('Authorize', 'The client gets a scoped OAuth token for this server.', ['h', 'a'], ['h>a']),
             ('Self-contained request', 'Each request carries its version and capabilities, so any instance can serve it.', ['lb'], ['h>lb']),
             ('Server runs the tool', 'The server validates arguments and calls the system with least privilege.', ['s'], ['lb>s']),
             ('Real system', 'Results return as content and structured data; errors return so the model can correct itself.', ['sys'], ['s>sys'])], w=820),
    ex_title='an FX server with the official Python SDK',
    example='''The notebook builds a server with the official MCP Python SDK (v2, which speaks protocol **2026-07-28**) and calls it in-process:

| Call | Result |
| --- | --- |
| list tools | `get_fx_rate` with schema `{pair: string}` |
| `get_fx_rate(EURUSD)` | 1.09 (structured: `{"result": 1.09}`) |
| `get_fx_rate(XXXYYY)` | error result: unknown pair; use one of EURUSD, GBPUSD |
| read `policy://fx-limits` | Max 1,000,000 USD equivalent per trade |
| prompt `explain_rate` | “Explain today’s EURUSD rate to a retail client…” |

The error is returned as a tool result, not a crash, so the model can retry with a valid pair.''',
    nb=NB + '12-6-mcp-server-and-client.ipynb', nb_min=15, nb_title='MCP: build a server and call it',
    nb_text='You will expose a tool, a resource and a prompt, then discover and call them from a client. Then add a limit check that returns a tool error.',
    mistakes=[('Broad, do-everything tools.', 'the model can reach far more than the task needs.', 'small tools with narrow scopes and validated arguments.'),
              ('Unvetted third-party servers.', 'prompt injection through tool descriptions or results; data leaks.', 'allow-list and review servers; pin versions.'),
              ('Building on deprecated transports.', 'breakage as deprecated features are removed.', 'use Streamable HTTP and track the deprecation registry.')],
    uc=dict(finance=[('One governed MCP server for payments', 'Several agent teams wanted payment lookups and holds, each building its own connector.', 'A platform team runs one MCP server with read tools for all agents and a hold tool restricted by OAuth scope, logging every call with the caller’s identity.', 'A hold tool without scopes would let any agent freeze accounts.')],
            healthcare=[('Read-only resources for clinical context', 'A documentation agent needed medication lists and allergies but must never write to the record.', 'The EHR team exposed medications and allergies as MCP resources for one patient at a time, with no write tools.', 'Over-broad resources can expose other patients’ data to the model.')]),
    comparison=ct(['MCP tools', 'MCP resources', 'MCP prompts'], [
        ('Who triggers it', ['The model', 'The application', 'The user'], True),
        ('Side effects', ['Possible: govern carefully', 'None: read-only', 'None'], True),
        ('Typical use', ['Lookups and actions', 'Policies, records, files as context', 'Reusable task templates'], False),
        ('Key control', ['Scopes, validation, approval', 'Access filtering per user', 'Review of template content'], False)],
        'Expose data as resources and actions as tools; keep write tools few, narrow and scoped.'),
    quiz=[('Who controls MCP tools?', ['The user', 'The model', 'The server admin only', 'Nobody'], 1, 'Resources are application-controlled; prompts user-controlled.'),
          ('What did the 2026-07-28 revision change most?', ['It added sessions', 'It made the protocol stateless', 'It removed tools', 'It required gRPC'], 1, 'Requests carry their own version and capabilities.'),
          ('What must servers implement in that revision?', ['initialize only', 'server/discover', 'agent cards', 'webhooks'], 1, 'To advertise versions and capabilities.'),
          ('In the notebook, how was the unknown currency pair handled?', ['The server crashed', 'An error result the model can act on', 'It returned 0', 'It was ignored'], 1, 'The model can retry.'),
          ('What is the main security rule for MCP servers?', ['Trust all servers', 'Treat each as a trust boundary: OAuth, allow-lists, least privilege, logs', 'Disable logs', 'Use one admin token'], 1, 'Servers reach real systems.')],
    takeaways=['Host, client, server; tools, resources, prompts.', '2026-07-28: stateless, server/discover, deprecation policy.', 'Govern every server as a trust boundary.'],
    next='[12.7 A2A and Interoperability Standards](./12-7-agent-to-agent-a2a-protocols-and-interoperability-standards.mdx).',
    deeper='architecture, transports, authorization, the 2026-07-28 changes, SDKs and an enterprise operating model',
    deeper_md='''### Architecture and messages

MCP uses JSON-RPC 2.0 messages. A host creates one client per server. Servers expose `tools/list` and `tools/call`, `resources/list` and `resources/read` (with subscriptions for updates), and `prompts/list` and `prompts/get`. Tool results include unstructured content and, optionally, structured content validated against an output schema. Input-validation failures should come back as tool execution errors so the model can correct itself.

### Transports

**stdio** for local servers launched by the host; **Streamable HTTP** for remote servers. The older HTTP+SSE transport, deprecated since 2025, is now formally deprecated under the lifecycle policy.

### Authorization

Remote servers use OAuth 2.1-style authorization: the server is a resource server; clients obtain tokens from an authorization server, with discovery metadata and client registration (including Client ID Metadata Documents). Recent revisions tightened validation, for example requiring the issuer parameter to be checked. Never pass a user’s token through to downstream systems unchanged; exchange or scope it.

### What 2026-07-28 changed

The fifth spec release moved MCP to a stateless request/response core: protocol version, client identity and capabilities travel in each request’s `_meta`; servers implement `server/discover`; protocol-level sessions are gone, so any request can land on any instance behind a round-robin load balancer. Servers that need state mint an explicit handle the model passes back. It also added multi round-trip requests, a required `resultType` on results, OpenTelemetry trace-context propagation in `_meta`, and a feature lifecycle with a minimum twelve-month deprecation window. The project targets two revisions a year (March and September).

### SDKs

Official SDKs implement both clients and servers. The Python SDK v2 renamed `FastMCP` to `MCPServer`; v1 code should pin `mcp<2` until migrated.

### Enterprise operating model

- A **registry** of approved servers with owners, versions and data classifications.
- **Gateways** to apply authentication, rate limits, logging and policy centrally.
- **Least-privilege tools**, with approval gates (10.6) for irreversible actions.
- **Red-team** tool descriptions and results for injection; treat them as untrusted input.
- **Trace** calls end to end (12.8) and evaluate tool use (18.1).

**Sources:** [MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) · [Release announcement](https://blog.modelcontextprotocol.io/posts/2026-07-28/) · [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/)'''))

write(P + '12-7-agent-to-agent-a2a-protocols-and-interoperability-standards.mdx', dict(
    fm=fm('Agent-to-Agent (A2A) Protocols & Interoperability Standards', '12.7 A2A & Interoperability', 7, '12.7', ['9.4', '11.3'], ['a2a', 'protocols', 'interoperability', 'agent-cards']),
    ch='12.7', deck=D, n=35, level='Advanced', minutes=15, hands=15,
    summary='A2A v1.0 in depth: agent cards for discovery and trust, tasks and their states, messages and artifacts, streaming and push notifications, transports and security, and how A2A fits with MCP, payments extensions and the Agentic AI Foundation.',
    prereqs=[('9.4 MCP and A2A at a glance', '/docs/agentic-frameworks-landscape/9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page'), ('11.3 Message passing', '/docs/multi-agent-systems/11-3-agent-communication-protocols-and-message-passing')],
    objectives=['Publish and verify an agent card', 'Follow a task through its states', 'Choose polling, streaming or push notifications', 'Place A2A alongside MCP in an architecture'],
    minute=['**A2A** lets independently built agents work together: discover each other via **agent cards**, delegate **tasks**, and exchange **messages** and **artifacts**.',
            'A task moves through **submitted, working, input-required** and a terminal state (**completed, failed, canceled, rejected**); results arrive by **polling, streaming (SSE) or push notifications**.',
            '**A2A v1.0** (March 2026) added signed agent cards and multiple bindings (JSON-RPC, gRPC, HTTP+JSON); A2A joined the **Agentic AI Foundation** in August 2026.'],
    why="Banks and hospitals increasingly need agents that cross organizational lines: a payer’s eligibility agent, a vendor’s KYC agent, a partner’s logistics agent. A2A provides a common contract for discovery, delegation and status, while keeping each agent’s internals private, which is what contracts and data-sharing rules usually require.",
    idea='''### Four things A2A standardizes

| Element | What it is |
| --- | --- |
| **Agent card** | A JSON manifest at `/.well-known/agent-card.json`: name, skills, endpoint, capabilities, security schemes; can be **signed** |
| **Task** | A unit of work with an ID and a state |
| **Message** | A turn from the client or the agent, made of parts (text, files, data) |
| **Artifact** | The output the agent produces |

### Task states

`submitted → working → input-required → … → completed | failed | canceled | rejected`. `input-required` lets the remote agent ask for missing information (for example, a date of birth) without exposing how it works.

### Getting results

Poll the task, **subscribe** to a stream of updates (SSE), or register a **push notification** webhook for long-running work.

### A2A and MCP together

MCP connects an agent to its tools and data; A2A connects agents to each other. A KYC agent might use MCP internally to reach sanctions lists, and expose itself to partners over A2A.

Step through a delegated check.''',
    flow=fd('A delegated KYC check over A2A',
            [('c', 'Client agent', None, 90, 130, 130, 'model'), ('card', 'Agent card', 'signed, skills', 280, 40, 160, 'data'),
             ('t', 'Task', 'submitted → working', 300, 180, 190, 'process'), ('ir', 'input-required', 'date of birth', 520, 180, 170, 'risk'),
             ('done', 'completed', 'artifact', 720, 130, 140, 'output')],
            [('c', 'card', ", label: 'discover'"), ('c', 't', ", label: 'send'"), ('t', 'ir'), ('ir', 'done', ", label: 'answer'")],
            [('Discover and verify', 'Fetch the agent card and verify its signature before trusting it.', ['c', 'card'], ['c>card']),
             ('Send a task', 'The task starts as submitted, then working; updates stream back.', ['t'], ['c>t']),
             ('Input required', 'The remote agent asks for the date of birth; the client answers on the same task.', ['ir'], ['t>ir']),
             ('Completed', 'An artifact returns the result; the remote agent’s lists and tools stay private.', ['done'], ['ir>done'])]),
    ex_title='a KYC agent with a signed card',
    example='''The notebook follows the A2A v1.0 shapes in plain Python (an HMAC stands in for the card signature).

| Step | Result |
| --- | --- |
| Verify the published card | **verified** |
| Verify a card with the URL changed | **not verified** |
| Screen “Ana Silva” | submitted → working → **input-required** (date of birth) |
| Send the date of birth | working → completed: **clear** |
| Screen “Ivan Petrov” with date of birth | completed: **possible match, analyst review** |''',
    nb=NB + '12-7-a2a-task-lifecycle.ipynb', nb_min=15, nb_title='A2A: discovery, a task lifecycle and a signed card',
    nb_text='You will verify an agent card, run tasks through input-required to completed, and resume a task. Then add a rejected state.',
    mistakes=[('Trusting unsigned cards.', 'a spoofed endpoint receives your data.', 'verify card signatures and pin trusted issuers.'),
              ('Blocking on long tasks.', 'timeouts and duplicate submissions.', 'use streaming or push notifications with task IDs.'),
              ('Using A2A where MCP fits.', 'a remote “agent” wrapped around a simple lookup.', 'use MCP for tools and data, A2A for real agents.')],
    uc=dict(finance=[('A vendor KYC agent across firms', 'A bank wanted to use a vendor’s screening agent without sharing its own systems, or seeing the vendor’s.', 'The bank’s onboarding agent discovers the vendor’s signed card, sends A2A tasks with minimal data, answers input-required prompts and stores artifacts with the case.', 'Contracts must cover data retention on the vendor side; A2A carries the data but not the agreement.')],
            healthcare=[('Payer eligibility over A2A', 'A hospital’s scheduling agent needed real-time eligibility answers from several payers.', 'Each payer publishes an agent card with an eligibility skill; the hospital agent sends tasks and receives push notifications when checks finish.', 'Only the minimum patient data needed should cross the boundary.')]),
    comparison=ct(['A2A', 'MCP', 'Custom REST integration'], [
        ('Connects', ['Agent to agent', 'Agent to tools and data', 'One system to another'], True),
        ('Discovery', ['Agent cards (signable)', 'server/discover, tool lists', 'Documentation'], False),
        ('Long-running work', ['Tasks, streaming, push notifications', 'Request/response (+ multi round-trip)', 'Hand-built'], True),
        ('Remote internals', ['Opaque by design', 'Exposed as tools/resources', 'Varies'], False)],
        'Use MCP inside an agent’s boundary and A2A across agent and organizational boundaries.'),
    quiz=[('Where is an A2A agent card published?', ['In a PDF', 'At /.well-known/agent-card.json', 'In the model weights', 'In a cookie'], 1, 'A fixed discovery path.'),
          ('What does input-required mean?', ['The task failed', 'The remote agent needs more information on the same task', 'The card is invalid', 'The user logged out'], 1, 'The client answers and the task continues.'),
          ('Which delivery options does A2A support?', ['Email only', 'Polling, streaming and push notifications', 'Fax', 'None'], 1, 'Pick by task length.'),
          ('In the notebook, why did the tampered card fail?', ['Expired', 'Its signature no longer matched', 'Wrong skill', 'No network'], 1, 'The URL had been changed.'),
          ('When did A2A join the Agentic AI Foundation?', ['2024', 'August 2026', 'Never', 'March 2026'], 1, 'Alongside MCP.')],
    takeaways=['Cards, tasks, messages, artifacts.', 'Stream or push for long tasks; verify signed cards.', 'MCP inside, A2A across boundaries.'],
    next='[12.8 The Wider Tool Ecosystem](./12-8-the-wider-tool-ecosystem-vector-stores-orchestration-observability.mdx).',
    deeper='v1.0 changes, transports, security, extensions such as payments, governance and adoption',
    deeper_md='''### History and governance

Google launched A2A in April 2025 and donated it to the Linux Foundation in June 2025 with founding members including AWS, Cisco, Microsoft, Salesforce, SAP and ServiceNow. IBM’s Agent Communication Protocol merged into A2A in August 2025. A2A v1.0, the first stable specification, shipped in March 2026, and A2A joined the Agentic AI Foundation (alongside MCP) on 17 August 2026.

### What v1.0 added

Multi-protocol bindings (JSON-RPC 2.0, gRPC and HTTP+JSON) with version negotiation; multi-tenancy; signed agent cards for cryptographic identity verification; authenticated extended cards; and task listing with filtering. The canonical definition is a protobuf file, with a JSON Schema bundle generated from it.

### Operations

`SendMessage` and `SendStreamingMessage` start or continue work; `GetTask`, `ListTasks`, `CancelTask` and `SubscribeToTask` manage it; push-notification configurations register webhooks for a task. Subscribing to a task already in a terminal state returns an error.

### Security

Agent cards declare security schemes (OAuth 2.0, OpenID Connect, API keys, mutual TLS). Verify card signatures, authenticate every call, authorize per skill, validate webhook callbacks, and log task IDs end to end. Treat artifacts from other agents as untrusted input.

### Extensions

Extensions add domain features without changing the core. The Agent Payments Protocol (AP2) extends A2A for agent-initiated commerce with a payment-authorization layer.

**Sources:** [A2A joins AAIF](https://aaif.io/blog/a2a-joins-aaif) · [A2A v1.0 builder’s guide](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) · [A2A specification](https://a2a-protocol.org/latest/specification/)'''))

write(P + '12-8-the-wider-tool-ecosystem-vector-stores-orchestration-observability.mdx', dict(
    fm=fm('The Wider Tool Ecosystem: Vector Stores, Orchestration, Observability', '12.8 The Wider Tool Ecosystem', 8, '12.8', ['6.3', '10.9'], ['observability', 'opentelemetry', 'vector-stores', 'durable-execution', 'gateways']),
    ch='12.8', deck=D, n=40, level='Advanced', minutes=12, hands=12,
    summary='The layers around an agent framework: vector stores and retrieval, durable execution and workflow engines, model and MCP gateways, and observability with OpenTelemetry GenAI conventions and tools such as Langfuse, Phoenix and Datadog.',
    prereqs=[('6.3 Vector databases', '/docs/rag-knowledge-systems/6-3-vector-databases-compared'), ('10.9 Cost and reliability', '/docs/agentic-architectures/10-9-cost-latency-and-reliability-engineering-for-agents')],
    objectives=['Map the layers around an agent framework', 'Explain when to add a durable-execution engine', 'Instrument an agent with OpenTelemetry GenAI spans', 'Choose observability tools without lock-in'],
    minute=['A production agent needs more than a framework: **retrieval** (vector stores), **durable execution**, **gateways** for models and tools, and **observability**.',
            '**OpenTelemetry** is the vendor-neutral way to trace agents; its **GenAI conventions** (`gen_ai.*`) are still in development but widely supported.',
            'Instrument once with OpenTelemetry and send traces to the tool you choose: Langfuse, Phoenix, Datadog and others accept them.'],
    why="Most production incidents with agents are found and fixed through traces: a slow tool, a retry storm, a cost spike. Teams that build on open standards can change vendors as the market consolidates (several observability vendors were acquired in 2026) without re-instrumenting everything.",
    idea='''### The layers

| Layer | Job | Examples |
| --- | --- | --- |
| **Retrieval** | Store and search embeddings | Vector databases and search engines (6.3) |
| **Durable execution** | Guarantee long runs finish after crashes | Workflow engines such as Temporal; queues |
| **Gateways** | Route, limit and log model and MCP traffic | Model gateways, MCP gateways |
| **Observability** | Trace, measure and debug runs | OpenTelemetry + Langfuse, Phoenix, Datadog, LangSmith |
| **Evaluation** | Score quality offline and online | Chapter 18.1 |

### Tracing an agent

An agent run becomes a tree of **spans**: `invoke_agent` at the root, `chat` spans for model calls (with token usage), `execute_tool` spans for tools, and retrieval spans. GenAI attribute names such as `gen_ai.operation.name`, `gen_ai.usage.input_tokens` and `gen_ai.tool.name` let any backend understand them.

### Status of the standard

The GenAI conventions moved to their own repository in June 2026 so they can evolve faster; they remain in *development* status, so pin a version and check names when upgrading.

Step through a trace.''',
    flow=fd('One agent run as an OpenTelemetry trace',
            [('root', 'invoke_agent', 'claims-agent', 110, 130, 170, 'model'), ('c1', 'chat plan', 'tokens', 340, 40, 150, 'process'),
             ('t1', 'execute_tool', 'get_claim_history', 340, 130, 200, 'risk'), ('c2', 'chat answer', 'tokens', 340, 220, 150, 'process'),
             ('be', 'Backend', 'Langfuse, Phoenix, Datadog', 640, 130, 230, 'data')],
            [('root', 'c1'), ('root', 't1'), ('root', 'c2'), ('t1', 'be', ", dashed: true, label: 'OTLP'")],
            [('A root span per run', 'invoke_agent wraps everything the agent does.', ['root'], []),
             ('Model calls', 'chat spans record model name and token usage.', ['c1', 'c2'], ['root>c1', 'root>c2']),
             ('Tool calls', 'execute_tool spans record the tool and errors, such as a timeout and its retry.', ['t1'], ['root>t1']),
             ('Export once, choose a backend', 'OTLP export lets you send the same spans to the backend you choose.', ['be'], ['t1>be'])], w=820),
    ex_title='tracing one claims-agent run',
    example='''The notebook records spans with the real OpenTelemetry SDK (in-memory exporter):

| Span | Duration | Notes |
| --- | --- | --- |
| invoke_agent claims-agent | 802 ms | root |
| chat plan | 120 ms | 2,400 in / 180 out tokens |
| execute_tool get_policy | 50 ms | |
| execute_tool get_claim_history | **400 ms** | **ERROR** (timeout) |
| execute_tool get_claim_history | 80 ms | retry succeeded |
| chat answer | 150 ms | 3,100 in / 260 out tokens |

From the spans alone: the slowest step was the failed tool call; the run used 5,500 input and 440 output tokens (0.0231 at illustrative prices).''',
    nb=NB + '12-8-otel-genai-traces.ipynb', nb_min=12, nb_title='Trace an agent run with OpenTelemetry',
    nb_text='You will emit GenAI spans for an agent run and read the slowest step and token cost from them. Then add a retrieval span.',
    mistakes=[('Vendor-specific instrumentation only.', 'a re-instrumentation project when vendors change.', 'instrument with OpenTelemetry; export to any backend.'),
              ('Recording full prompts by default.', 'personal or patient data in traces.', 'capture content only where allowed; redact or sample.'),
              ('Treating checkpoints as durable execution.', 'stuck runs after crashes.', 'add a workflow engine or resume jobs for critical flows.')],
    uc=dict(finance=[('Finding a cost spike in traces', 'A bank’s agent costs doubled in a week with no code change.', 'OpenTelemetry traces showed a tool returning larger documents, growing context on every turn; trimming the tool output fixed it.', 'Without token attributes on spans, the cause would have been guesswork.')],
            healthcare=[('Traces without patient data', 'A hospital wanted agent traces for debugging but could not store clinical text in an external tool.', 'Spans record timings, token counts, tool names and error codes, while message content is redacted at the collector.', 'Content capture is often on by default in libraries; check before exporting.')]),
    comparison=ct(['OpenTelemetry GenAI', 'Framework-native tracing', 'Logs only'], [
        ('Portability', ['Any OTLP backend', 'Tied to one vendor', 'Portable but unstructured'], True),
        ('Agent structure', ['Spans for agent, model, tool, retrieval', 'Rich, framework-specific', 'None'], False),
        ('Maturity', ['Development status; widely supported', 'Stable per vendor', 'Mature'], False),
        ('Best for', ['Multi-framework estates', 'Single-framework teams', 'Small scripts'], True)],
        'Instrument with OpenTelemetry, and use a framework’s native tracing where it adds detail.'),
    quiz=[('What does a durable-execution engine add?', ['Faster models', 'Guaranteed completion of long runs after crashes', 'Embeddings', 'Prompts'], 1, 'Checkpoints alone save data, not processes.'),
          ('What is the root span of an agent run called in the GenAI conventions?', ['chat', 'invoke_agent', 'execute_tool', 'embeddings'], 1, 'It wraps the whole run.'),
          ('What status do the GenAI conventions have?', ['Stable', 'Development', 'Withdrawn', 'Proprietary'], 1, 'Pin a version.'),
          ('In the notebook, what was the slowest step?', ['chat plan', 'get_policy', 'The failed get_claim_history call', 'chat answer'], 2, '400 ms with an error.'),
          ('Why instrument with OpenTelemetry?', ['It is required by law', 'To keep the freedom to change backends', 'It is faster', 'It removes tokens'], 1, 'The market is consolidating.')],
    takeaways=['Retrieval, durable execution, gateways, observability, evaluation.', 'Trace with OpenTelemetry GenAI spans.', 'Redact content; pin convention versions.'],
    next='[12.9 Framework Comparison Matrix](./12-9-framework-comparison-matrix.mdx).',
    deeper='durable execution, gateways, the GenAI conventions, the observability market and a reference stack',
    deeper_md='''### Durable execution

Framework checkpoints save state, but a run still lives in one process. Workflow engines (for example Temporal) persist every step and retry or resume the run itself after crashes; in 2026 Temporal shipped integrations for LangGraph (both its Graph and Functional APIs) and for other agent SDKs. Use one when a run must finish (payments, filings) or lasts hours to days.

### Gateways

A **model gateway** routes requests across providers, enforces rate limits and budgets, caches, and logs centrally. An **MCP gateway** authenticates agents, applies policy and logs every tool call. Both are natural places to enforce data rules.

### OpenTelemetry GenAI conventions

The conventions define spans (agent creation and invocation, model calls, tool execution, retrieval), metrics (token usage, latency) and events (messages, optionally with content). In June 2026, with semantic-conventions v1.42.0, the GenAI, provider-specific and MCP conventions moved to a dedicated `semantic-conventions-genai` repository so they could iterate faster; they remain in development status. Backends such as Datadog, Langfuse and Arize Phoenix ingest them, and MCP now propagates trace context in `_meta`.

### The observability market

The market is consolidating: ClickHouse acquired Langfuse in January 2026, and other vendors announced acquisitions during the year. Portable instrumentation protects you from these changes.

### A reference stack

Framework (12.2–12.5) → MCP servers behind a gateway (12.6) → A2A for external agents (12.7) → OpenTelemetry collector with redaction → tracing backend and evaluation platform (18.1) → durable execution for critical flows.

**Sources:** [OpenTelemetry GenAI observability](https://opentelemetry.io/blog/2026/genai-observability/) · [GenAI conventions explained (Dash0)](https://www.dash0.com/knowledge/opentelemetry-genai-semantic-conventions-explained) · [Temporal LangGraph plugin](https://temporal.io/blog/temporal-langgraph-plugin-durable-execution)'''))

write(P + '12-9-framework-comparison-matrix.mdx', dict(
    fm=fm('Framework Comparison Matrix', '12.9 Framework Comparison Matrix', 9, '12.9', ['12.1', '12.2', '12.3', '12.4', '12.5'], ['frameworks', 'comparison', 'selection', 'langgraph', 'crewai', 'microsoft-agent-framework', 'openai-agents-sdk']),
    ch='12.9', deck=D, n=45, level='Advanced', minutes=10, hands=10,
    summary='One dated matrix for Phase 12: LangGraph, CrewAI, Microsoft Agent Framework and the OpenAI Agents SDK compared on control flow, durability, human approval, MCP and A2A support, tracing, licensing and managed options.',
    prereqs=[('12.1 Selection criteria', U + '12-1-framework-landscape-recap-and-selection-criteria'), ('11.7 Frameworks on five dimensions', '/docs/multi-agent-systems/11-7-multi-agent-orchestration-frameworks-compared')],
    objectives=['Read the Phase 12 matrix', 'Filter by hard requirements', 'Combine the matrix with the 12.1 scorecard', 'Keep a dated copy for your decision record'],
    minute=['This chapter puts the four frameworks side by side on the dimensions Phase 12 tested hands-on.',
            'Use it to **filter** (hard requirements such as durability or MCP), then use the **12.1 scorecard** to **rank** what remains.',
            'All four are MIT-licensed and fast-moving: **date** your copy and re-check before deciding.'],
    why="Architecture boards need one page that summarizes the options with evidence. A dated matrix tied to hands-on notebooks is far more defensible than vendor marketing or blog rankings.",
    idea='''### The matrix (December 2026)

| | LangGraph | CrewAI | Microsoft Agent Framework | OpenAI Agents SDK |
| --- | --- | --- | --- | --- |
| **Control flow** | Explicit graph | Crews (roles) + Flows (events) | Workflows (graph) + agents | Agent loop, handoffs, agents-as-tools |
| **Durable state / resume** | Checkpointers per thread | Flow state persistence | Checkpointing and hydration | Sessions; resumable runs |
| **Human approval** | `interrupt` + `Command` | Human-in-the-loop in Flows | Request/response, approvals | Tool approvals |
| **MCP** | Via adapters | Yes | Yes | Yes |
| **A2A** | Via integrations | Yes (optional extra) | Yes | Not built in |
| **Tracing** | LangSmith; OpenTelemetry | Built-in; OpenTelemetry | OpenTelemetry | Built-in tracing |
| **License** | MIT | MIT | MIT | MIT |
| **Managed option** | LangSmith Deployment | CrewAI enterprise platform | Foundry Agent Service | OpenAI API hosted tools |
| **Notebook** | 12.2 | 12.3 | 12.4 | 12.5 |

### How to use it

1. **Filter** on must-haves (for example: durable approvals, MCP, .NET).
2. **Score** the remaining options with the 12.1 weighted scorecard.
3. **Prototype** the top choice on one real process with evaluations (18.1).
4. **Record** the decision with dates and evidence; revisit twice a year.

Step through the method.''',
    flow=fd('From matrix to decision',
            [('m', 'Matrix', 'dated facts', 100, 130, 140, 'data'), ('f', 'Filter', 'must-haves', 280, 130, 130, 'decision'),
             ('s', 'Score', '12.1 weights', 450, 130, 140, 'process'), ('p', 'Prototype', 'one process + evals', 630, 60, 190, 'model'),
             ('r', 'Record', 'review twice a year', 630, 210, 190, 'output')],
            [('m', 'f'), ('f', 's'), ('s', 'p'), ('p', 'r')],
            [('Start from facts', 'The matrix holds dated, tested facts for each framework.', ['m'], []),
             ('Filter', 'Drop options that miss a hard requirement.', ['f'], ['m>f']),
             ('Score', 'Rank the rest with your team’s weights.', ['s'], ['f>s']),
             ('Prove and record', 'Prototype with evaluations, then record and schedule a review.', ['p', 'r'], ['s>p', 'p>r'])], w=820),
    ex_title='filtering the matrix',
    example='''The notebook loads the matrix as a table and filters it.

| Filter | Result |
| --- | --- |
| Control flow is a graph | LangGraph; Microsoft Agent Framework |
| Native MCP support | CrewAI; Microsoft Agent Framework; OpenAI Agents SDK (LangGraph via adapters) |
| A2A built in | Microsoft Agent Framework; CrewAI (optional extra) |

It saves a CSV with a `checked_on` date for your decision record.''',
    nb=NB + '12-9-framework-comparison-matrix.ipynb', nb_min=10, nb_title='The Phase 12 comparison matrix',
    nb_text='You will load, filter and save the matrix with a date. Then add your own framework and requirement.',
    mistakes=[('Treating the matrix as a ranking.', 'choosing the “most features”.', 'filter on must-haves, then score with your weights.'),
              ('Undated copies.', 'decisions on stale facts.', 'record a checked-on date per row.'),
              ('Skipping the prototype.', 'surprises in production.', 'prove the choice on one real process with evaluations.')],
    uc=dict(finance=[('A dated matrix for the architecture board', 'A bank’s board received competing framework proposals with conflicting claims.', 'Teams now submit the dated matrix, their filters, their 12.1 scores and prototype evaluation results.', 'Claims without dates or evidence lead to re-platforming later.')],
            healthcare=[('Must-haves first', 'A health system required durable human approvals and on-premises deployment.', 'Filtering removed options without durable approvals; the remaining two were prototyped on a discharge workflow.', 'Must-haves differ by organization; don’t copy another team’s filters.')]),
    comparison=ct(['Filter (12.9)', 'Score (12.1)', 'Prototype (18.1 evals)'], [
        ('Answers', ['Which options are possible?', 'Which fits our weights best?', 'Does it work on our process?'], True),
        ('Input', ['Hard requirements', 'Weighted dimensions', 'Real data and test cases'], False),
        ('Output', ['A shortlist', 'A ranked shortlist', 'Evidence for the decision'], True)],
        'The three steps compose: filter, score, then prove.'),
    quiz=[('What is the matrix for?', ['Ranking by features', 'Filtering on must-haves before scoring', 'Training models', 'Billing'], 1, 'Then score with 12.1.'),
          ('Which frameworks use graph-based control flow?', ['CrewAI and SDK', 'LangGraph and Microsoft Agent Framework', 'All four', 'None'], 1, 'Workflows in MAF are graphs.'),
          ('What license do all four use?', ['GPL', 'MIT', 'Proprietary', 'Apache only'], 1, 'All MIT.'),
          ('What should every copy carry?', ['A logo', 'A checked-on date', 'A price', 'Nothing'], 1, 'Facts change quickly.'),
          ('What comes after scoring?', ['Deploy everywhere', 'Prototype one process with evaluations', 'Stop', 'Buy all four'], 1, 'Prove it works.')],
    takeaways=['Filter, score, prototype, record.', 'All four are MIT and fast-moving.', 'Date every fact.'],
    next='[18.0 Foundation to Production Ready](../18-capstones-and-contributing/18-0-foundations-to-production-the-complete-journey.mdx).',
    deeper='notes behind each cell of the matrix',
    deeper_md='''### Notes behind the cells

- **LangGraph:** 1.0 in October 2025; checkpointers, interrupts and streaming are core; MCP tools via the LangChain MCP adapters; managed deployment through LangSmith. See 12.2.
- **CrewAI:** frequent 1.x releases through 2026; Flows and Crews presented as the production architecture since early 2026; human-in-the-loop in Flows; A2A support as an optional dependency. See 12.3.
- **Microsoft Agent Framework:** 1.0 on 3 April 2026 for .NET and Python; workflows with checkpointing; middleware; MCP and A2A; hosted agents in Microsoft Foundry. See 12.4.
- **OpenAI Agents SDK:** agents, tools, handoffs, guardrails, sessions and tracing; April 2026 harness and sandbox agents; works with other providers through compatible endpoints; the Assistants API was sunset on 26 August 2026. See 12.5.

### Protocols

MCP 2026-07-28 (12.6) and A2A v1.0 (12.7) are supported to different degrees; check whether support is native, via adapters, or an optional extra, and which protocol revision it implements.

### Keeping it current

Re-check release notes before any decision, and re-run the Phase 12 notebooks against new versions: a failing notebook is an early signal that an API has moved.'''))

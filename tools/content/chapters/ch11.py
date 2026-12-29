import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from mkch import write, fd
D = 'phase-11-multi-agent-systems.html'
P = WORK + '/new/11-multi-agent-systems/'
U = '/docs/multi-agent-systems/'
A = '/docs/agents-foundations/'
AR = '/docs/agentic-architectures/'
F = '/docs/agentic-frameworks-landscape/'
NB = 'notebooks/phase-11/'

write(P + '11-1-why-multi-agent-decomposition-specialization-parallelism.mdx', dict(
    ch='11.1', deck=D, n=4, level='Advanced', minutes=15, hands=15,
    summary='When to split one agent into several: the three justifications (decomposition, specialization, parallelism), what splitting costs (coordination, token multiplication, drift), and a decision procedure to check before building.',
    prereqs=[('8.10 Single-agent blueprint', A + '8-10-single-agent-reference-architecture-blueprint'), ('10.1 Four patterns', AR + '10-1-the-four-core-agentic-design-patterns')],
    objectives=['Name the three reasons to use several agents', 'Explain what splitting costs', 'Run the decision procedure before building', 'Recognize a split along the wrong seam'],
    minute=['Split only for real reasons: the task **decomposes** into separable parts, parts need **specialized** tools or instructions, or **parallel** work saves time that matters.',
            'Splitting costs **coordination**, **many more tokens** (each agent has its own context) and **drift** between agents.',
            'Check the three conditions first; if the parts are tightly coupled, keep one agent.'],
    why="Multi-agent systems are fashionable, and many teams build them where one well-designed agent would be cheaper, faster to approve and easier to debug. Knowing when a split pays, and what it costs, prevents expensive architectures that fail in new ways.",
    idea='''### Three justifications

| Reason | What it means | Example |
| --- | --- | --- |
| **Decomposition** | The task is really several separable tasks | Sanctions, financials and media checks |
| **Specialization** | Parts need different tools, instructions or models | A screener with list-search tools; an analyst with spreadsheets |
| **Parallelism** | Independent parts can run at once | Three checks in 45 s instead of 80 s |

### What splitting costs

- **Coordination**: someone (an orchestrator) must brief, schedule and combine.
- **Token multiplication**: every agent carries its own full context; Anthropic reported its multi-agent research system used about 15 times the tokens of a chat.
- **Drift**: agents with partial context make incompatible assumptions.
- **The wrong seam**: splitting tightly coupled work creates constant hand-offs.

### Decision procedure

Split when the parts are genuinely separable **and** at least one other reason holds **and** the value covers the extra tokens. Otherwise keep one agent.

Step through the decision.''',
    flow=fd('One agent or several?',
            [('t', 'Task', None, 80, 130, 100, 'data'), ('d', 'Separable parts?', None, 250, 130, 160, 'decision'),
             ('s', 'Specialization or parallelism?', None, 500, 60, 230, 'decision'), ('v', 'Worth the tokens?', None, 500, 210, 170, 'decision'),
             ('one', 'Keep one agent', None, 250, 230, 150, 'output'), ('multi', 'Multi-agent', 'orchestrator + specialists', 695, 130, 190, 'model')],
            [('t', 'd'), ('d', 'one', ", label: 'no'"), ('d', 's', ", label: 'yes'"), ('s', 'v', ", label: 'yes'"), ('v', 'multi', ", label: 'yes'"), ('v', 'one', ", dashed: true, label: 'no'")],
            [('Is it really several tasks?', 'Tightly coupled work split across agents needs constant hand-offs.', ['t', 'd', 'one'], ['t>d', 'd>one']),
             ('A second reason', 'Different tools or instructions, or time saved by running parts at once.', ['s'], ['d>s']),
             ('Worth the cost?', 'Each agent brings its own context: many more tokens and more coordination.', ['v'], ['s>v']),
             ('Then split', 'An orchestrator briefs specialists and combines their results.', ['multi'], ['v>multi', 'v>one'])], w=820),
    ex_title='a counterparty review, one agent vs four',
    example='''Three independent parts (sanctions, financials, adverse media) with 12 tools between them. With all tools in one context the stand-in agent gets confused more often (illustrative rates).

| Design | Wall clock | Tokens | All three parts right |
| --- | --- | --- | --- |
| One generalist agent | 80 s | 35,100 | 51.2% |
| Orchestrator + 3 specialists | **45 s** | 41,000 | **79.8%** |

Faster and more accurate, at more tokens. The decision procedure says **split** for this review, **keep one agent** for writing a client email, and **keep one agent** for a tightly coupled code refactor.''',
    nb=NB + '11-1-one-agent-or-several.ipynb', nb_min=15, nb_title='One agent or several?',
    nb_text='You will compare one agent with an orchestrator and three specialists, then run the decision procedure on three tasks. Then make the parts depend on each other.',
    mistakes=[('Splitting coupled work.', 'agents constantly wait for and contradict each other.', 'split only along genuinely separable seams.'),
              ('Ignoring token multiplication.', 'costs several times the single-agent estimate.', 'price every agent’s context before building.'),
              ('Thin briefs to sub-agents.', 'specialists drift and duplicate work.', 'give each a clear objective, format and boundaries (11.4).')],
    uc=dict(finance=[('Parallel checks for counterparty onboarding', 'A single onboarding agent ran sanctions, financial and media checks one after another, with 12 tools in one prompt, and often confused them.', 'An orchestrator now briefs three specialists in parallel and combines their findings into one file for the analyst.', 'The orchestrator’s synthesis is a new single point of failure; its output needs review.')],
            healthcare=[('Keeping a coupled task in one agent', 'A team planned separate agents for medication list, allergies and dosing in discharge summaries.', 'Analysis showed the three are tightly coupled (dosing depends on both), so one agent with a structured checklist was kept.', 'Splitting coupled clinical reasoning risks agents acting on each other’s incomplete views.')]),
    quiz=[('Which three reasons justify several agents?', ['Fashion, cost, speed', 'Decomposition, specialization, parallelism', 'Bigger models, more tools, more prompts', 'Security, privacy, logging'], 1, 'All three should be checked.'),
          ('What is token multiplication?', ['Cheaper tokens', 'Each agent carrying its own full context', 'Compression', 'Caching'], 1, 'Costs rise with each agent.'),
          ('When should you keep one agent?', ['When parts are separable', 'When the work is tightly coupled', 'When speed matters', 'Never'], 1, 'Coupled work splits badly.'),
          ('In the notebook, what was the multi-agent wall clock?', ['80 s', '45 s', '15 s', '120 s'], 1, 'Parts ran in parallel.'),
          ('What does Anthropic report for its multi-agent research system?', ['Fewer tokens', 'About 15 times the tokens of a chat', 'No orchestrator', 'No parallelism'], 1, 'Value must cover the cost.')],
    takeaways=['Split for decomposition plus specialization or parallelism.', 'Expect many more tokens and new failure modes.', 'Keep coupled work in one agent.'],
    next='[11.2 Multi-Agent Topologies](./11-2-multi-agent-topologies-compared.mdx).',
    deeper='each justification, the classical grounding, the costs and the decision procedure in detail'))

write(P + '11-2-multi-agent-topologies-compared.mdx', dict(
    ch='11.2', deck=D, n=9, level='Advanced', minutes=15, hands=12,
    summary='Five ways to wire agents together (hierarchical, pipeline, mesh, debate and voting, blackboard), how their communication links grow, how each fails, and how they combine.',
    prereqs=[('11.1 Why multi-agent', U + '11-1-why-multi-agent-decomposition-specialization-parallelism'), ('10.3 Graph orchestration', AR + '10-3-state-machine-and-graph-based-agent-orchestration')],
    objectives=['Describe five multi-agent topologies', 'Compare how their links grow with more agents', 'Name each topology’s failure mode', 'Combine topologies in one system'],
    minute=['**Hierarchical** (a lead and workers), **pipeline** (stages in order), **mesh** (everyone talks to everyone), **debate and voting** (several attempt the same task), **blackboard** (a shared workspace).',
            'Links grow **linearly** for hierarchy, pipeline and blackboard, and **quadratically** for mesh and peer debate.',
            'Each has a characteristic failure: a single lead, a broken stage, divergence, shared blind spots, or a contended store.'],
    why="The topology decides how many messages fly, where a failure stops everything, and whether extra agents add independent judgment or just repeat one view. Choosing deliberately avoids systems that are expensive to run and impossible to debug.",
    idea='''### Five topologies

| Topology | Shape | Links for N agents | Typical failure |
| --- | --- | --- | --- |
| **Hierarchical** | Star: lead + workers | N − 1 | The lead’s synthesis |
| **Pipeline** | Chain of stages | N − 1 | A broken stage halts everything after it |
| **Mesh** | Everyone to everyone | N(N − 1)/2 | No guarantee agents converge |
| **Debate / voting** | Several attempt the same task | Up to N(N − 1)/2 per round | Shared blind spots |
| **Blackboard** | Shared workspace | N | Conflicting writes (11.6) |

### Different jobs

Hierarchy, pipeline and blackboard **divide** work. Debate and voting **repeat** it to get independent judgments, which only helps when the agents genuinely differ.

### Combining them

Real systems nest: a hierarchy whose workers are pipelines, or a lead that sends one hard question to a debate panel.

Step through the shapes.''',
    flow=fd('Five ways to wire agents',
            [('h', 'Hierarchical', 'lead + workers', 110, 50, 170, 'model'), ('p', 'Pipeline', 'stage by stage', 110, 210, 160, 'process'),
             ('m', 'Mesh', 'all to all', 400, 50, 140, 'data'), ('d', 'Debate / vote', 'same task, many', 400, 210, 170, 'risk'),
             ('b', 'Blackboard', 'shared workspace', 680, 130, 170, 'data')],
            [('h', 'm', ", dashed: true"), ('p', 'd', ", dashed: true"), ('m', 'b', ", dashed: true"), ('d', 'b', ", dashed: true")],
            [('Divide with a lead or stages', 'Hierarchies and pipelines grow linearly; a lead or a broken stage can stop everything.', ['h', 'p'], []),
             ('Mesh grows fast', 'Every pair can talk: links grow quadratically and agents may diverge.', ['m'], []),
             ('Debate repeats the task', 'Several agents answer the same question; helps only if their errors are independent.', ['d'], []),
             ('Blackboard shares state', 'Agents read and write a shared workspace; concurrent writes need care (11.6).', ['b'], [])]),
    ex_title='links, pipelines and votes',
    example='''**Links.** With 10 agents: hierarchy 9, pipeline 9, blackboard 10, mesh **45**. With 20 agents, mesh needs **190**.

**Pipelines compound errors.** Stages that are each 95% reliable give 90.0% end to end with 2 stages, 80.8% with 4 and 66.1% with 8.

**Voting needs independence.** Five agents, each 70% right:

| Voters | Majority right |
| --- | --- |
| One agent | 70.0% |
| Five, independent errors | **83.9%** |
| Five, 80% shared view (same model and prompt) | 71.1% |''',
    nb=NB + '11-2-topologies.ipynb', nb_min=12, nb_title='Five topologies, counted and tested',
    nb_text='You will count links as agents grow, watch pipeline errors compound and compare voting with independent and shared errors. Then diversify the voters.',
    mistakes=[('Mesh by default.', 'message volume explodes and agents diverge.', 'prefer a hierarchy unless peers truly need to talk.'),
              ('Voting with identical agents.', 'confident agreement, no extra accuracy.', 'vary models, prompts or evidence.'),
              ('Long pipelines without checks.', 'early errors silently poison later stages.', 'validate between stages.')],
    uc=dict(finance=[('A pipeline for regulatory reporting', 'A reporting system passed data through extract, map, validate and draft stages with no checks in between.', 'Each stage now validates its input; a failed check stops the pipeline and alerts the owner instead of drafting from bad data.', 'Errors early in a reporting pipeline produce confident but wrong filings.')],
            healthcare=[('A diverse panel for coding review', 'A three-agent voting panel for clinical coding used one model and one prompt, and agreed even when wrong.', 'Panel members now use different prompts and evidence views; disagreements go to a coder.', 'Unanimous agreement from identical agents looks like confidence but adds no independent check.')]),
    quiz=[('Which topology’s links grow quadratically?', ['Hierarchical', 'Pipeline', 'Mesh', 'Blackboard'], 2, 'N(N − 1)/2.'),
          ('What is the pipeline’s typical failure?', ['Too many links', 'A broken stage halts everything after it', 'Shared blind spots', 'No shared state'], 1, 'Errors propagate downstream.'),
          ('When does voting help?', ['Always', 'When agents’ errors are independent', 'With identical agents', 'Never'], 1, 'Shared errors are repeated, not cancelled.'),
          ('In the notebook, 5 independent 70% voters reached about…', ['70%', '84%', '99%', '50%'], 1, '83.9% by majority.'),
          ('Which topologies divide work rather than repeat it?', ['Debate and voting', 'Hierarchy, pipeline and blackboard', 'Only mesh', 'None'], 1, 'Debate repeats the task.')],
    takeaways=['Five shapes, five failure modes.', 'Mesh links grow quadratically.', 'Voting needs independent agents.'],
    next='[11.3 Agent Communication and Message Passing](./11-3-agent-communication-protocols-and-message-passing.mdx).',
    deeper='communication complexity and each topology with named examples'))

write(P + '11-3-agent-communication-protocols-and-message-passing.mdx', dict(
    ch='11.3', deck=D, n=14, level='Advanced', minutes=15, hands=12,
    summary='What agents actually send each other: structured versus natural-language payloads, synchronous versus asynchronous timing, message envelopes (correlation IDs, deadlines, idempotency keys), MCP and A2A one level deeper, and common failures.',
    prereqs=[('11.2 Topologies', U + '11-2-multi-agent-topologies-compared'), ('9.4 MCP and A2A', F + '9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page')],
    objectives=['Choose structured or natural-language payloads', 'Choose synchronous or asynchronous timing', 'Design a message envelope', 'Avoid common message-design failures'],
    minute=['Two independent choices: **payload** (a structured form or prose) and **timing** (wait for the reply, or carry on and collect it later).',
            'Structured payloads are reliably machine-readable; prose carries nuance. Many systems use a schema with a free-text notes field.',
            'Every message needs an **envelope**: who, to whom, a correlation ID, a deadline and an idempotency key.'],
    why="Many multi-agent failures are not reasoning errors but message errors: a field misread from prose, a reply matched to the wrong request, a duplicate delivery that triggers an action twice. These are cheap to prevent and expensive to debug in production.",
    idea='''### Payload: form or prose?

| | Structured (schema) | Natural language |
| --- | --- | --- |
| Machine-readable | Reliably | Must be interpreted |
| Nuance | Limited | High |
| Validation | Automatic | Hard |
| Common choice | Decisions, IDs, amounts | Explanations, context |

### Timing: wait or carry on?

**Synchronous**: the sender waits for the reply; simple, but slow when many replies are needed. **Asynchronous**: send now, collect replies later; faster, but needs correlation IDs, deadlines and handling of late or missing replies.

### The envelope

`id`, `correlation_id` (which task it belongs to), `sender`, `recipient`, `sent_at`, `deadline`, `idempotency_key` (so a duplicate is ignored), `schema_version`, then the body.

### MCP and A2A

A2A tasks are asynchronous by design (status updates, artifacts); MCP tool calls are request-response. Reuse them rather than inventing a protocol.

Step through one hand-off.''',
    flow=fd('One hand-off between agents',
            [('s', 'Screening agent', None, 100, 130, 160, 'model'), ('e', 'Envelope', 'IDs, deadline, key', 300, 130, 170, 'data'),
             ('q', 'Queue', 'may deliver twice', 500, 130, 160, 'process'), ('dd', 'Dedupe', 'idempotency key', 680, 60, 160, 'decision'),
             ('d', 'Decision agent', 'reads schema', 680, 210, 170, 'model')],
            [('s', 'e'), ('e', 'q'), ('q', 'dd'), ('dd', 'd', ", label: 'first time'")],
            [('A structured result', 'The screener sends fields (party, list, score) plus a notes field.', ['s'], []),
             ('Wrapped in an envelope', 'Correlation ID, deadline and idempotency key travel with it.', ['e'], ['s>e']),
             ('Delivered, sometimes twice', 'Queues can redeliver; asynchronous replies arrive out of order.', ['q'], ['e>q']),
             ('Deduplicated and read', 'The receiver drops repeats by key and reads the schema directly.', ['dd', 'd'], ['q>dd', 'dd>d'])], w=820),
    ex_title='payloads, timing and a duplicate',
    example='''**Payloads.** Over 1,000 hand-offs (illustrative rates), the reader misread **55** prose payloads and **3** schema payloads.

**Timing.** Five sub-tasks taking 2, 9, 4, 3 and 6 seconds: **24 s** one after another, **9 s** asynchronously.

**Duplicates.** The queue delivered a "flag" message twice; the receiver dropped the second by its idempotency key `case-7781:flag`, so the case was flagged once.''',
    nb=NB + '11-3-messages-and-envelopes.ipynb', nb_min=12, nb_title='Payloads, timing and envelopes',
    nb_text='You will compare payload styles, timing styles and drop a duplicate delivery with an envelope. Then add a schema version.',
    mistakes=[('Prose for decisions.', 'amounts and IDs misread between agents.', 'use a schema for anything a program acts on.'),
              ('Asynchronous without correlation IDs.', 'replies matched to the wrong request.', 'carry a correlation ID on every message.'),
              ('No idempotency key.', 'a redelivered message acts twice.', 'dedupe by key before acting.')],
    uc=dict(finance=[('A duplicated freeze instruction', 'A queue redelivered a card-freeze message after a timeout, and the account was frozen and unfrozen out of order.', 'Messages now carry idempotency keys and sequence numbers; the receiver ignores duplicates and out-of-order updates.', 'Duplicate or reordered actions on accounts cause customer harm and complaints.')],
            healthcare=[('Structured lab results between agents', 'A results agent passed lab values to a triage agent as prose, which occasionally misread units.', 'Results now pass as a schema with value, unit and reference range, plus a notes field.', 'Unit errors in clinical values can change triage decisions.')]),
    quiz=[('What are the two independent message choices?', ['Model and prompt', 'Payload format and timing', 'Cost and speed', 'Sender and recipient'], 1, 'Both are separate from topology.'),
          ('When is a structured payload best?', ['For nuance', 'For anything a program acts on', 'Never', 'Only for humans'], 1, 'Validated and machine-readable.'),
          ('What does an idempotency key prevent?', ['Slow replies', 'Acting twice on a duplicate delivery', 'Large messages', 'Encryption'], 1, 'Dedupe before acting.'),
          ('In the notebook, how long did the asynchronous version take?', ['24 s', '9 s', '2 s', '30 s'], 1, 'The longest sub-task.'),
          ('What does a correlation ID do?', ['Encrypts', 'Links a reply to its request or task', 'Sets a deadline', 'Chooses a model'], 1, 'Essential for async.')],
    takeaways=['Schema for actions; notes for nuance.', 'Async needs correlation IDs and deadlines.', 'Idempotency keys stop double actions.'],
    next='[11.4 Role Design for Sub-Agents](./11-4-role-design-and-prompt-specialization-for-sub-agents.mdx).',
    deeper='payload trade-offs, timing, envelope design, MCP and A2A, and four failure modes'))

write(P + '11-4-role-design-and-prompt-specialization-for-sub-agents.mdx', dict(
    ch='11.4', deck=D, n=19, level='Advanced', minutes=15, hands=12,
    summary='Designing sub-agent roles: the system prompt as the role, its four parts (scope, tools, output format, boundaries), what personas do and don’t achieve, role drift and scope creep, the orchestrator’s different prompt, and scaling effort.',
    prereqs=[('11.3 Communication', U + '11-3-agent-communication-protocols-and-message-passing'), ('5.5 System prompts', '/docs/prompt-engineering/5-5-system-prompts-guardrails-prompt-injection-defense')],
    objectives=['Write a role prompt with four parts', 'Explain what personas do and don’t improve', 'Prevent role drift and scope creep', 'Write an orchestrator prompt that scales effort'],
    minute=['A role is its **system prompt**: **scope**, **tools**, **output format** and **boundaries** ("not mine: hand back").',
            'Personas ("you are an expert…") help little on their own; **explicit scope and tools** do the real work.',
            'The **orchestrator** writes briefs, checks every item came back owned and decides how many sub-agents a task deserves.'],
    why="Most multi-agent failures trace back to vague roles: two agents doing the same work, nobody doing some of it, or an agent drifting into decisions it should not make. Clear roles are cheap to write and are what an auditor reads to understand who did what.",
    idea='''### Four parts of a role

| Part | Example: Sanctions Screener |
| --- | --- |
| **Scope** | Screen named parties against sanctions lists |
| **Tools** | sanctions_search only |
| **Output format** | JSON: party, list, match_score, evidence |
| **Boundaries** | Not mine: adverse media, credit risk, final decisions |

### Personas, honestly

Research on role-play prompts shows mixed results: a persona alone rarely makes a model more accurate. Scope, tools and format make roles work.

### Drift and scope creep

Without boundaries, agents expand into neighbors’ work, or make decisions above their authority. Name what is **not** theirs and where to hand it.

### The orchestrator’s prompt

It writes briefs (objective, format, boundaries, sources), assigns every item to exactly one owner, checks nothing was dropped, and **scales effort**: one sub-agent for a simple question, several for a broad one. Anthropic’s research system embeds such scaling rules in its lead agent’s prompt.

Step through one role.''',
    flow=fd('From a role to a checked result',
            [('o', 'Orchestrator', 'brief + owner', 100, 130, 160, 'model'), ('r', 'Role prompt', 'scope, tools, format, limits', 330, 130, 220, 'data'),
             ('w', 'Sub-agent', None, 540, 60, 130, 'model'), ('h', 'Hand back', '“not mine”', 540, 210, 140, 'risk'),
             ('c', 'Check coverage', 'every item owned', 730, 130, 170, 'decision')],
            [('o', 'r'), ('r', 'w'), ('w', 'c'), ('w', 'h', ", label: 'out of scope'"), ('h', 'c'), ('c', 'o', ", dashed: true, label: 'gaps'")],
            [('A brief and an owner', 'The orchestrator assigns each item to exactly one role.', ['o'], []),
             ('A four-part role', 'Scope, tools, output format and explicit boundaries.', ['r', 'w'], ['o>r', 'r>w']),
             ('Out of scope goes back', 'The sub-agent hands back what is not its job instead of guessing.', ['h'], ['w>h']),
             ('Check coverage', 'The orchestrator confirms every item came back owned and re-assigns gaps.', ['c'], ['w>c', 'h>c', 'c>o'])], w=830),
    ex_title='300 work items, vague vs explicit roles',
    example='''Three sub-agents (Screener, Analyst, Media) receive 300 due-diligence items across six topics. Each agent occasionally misses an item.

| Roles | Duplicated items | Dropped items |
| --- | --- | --- |
| Vague ("screen for risks") | 99 | 19 |
| Explicit scope and boundaries | **0** | 32 |

Explicit roles end duplication. Drops remain, which is why the **orchestrator must check coverage**, not just collect replies.''',
    nb=NB + '11-4-role-design.ipynb', nb_min=12, nb_title='Write roles that don’t overlap',
    nb_text='You will build a four-part role prompt and route 300 items with vague and explicit roles. Then add a narrow fourth role.',
    mistakes=[('Persona instead of scope.', 'a confident “expert” doing the wrong job.', 'specify scope, tools, format and boundaries.'),
              ('No “not mine” list.', 'scope creep and decisions above authority.', 'name what to hand back.'),
              ('Collecting without checking.', 'dropped items go unnoticed.', 'have the orchestrator verify coverage.')],
    uc=dict(finance=[('Ending duplicate screening', 'Two sub-agents both screened PEP status, sometimes with different results, and both findings reached the analyst.', 'Roles were rewritten with explicit scopes; PEP belongs to the Screener only, and the Media agent hands PEP mentions back.', 'Duplicate, conflicting findings waste analyst time and undermine trust in the system.')],
            healthcare=[('A boundary against clinical decisions', 'A scheduling sub-agent began suggesting changes to treatment plans when patients mentioned symptoms.', 'Its role now lists clinical advice as “not mine: hand back to the nurse line”, and its tools cannot read treatment plans.', 'Scope creep into clinical advice creates safety and liability risks.')]),
    quiz=[('What are the four parts of a role prompt?', ['Name, age, tone, style', 'Scope, tools, output format, boundaries', 'Model, temperature, top-p, seed', 'Goal, reward, policy, value'], 1, 'Boundaries prevent creep.'),
          ('What does research say about personas alone?', ['They always help', 'They rarely improve accuracy on their own', 'They are required', 'They reduce cost'], 1, 'Scope and tools matter more.'),
          ('What is a “not mine” list for?', ['Decoration', 'Telling the agent what to hand back', 'Logging', 'Billing'], 1, 'Prevents drift.'),
          ('In the notebook, what did explicit roles eliminate?', ['Drops', 'Duplicates', 'Tools', 'Messages'], 1, 'From 99 to 0.'),
          ('What must the orchestrator check?', ['Font size', 'That every item came back owned', 'Model weights', 'Nothing'], 1, 'Coverage, not just collection.')],
    takeaways=['Roles: scope, tools, format, boundaries.', 'Personas alone add little.', 'Orchestrators check coverage and scale effort.'],
    next='[11.5 Coordination, Consensus and Conflict Resolution](./11-5-coordination-consensus-and-conflict-resolution-among-agents.mdx).',
    deeper='role anatomy, specialization techniques, persona evidence, drift, orchestrator prompts and effort scaling'))

write(P + '11-5-coordination-consensus-and-conflict-resolution-among-agents.mdx', dict(
    ch='11.5', deck=D, n=24, level='Advanced', minutes=15, hands=15,
    summary='Keeping several agents from colliding and resolving their disagreements: locks, leases and turn-taking; voting, quorums and weights; debate and judges; why agreement is not correctness; and escalation rules for splits.',
    prereqs=[('11.2 Topologies', U + '11-2-multi-agent-topologies-compared'), ('10.6 Human in the loop', AR + '10-6-human-in-the-loop-patterns')],
    objectives=['Use locks and leases to coordinate work', 'Choose a voting rule and quorum', 'Use debate and judges, and know their limits', 'Escalate genuine disagreement'],
    minute=['**Coordination** stops collisions: a **lease** says who owns a case until it expires; turn-taking says who speaks next.',
            '**Consensus** combines judgments: majority vote, weighted vote, quorum, or a debate settled by a **judge**.',
            '**Agreement is not correctness**: agents that share a blind spot agree confidently and wrongly. Split or low-confidence cases go to a person.'],
    why="Two agents processing the same case, or three reviewers outvoting the truth, are new failure modes that single agents never had. Clear coordination and resolution rules make multi-agent decisions defensible to reviewers and regulators.",
    idea='''### Coordination: who acts

| Mechanism | What it does |
| --- | --- |
| **Lock** | Only one agent may act on a resource at a time |
| **Lease** | A lock that expires, so a crashed agent doesn’t block forever |
| **Leader election** | One agent is chosen to coordinate |
| **Turn-taking** | A selector decides who speaks next (round-robin, by expertise) |

### Consensus: what the group decides

- **Majority**, **weighted** (more weight to stronger agents) or **quorum** (minimum number who must agree).
- **Debate and revise**: agents see each other’s answers and revise; a **judge** agent decides.

### Agreement is not correctness

Identical agents share blind spots, so unanimous answers can be confidently wrong. Use diverse models, prompts or evidence, and sample unanimous decisions for review.

### Resolving conflict

Unanimous → accept. Split with a confident judge → judge decides. Otherwise → **escalate** to a person, with each side’s reasoning.

Step through one adjudication.''',
    flow=fd('Coordinate, vote, resolve',
            [('l', 'Lease the case', 'one owner', 100, 130, 150, 'process'), ('v', 'Three reviewers', 'independent views', 300, 130, 170, 'model'),
             ('u', 'Unanimous?', None, 500, 130, 120, 'decision'), ('j', 'Judge', 'confident?', 660, 60, 120, 'model'),
             ('a', 'Accept', None, 660, 210, 100, 'output'), ('e', 'Escalate', 'to analyst', 790, 130, 130, 'risk')],
            [('l', 'v'), ('v', 'u'), ('u', 'a', ", label: 'yes'"), ('u', 'j', ", label: 'split'"), ('j', 'a', ", label: 'yes'"), ('j', 'e', ", label: 'no'")],
            [('One owner', 'A lease ensures only one team works the case at a time.', ['l'], []),
             ('Independent judgments', 'Diverse reviewers decide separately.', ['v'], ['l>v']),
             ('Unanimous or split', 'Unanimous answers are accepted (with sampling for review).', ['u', 'a'], ['v>u', 'u>a']),
             ('Judge, then a person', 'A confident judge settles splits; otherwise a person decides.', ['j', 'e'], ['u>j', 'j>a', 'j>e'])], w=860),
    ex_title='adverse-media reviewers, diverse vs identical',
    example='''A lease stopped agent B claiming case C-1 while agent A held it, and let B take it after A’s lease expired.

Three reviewers decided whether 1,000 articles were about the client; 15% of cases are hard.

| Reviewers | Majority accuracy | Unanimous but wrong |
| --- | --- | --- |
| Diverse (independent views) | **92.2%** | 4 |
| Same model, same prompt | 77.6% | **134** |

Split votes went to a judge when it was confident, and to an analyst otherwise.''',
    nb=NB + '11-5-voting-judges-leases.ipynb', nb_min=15, nb_title='Votes, judges and leases',
    nb_text='You will use leases to claim work, compare diverse and identical reviewers, and resolve splits with a judge and escalation. Then shorten the lease.',
    mistakes=[('Locks without expiry.', 'a crashed agent blocks a case forever.', 'use leases with a sensible time-to-live.'),
              ('Trusting unanimity.', 'confidently wrong decisions pass unchecked.', 'diversify agents and sample unanimous cases.'),
              ('A judge for everything.', 'one model’s blind spot decides all splits.', 'escalate low-confidence splits to people.')],
    uc=dict(finance=[('Adverse-media adjudication with escalation', 'Three identical screening agents agreed on most articles, including several wrong “no match” calls about a sanctioned person’s relative.', 'Reviewers now use different prompts and sources; splits go to a judge, and low-confidence splits to an analyst; 10% of unanimous calls are sampled.', 'Shared blind spots in screening can let sanctioned parties through.')],
            healthcare=[('Leases on shared work queues', 'Two coding agents occasionally coded the same encounter, producing conflicting claims.', 'Each encounter is leased to one agent for 10 minutes; expired leases return to the queue.', 'Conflicting claims trigger payer audits and delays.')]),
    quiz=[('What does a lease add to a lock?', ['Speed', 'Expiry, so a crashed agent doesn’t block forever', 'Encryption', 'Voting'], 1, 'Time-limited ownership.'),
          ('Why can unanimous agents be wrong?', ['They are slow', 'They share blind spots', 'They vote randomly', 'They can’t be'], 1, 'Agreement is not correctness.'),
          ('When should a split go to a person?', ['Never', 'When the judge is not confident', 'Always', 'Only on weekends'], 1, 'Escalate genuine uncertainty.'),
          ('In the notebook, how many unanimous-but-wrong decisions did identical reviewers make?', ['4', '134', '0', '1000'], 1, 'Versus 4 for diverse reviewers.'),
          ('What is a quorum?', ['A judge', 'The minimum number who must agree', 'A lock', 'A message'], 1, 'Sets the bar for a decision.')],
    takeaways=['Leases coordinate who acts.', 'Diverse agents make votes meaningful.', 'Escalate uncertain splits to people.'],
    next='[11.6 Shared Memory and State](./11-6-shared-memory-and-state-management-across-agents.mdx).',
    deeper='coordination mechanisms, voting, debate and judges, and conflict resolution'))

write(P + '11-6-shared-memory-and-state-management-across-agents.mdx', dict(
    ch='11.6', deck=D, n=29, level='Advanced', minutes=15, hands=12,
    summary='When agents share state: the lost-update problem, pessimistic locks, optimistic version checks, merge functions and reducers, when stale reads are fine, and how working memory, shared state and long-term memory differ.',
    prereqs=[('11.5 Coordination', U + '11-5-coordination-consensus-and-conflict-resolution-among-agents'), ('8.5 Memory systems', A + '8-5-memory-systems-for-agents-compared')],
    objectives=['Explain the lost-update problem', 'Compare locks, optimistic checks and reducers', 'Decide when stale reads are acceptable', 'Separate working memory, shared state and long-term memory'],
    minute=['When two agents **read, think and write** the same value, one update is silently lost. This is the **default**, not an edge case.',
            'Fixes: a **lock** (wait your turn), an **optimistic check** (write only if unchanged, else retry) or a **reducer** (send changes; one function merges them).',
            'Stale reads are fine for dashboards, not for balances or capacity.'],
    why="Agents that share a ledger, a case file or a capacity counter will overwrite each other without warning. In finance and healthcare a lost update is a wrong balance, a double-booked slot or a missing note: silent, and found only in reconciliation.",
    idea='''### Shared state vs messages

A **message** is sent once to a recipient (11.3). **Shared state** sits in one place that many agents read and write. Messages can arrive twice; shared state can be overwritten.

### Three ways to prevent lost updates

| Approach | How | Trade-off |
| --- | --- | --- |
| **Pessimistic lock** | Take a lock before reading and writing | Agents wait; simple and safe |
| **Optimistic check** | Write only if the version hasn’t changed; else retry | No waiting; retries under contention |
| **Reducer / merge** | Agents send changes; a function combines them | No conflicts for mergeable data (counts, lists) |

LangGraph’s state uses per-key **reducers** (for example, appending messages) for exactly this reason.

### Read consistency

A **stale snapshot** is fine when decisions don’t depend on the latest value (reports). For balances, limits and capacity, read the latest value under the same lock or version check.

### Memory scopes

**Working memory** (one agent’s context), **shared state** (the team’s current task), **long-term memory** (kept across tasks, 8.5). Decide which data belongs in which.

Step through two agents updating one counter.''',
    flow=fd('Two agents, one counter',
            [('a', 'Agent A', 'reads 10', 100, 60, 130, 'model'), ('b', 'Agent B', 'reads 10', 100, 210, 130, 'model'),
             ('s', 'Shared value', '10', 330, 130, 140, 'data'), ('lost', 'Both write 11', 'one update lost', 540, 60, 170, 'risk'),
             ('fix', 'Lock, version check or reducer', 'result 12', 560, 210, 230, 'process')],
            [('a', 's'), ('b', 's'), ('s', 'lost', ", label: 'naive'"), ('s', 'fix', ", label: 'safe'")],
            [('Both read', 'Agents A and B read the same value, 10.', ['a', 'b', 's'], ['a>s', 'b>s']),
             ('Both write', 'Each writes its own result, 11; one update disappears silently.', ['lost'], ['s>lost']),
             ('Coordinate the write', 'A lock, an optimistic version check or a reducer makes the result 12.', ['fix'], ['s>fix'])], w=820),
    ex_title='eight agents, one capacity counter',
    example='''Eight agents each add 1 to a shared counter 50 times (400 updates) with a short pause between reading and writing.

| Approach | Final value | Notes |
| --- | --- | --- |
| Naive read-think-write | **50** in our run | 350 updates lost |
| Lock | 400 | Agents wait for each other |
| Optimistic version check | 400 | Faster here; about 1,400 retries |
| Reducer (append changes, then sum) | 400 | No conflicts at all |

Thread timing varies, so your naive result will differ, but it will almost never be 400.''',
    nb=NB + '11-6-lost-updates.ipynb', nb_min=12, nb_title='Lost updates, and three ways to prevent them',
    nb_text='You will lose updates with concurrent agents and fix them with a lock, a version check and a reducer. Then decide which of your shared fields need which.',
    mistakes=[('Read-think-write on shared values.', 'silent lost updates.', 'lock, version-check or use a reducer.'),
              ('Optimistic checks under heavy contention.', 'endless retries.', 'switch to a lock or a reducer.'),
              ('Stale reads for balances.', 'decisions on outdated numbers.', 'read the latest value under the same control as the write.')],
    uc=dict(finance=[('A double-booked credit limit', 'Two lending agents each approved a draw against the same remaining limit at the same moment, exceeding it.', 'Limit checks and draws now happen in one transaction with a version check; the losing agent re-reads and re-decides.', 'Lost updates on limits are direct credit-risk breaches.')],
            healthcare=[('Appending notes without overwriting', 'Agents updating a shared care-plan summary overwrote each other’s notes.', 'Notes became append-only entries merged by a reducer; the summary is regenerated from all entries.', 'A silently overwritten clinical note can remove important information.')]),
    quiz=[('What is a lost update?', ['A slow write', 'One agent’s write silently overwriting another’s', 'A deleted file', 'A cache miss'], 1, 'Read, think, write.'),
          ('How does an optimistic check work?', ['Always wait', 'Write only if the version hasn’t changed; else retry', 'Never write', 'Write twice'], 1, 'No waiting, but retries.'),
          ('What does a reducer do?', ['Deletes state', 'Merges changes sent by agents', 'Locks the store', 'Reduces cost'], 1, 'No conflicts for mergeable data.'),
          ('In the notebook, how many naive updates survived out of 400?', ['400', 'About 50', '0', '800'], 1, 'Most were lost.'),
          ('When is a stale read fine?', ['For balances', 'For a reporting dashboard', 'For limits', 'Never'], 1, 'When decisions don’t depend on the latest value.')],
    takeaways=['Lost updates are the default.', 'Lock, version-check or reduce.', 'Fresh reads for money and capacity.'],
    next='[11.7 Multi-Agent Frameworks Compared](./11-7-multi-agent-orchestration-frameworks-compared.mdx).',
    deeper='shared state, concurrency control, reducers, lost updates, read consistency and memory scope'))

write(P + '11-7-multi-agent-orchestration-frameworks-compared.mdx', dict(
    ch='11.7', deck=D, n=34, level='Advanced', minutes=12, hands=10,
    summary='How LangGraph, CrewAI, Microsoft Agent Framework and the OpenAI Agents SDK handle the five multi-agent dimensions from this phase: topology, communication, roles, consensus and shared state. What each ships and the gaps they share.',
    prereqs=[('9.2 Orchestration frameworks', F + '9-2-orchestration-frameworks-at-a-glance'), ('11.6 Shared state', U + '11-6-shared-memory-and-state-management-across-agents')],
    objectives=['Compare four frameworks on five dimensions', 'Identify each framework’s strongest dimension', 'Name the gap all four share', 'Plan what you will build yourself'],
    minute=['**LangGraph**: any topology as a graph, structured shared state with **reducers**.',
            '**CrewAI**: explicit **role/goal/backstory** roles, sequential and hierarchical processes. **Agent Framework**: named patterns (group chat, handoff, Magentic). **Agents SDK**: handoffs and agents-as-tools.',
            'None ships a **voting or quorum** primitive, and three of four leave **concurrent writes** to you.'],
    why="Framework choice decides which multi-agent problems are solved for you and which you must build. Knowing the gaps in advance prevents discovering, in production, that consensus or concurrency was never handled.",
    idea='''### Five dimensions, four frameworks

| | LangGraph | CrewAI | Microsoft Agent Framework | OpenAI Agents SDK |
| --- | --- | --- | --- | --- |
| **Topology** | General graph, any shape | Sequential, hierarchical | Group chat, handoff, Magentic | Handoffs, agents-as-tools |
| **Communication** | Structured shared state | Task outputs as context | Conversation broadcast | Conversation + typed handoff input |
| **Roles** | Implicit | **Explicit role/goal/backstory** | Implicit | Implicit |
| **Consensus** | Supervisor routing | Manager reviews | Speaker selection | Guardrails (not consensus) |
| **Shared state** | **Per-key reducers** | Memory scopes | Broadcast and resync | Shared context object |

### No framework wins everywhere

Pick by the dimension that matters most to your system, then plan to build the rest: voting and escalation (11.5) and concurrency control (11.6) are usually yours.

### A caution

Frameworks change quickly; check current documentation before deciding. Phase 12 goes into implementation.

Step through the comparison.''',
    flow=fd('Five dimensions, four frameworks',
            [('t', 'Topology', None, 100, 40, 130, 'process'), ('c', 'Communication', None, 100, 105, 150, 'process'),
             ('r', 'Roles', None, 100, 170, 110, 'data'), ('k', 'Consensus', None, 100, 235, 130, 'risk'),
             ('fw', 'Framework', 'ships some', 400, 130, 150, 'model'), ('you', 'You build', 'the rest', 680, 130, 150, 'decision'),
             ('s', 'Shared state', None, 400, 235, 140, 'data')],
            [('t', 'fw'), ('c', 'fw'), ('r', 'fw'), ('k', 'you', ", dashed: true"), ('s', 'you', ", dashed: true"), ('fw', 'you')],
            [('Five questions', 'Topology, communication, roles, consensus and shared state.', ['t', 'c', 'r', 'k', 's'], []),
             ('What a framework ships', 'Each covers some dimensions well: graphs, roles or named patterns.', ['fw'], ['t>fw', 'c>fw', 'r>fw']),
             ('What you build', 'Voting and escalation, and usually concurrency control, remain yours.', ['you'], ['k>you', 's>you', 'fw>you'])], w=820),
    ex_title='filtering the comparison',
    example='''The notebook loads the five-by-four table and filters it.

- **Built-in answer to lost updates:** LangGraph only (per-key reducers).
- **Explicit role schema:** CrewAI only (role, goal, backstory).
- **Voting or quorum primitive:** **none** of the four.

So whichever framework you pick, plan to implement the adjudication pattern from 11.5, and, outside LangGraph, the concurrency control from 11.6.''',
    nb=NB + '11-7-frameworks-five-dimensions.ipynb', nb_min=10, nb_title='Four frameworks on five dimensions',
    nb_text='You will load and filter the five-dimension comparison and find the shared gap. Then score each framework on your top requirement.',
    mistakes=[('Assuming a framework handles consensus.', 'split decisions with no defined resolution.', 'build voting, judges and escalation yourself.'),
              ('Ignoring concurrency.', 'lost updates in shared state.', 'use reducers or add locks and version checks.'),
              ('Choosing on one feature.', 'gaps discovered in production.', 'score all five dimensions against your needs.')],
    uc=dict(finance=[('Choosing for shared-state safety', 'A treasury team needed several agents updating one cash-position record.', 'They chose a framework with built-in reducers for the shared record and built their own approval escalation for large movements.', 'Frameworks without concurrency control leave lost-update risk to the team.')],
            healthcare=[('Explicit roles for an auditable care-coordination crew', 'A care-coordination pilot needed roles that auditors could read and approve.', 'An explicit role schema (role, goal, backstory plus scope and tools) became the approved description of each agent.', 'Roles hidden in code are hard for governance teams to review.')]),
    quiz=[('Which framework ships per-key reducers?', ['CrewAI', 'LangGraph', 'OpenAI Agents SDK', 'None'], 1, 'For shared state.'),
          ('Which has an explicit role schema?', ['LangGraph', 'CrewAI', 'Agent Framework', 'Agents SDK'], 1, 'Role, goal, backstory.'),
          ('How many of the four ship a voting primitive?', ['All four', 'Two', 'One', 'None'], 3, 'Consensus is yours to build.'),
          ('What does the OpenAI Agents SDK use for delegation?', ['Graphs', 'Handoffs and agents-as-tools', 'Crews', 'Blackboards'], 1, 'Its core primitive.'),
          ('What should you do before choosing?', ['Pick the most popular', 'Score all five dimensions and check current docs', 'Ignore gaps', 'Build everything'], 1, 'Frameworks change.')],
    takeaways=['Each framework is strong on different dimensions.', 'Consensus is always yours to build.', 'Check concurrency handling before sharing state.'],
    next='[11.8 Multi-Agent Reference Blueprints](./11-8-multi-agent-reference-architecture-blueprints.mdx).',
    deeper='each framework on each dimension, with sources'))

write(P + '11-8-multi-agent-reference-architecture-blueprints.mdx', dict(
    ch='11.8', deck=D, n=39, level='Advanced', minutes=15, hands=15,
    summary='Three multi-agent blueprints that combine this phase’s choices: a hierarchical regulatory-filing compiler with a synchronous join, an adverse-media adjudicator using debate and a judge, and a case-capacity ledger handling shared-state contention.',
    prereqs=[('11.1 to 11.7', U + '11-1-why-multi-agent-decomposition-specialization-parallelism'), ('10.10 Reference agents', AR + '10-10-reference-architectures-rag-tool-using-and-autonomous-research-agents')],
    objectives=['Describe a hierarchical blueprint with a synchronous join', 'Describe a debate-and-judge blueprint', 'Describe a shared-state blueprint', 'Explain why the same seven chapters give three different designs'],
    minute=['**Filing compiler**: an orchestrator fans out sections to specialists and **waits for all** before assembling; a missing section blocks filing.',
            '**Adverse-media adjudicator**: three diverse reviewers, a **judge** for splits, an analyst for uncertain ones.',
            '**Case-capacity ledger**: agents assign cases against shared capacity with **optimistic writes** and retries.'],
    why="Each blueprint answers a different dominant problem: completeness, disagreement or contention. Starting from the closest blueprint puts the right coordination, communication and state controls in place for that problem.",
    idea='''### Three dominant problems, three designs

| | Filing compiler | Adverse-media adjudicator | Case-capacity ledger |
| --- | --- | --- | --- |
| Dominant problem | Completeness | Disagreement | Contention |
| Topology (11.2) | Hierarchical | Debate + judge | Blackboard / shared state |
| Messages (11.3) | Structured, synchronous join | Structured votes + notes | Versioned writes |
| Roles (11.4) | One per section | Diverse reviewers, a judge | Identical assigners |
| Consensus (11.5) | Not needed | Vote → judge → analyst | Not needed |
| Shared state (11.6) | Orchestrator-owned | Per-case lease | Optimistic version check |

### What they share

Clear roles, envelopes with correlation IDs, logs of every decision, and a person at the point of highest consequence.

Step through the three.''',
    flow=fd('Three multi-agent blueprints',
            [('f', 'Filing compiler', 'fan out, wait for all', 150, 50, 210, 'model'), ('a', 'Adjudicator', 'vote, judge, escalate', 150, 130, 210, 'risk'),
             ('l', 'Capacity ledger', 'versioned writes', 150, 210, 200, 'data'), ('c', 'Shared controls', 'roles, envelopes, logs, people', 560, 130, 260, 'process')],
            [('f', 'c', ", dashed: true"), ('a', 'c', ", dashed: true"), ('l', 'c', ", dashed: true")],
            [('Completeness', 'The filing waits for every section; a missing one blocks it rather than filing incomplete.', ['f'], []),
             ('Disagreement', 'Diverse reviewers vote; a judge settles confident splits; analysts take the rest.', ['a'], []),
             ('Contention', 'Agents assign cases against shared capacity using version checks and retries.', ['l'], []),
             ('Shared controls', 'Roles, envelopes, logs and a person where consequences are highest.', ['c'], ['f>c', 'a>c', 'l>c'])]),
    ex_title='three blueprints run',
    example='''**Filing compiler.** Three runs: two assembled all four sections; one was **blocked, missing liquidity**, instead of filing incomplete.

**Adverse-media adjudicator** on 200 articles: 82 unanimous no-match, 40 unanimous match, 30 settled by the judge, **48 escalated** to an analyst.

**Capacity ledger.** Six agents each assigned one case from a capacity of 20; two needed a second attempt after a competing write. Final capacity 14, no lost updates.''',
    nb=NB + '11-8-three-blueprints.ipynb', nb_min=15, nb_title='Three multi-agent blueprints',
    nb_text='You will run a filing compiler, an adjudicator and a capacity ledger. Then add a retry for missing sections.',
    mistakes=[('Assembling with missing parts.', 'incomplete filings or reports.', 'use a synchronous join that blocks on gaps.'),
              ('Debate without escalation.', 'uncertain splits decided by one model.', 'send low-confidence splits to people.'),
              ('Shared capacity without version checks.', 'over-assignment.', 'use optimistic writes or a lock.')],
    uc=dict(finance=[('A quarterly regulatory filing compiler', 'A bank’s quarterly filing required eight sections from different teams’ data.', 'An orchestrator fans out sections to specialist agents, validates each, and blocks assembly until all pass; the filing owner signs off.', 'An incomplete filing submitted on time is worse than a flagged delay.')],
            healthcare=[('Clinic capacity across agents', 'Several scheduling agents booked into the same limited specialist slots and overbooked clinics.', 'Slots became a shared ledger with versioned writes; a losing agent re-reads and offers another slot.', 'Overbooking causes cancellations and delayed care.')]),
    quiz=[('Which blueprint’s dominant problem is completeness?', ['Adjudicator', 'Filing compiler', 'Capacity ledger', 'None'], 1, 'Wait for every section.'),
          ('What does a synchronous join do?', ['Ignores missing parts', 'Waits for all parts and blocks on gaps', 'Runs parts in sequence', 'Votes'], 1, 'Completeness first.'),
          ('How does the adjudicator handle uncertain splits?', ['Random choice', 'Escalate to an analyst', 'Majority only', 'Ignore them'], 1, 'People decide genuine uncertainty.'),
          ('In the notebook, how many articles were escalated?', ['82', '40', '30', '48'], 3, 'Out of 200.'),
          ('What prevents over-assignment in the ledger?', ['More agents', 'Version checks and retries', 'Prose messages', 'A judge'], 1, 'Optimistic concurrency.')],
    takeaways=['Pick the blueprint by the dominant problem.', 'Completeness, disagreement, contention.', 'People at the highest-consequence point.'],
    next='Phase 12, [Agentic Frameworks and Protocols Deep Dive](../12-agentic-frameworks-protocols-deep-dive/12-1-framework-landscape-recap-and-selection-criteria.mdx).',
    deeper='each blueprint’s choices traced chapter by chapter'))

import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from mkch import write, fd
D = 'phase-9-agentic-frameworks-landscape.html'
P = WORK + '/new/09-agentic-frameworks-landscape/'
U = '/docs/agentic-frameworks-landscape/'
A = '/docs/agents-foundations/'
NB = 'notebooks/phase-9/'

write(P + '9-1-why-an-ecosystem-landscape-chapter-how-to-read-this-phase.mdx', dict(
    ch='9.1', deck=D, n=4, level='Beginner', minutes=8, hands=8,
    summary='How to read the agent ecosystem: three families (frameworks you import, cloud platforms someone else runs, protocols that let parts talk), what each covers of the single-agent blueprint, and what always stays yours.',
    prereqs=[('8.10 Single-agent blueprint', A + '8-10-single-agent-reference-architecture-blueprint')],
    objectives=['Name the three families in the agent ecosystem', 'Explain what each family is and is not', 'Map each family onto the 8.10 blueprint', 'Know where this phase stops and later phases go deeper'],
    minute=['The ecosystem has three families: **frameworks** (libraries you import), **cloud platforms** (services a vendor runs) and **protocols** (specifications that connect parts).',
            'Each helps with some layers of the 8.10 blueprint; **your policy and accountability** never move to a vendor.',
            'This phase is a **map**, deliberately shallow. Building comes in Phase 12; cloud platform decisions in Phases 14 and 15.'],
    why="New agent products and renames arrive monthly. Teams that learn a map, not a list, can place any new product in seconds and ask the right questions: what does it do for us, what does it lock in, and which controls remain ours.",
    idea='''### Three families

| Family | What it is | Examples (mid-2026) |
| --- | --- | --- |
| **Frameworks** | Libraries you import and run | LangGraph, CrewAI, Microsoft Agent Framework, OpenAI Agents SDK |
| **Cloud platforms** | Managed services a vendor operates | Amazon Bedrock AgentCore, Microsoft Foundry Agent Service, Gemini Enterprise Agent Platform |
| **Protocols** | Specifications for connecting parts | Model Context Protocol (MCP), Agent2Agent (A2A) |

### How to read the rest of the phase

Each chapter is short and stops at the same depth: what each option is, how options differ, and where to go deeper. Chapter 9.5 covers trade-offs, 9.6 a way to pick a starting point, and 9.7 one table to bookmark.

### A caution about currency

This landscape changes quickly: products are renamed, merged and moved to foundations. Treat names and dates as a snapshot and check the vendor’s page before deciding.

Step through the map.''',
    flow=fd('Three families around one blueprint',
            [('bp', 'Your agent', '8.10 blueprint', 400, 130, 170, 'model'), ('fw', 'Frameworks', 'you import and run', 140, 60, 190, 'process'),
             ('pf', 'Cloud platforms', 'a vendor runs', 140, 210, 190, 'data'), ('pr', 'Protocols', 'MCP, A2A', 660, 60, 160, 'output'),
             ('own', 'Always yours', 'policy, accountability', 660, 210, 200, 'risk')],
            [('fw', 'bp'), ('pf', 'bp'), ('pr', 'bp', ", dashed: true"), ('own', 'bp')],
            [('Start from the blueprint', 'Every product in this phase helps build or run the single agent from 8.10.', ['bp'], []),
             ('Frameworks and platforms', 'Frameworks are code you run; platforms are infrastructure a vendor runs.', ['fw', 'pf'], ['fw>bp', 'pf>bp']),
             ('Protocols', 'Protocols connect the agent to tools (MCP) and to other agents (A2A).', ['pr'], ['pr>bp']),
             ('What stays yours', 'What needs confirmation, what is blocked, and who is accountable never move to a vendor.', ['own'], ['own>bp'])]),
    ex_title='mapping families to blueprint layers',
    example='''The notebook marks which blueprint layers each family typically helps with. Coverage varies by product; this is a starting map.

| Layer | Frameworks | Platforms | Protocols |
| --- | --- | --- | --- |
| Context and memory | ✓ | ✓ | |
| Planning loop | ✓ | | |
| Tools | ✓ | ✓ | ✓ |
| Logging | ✓ | ✓ | |
| Confirmation policy | | | |

No family decides **which actions need a person’s yes**. That policy stays with you.''',
    nb=NB + '9-1-map-your-stack.ipynb', nb_min=8, nb_title='Map the ecosystem onto the blueprint',
    nb_text='You will sort products into the three families and map them onto blueprint layers. Then add tools your organization already uses.',
    mistakes=[('Treating a protocol as a product.', 'teams "buy MCP" and expect it to run their agent.', 'a protocol only defines how parts talk.'),
              ('Memorizing product names.', 'knowledge goes stale within months.', 'learn the families and what each covers.'),
              ('Assuming a platform owns your controls.', 'nobody owns confirmation policy or accountability.', 'write which controls stay yours before choosing.')],
    uc=dict(finance=[('An architecture board’s first question', 'A bank’s architecture board received five agent proposals naming eight different products and could not compare them.', 'Each proposal now maps its products onto the three families and the blueprint layers, and states which controls the bank keeps.', 'Comparing product names instead of capabilities leads to duplicate spend and gaps in controls.')],
            healthcare=[('Placing a vendor’s “agent platform” on the map', 'A health system’s EHR vendor offered an “agent platform”; the team was unsure whether it replaced their framework.', 'Mapped onto the blueprint, it covered runtime, identity and logging; the team kept its own confirmation rules for orders.', 'Assuming a platform owns clinical safety policy leaves no one accountable for it.')]),
    quiz=[('Which family is a library you import?', ['Protocol', 'Framework', 'Cloud platform', 'Foundation'], 1, 'Frameworks run in your code.'),
          ('What is a protocol in this landscape?', ['A hosted service', 'A specification for how parts talk', 'A model', 'A UI'], 1, 'MCP and A2A are specifications.'),
          ('What never moves to a vendor?', ['Logging', 'Your policy and accountability', 'Tool calls', 'Memory'], 1, 'Vendors can host controls, not own them.'),
          ('Why is this phase deliberately shallow?', ['To save time', 'It is a map; building comes in Phase 12', 'The products are simple', 'There is nothing to learn'], 1, 'Depth comes later.'),
          ('Why treat names and dates as a snapshot?', ['They are wrong', 'Products are renamed and merged often', 'Laws change', 'They are secret'], 1, 'Check vendor pages before deciding.')],
    takeaways=['Three families: frameworks, platforms, protocols.', 'Map products onto the blueprint.', 'Policy and accountability stay yours.'],
    next='[9.2 Orchestration Frameworks at a Glance](./9-2-orchestration-frameworks-at-a-glance.mdx).',
    deeper='how the phase is organized and how the families relate'))

write(P + '9-2-orchestration-frameworks-at-a-glance.mdx', dict(
    ch='9.2', deck=D, n=9, level='Beginner', minutes=10, hands=12,
    summary='Four orchestration frameworks and the idea behind each: LangGraph’s explicit graph, CrewAI’s role-based crews, Microsoft Agent Framework (successor to AutoGen and Semantic Kernel) and the OpenAI Agents SDK’s few primitives with handoffs.',
    prereqs=[('9.1 How to read this phase', U + '9-1-why-an-ecosystem-landscape-chapter-how-to-read-this-phase')],
    objectives=['Name four widely used orchestration frameworks', 'Describe the core idea of each', 'Explain where control flow lives in each style', 'Know their open-source and commercial layers'],
    minute=['**LangGraph**: you draw the control flow as an explicit graph of nodes and edges.',
            '**CrewAI**: you define agents by role and goal; the framework hands work between them. **OpenAI Agents SDK**: a few primitives, with handoffs between agents.',
            '**Microsoft Agent Framework** merges AutoGen and Semantic Kernel (version 1.0 in April 2026). All four are open source; some add paid managed layers.'],
    why="The framework sets how visible and testable an agent’s control flow is. An explicit graph is easy for a risk reviewer to follow; a model-driven handoff is quick to build but harder to predict. Knowing the styles helps teams choose deliberately rather than by popularity.",
    idea='''### Four frameworks, three styles

| Framework | Core idea | Control flow decided by |
| --- | --- | --- |
| **LangGraph** (LangChain) | Explicit graph of nodes and edges | Your code |
| **CrewAI** | Agents with roles and goals, working as a crew | The framework’s process |
| **Microsoft Agent Framework** | Agents plus graph-based workflows, with enterprise features | Your workflow or the agents |
| **OpenAI Agents SDK** | A few primitives: agents, tools, handoffs, guardrails | Mostly the model |

### Libraries, with optional paid layers

All four are open-source libraries you run yourself. LangChain sells LangSmith (observability and deployment) around LangGraph; CrewAI sells an enterprise control plane. Microsoft Agent Framework is the successor to AutoGen and Semantic Kernel, and pairs with Microsoft’s Foundry services.

### What to look for

How explicit is the control flow? How are state, tools and memory handled? What tracing comes built in? How tied is it to one model vendor?

Step through the three styles.''',
    flow=fd('Where control flow lives',
            [('t', 'Task', 'classify, check, reply', 90, 130, 160, 'data'), ('g', 'Explicit graph', 'your code decides', 330, 50, 180, 'process'),
             ('c', 'Role-based crew', 'framework process', 330, 130, 180, 'process'), ('h', 'Primitives + handoff', 'model decides', 330, 210, 190, 'model'),
             ('r', 'Same reply', None, 600, 130, 130, 'output'), ('p', 'Predictability', 'high → lower', 760, 130, 130, 'decision')],
            [('t', 'g'), ('t', 'c'), ('t', 'h'), ('g', 'r'), ('c', 'r'), ('h', 'r'), ('r', 'p', ", dashed: true")],
            [('One task', 'A customer email must be classified, checked if it is a refund, and answered.', ['t'], []),
             ('Explicit graph', 'You declare each node and the branch; anyone can read the path.', ['g'], ['t>g']),
             ('Crew or handoff', 'A crew’s process or the model’s handoff decides the path instead.', ['c', 'h'], ['t>c', 't>h']),
             ('Same result, different control', 'All three reply correctly; they differ in how predictable and reviewable the path is.', ['r', 'p'], ['g>r', 'c>r', 'h>r', 'r>p'])], w=850),
    ex_title='one email, three styles',
    example='''The notebook builds the same refund-email task three ways in plain Python, imitating each style.

| Style | Path taken | Where the branch is decided |
| --- | --- | --- |
| Explicit graph | classify → refund → reply | An edge in your code |
| Role-based crew | triage analyst → payments ops → customer writer | The crew’s sequential process |
| Primitives + handoff | front agent → hand off to refund agent | The model chooses to hand off |

All three return "payment settled". Adding an escalation branch is easiest to see, test and audit in the graph.''',
    nb=NB + '9-2-three-orchestration-styles.ipynb', nb_min=12, nb_title='One task, three orchestration styles',
    nb_text='You will build one task in three styles and compare where control flow lives. Then add an escalation branch to each.',
    mistakes=[('Choosing by popularity.', 'a style that fights the task’s shape.', 'match explicit graphs to regulated, reviewable flows.'),
              ('Assuming open source means free to run.', 'surprise costs for hosting, tracing and support.', 'price the paid layers you will actually need.'),
              ('Hiding business rules inside prompts.', 'unpredictable routing in a model-driven style.', 'keep critical branches in code.')],
    uc=dict(finance=[('An explicit graph for a reviewable credit workflow', 'A lender’s model-risk team could not approve an agent whose routing depended on model handoffs.', 'The flow was rebuilt as an explicit graph: each branch (document check, affordability, referral) is a reviewable edge.', 'Model-decided routing in credit decisions is hard to explain to customers and regulators.')],
            healthcare=[('A crew for literature review', 'A research team needed searcher, reader and summarizer roles for systematic reviews, with no patient data involved.', 'A role-based crew let them describe the team quickly; outputs are reviewed by researchers before use.', 'The same loose style would be inappropriate for clinical workflows that need strict, auditable paths.')]),
    quiz=[('Which framework makes control flow an explicit graph?', ['CrewAI', 'LangGraph', 'OpenAI Agents SDK', 'A2A'], 1, 'Nodes and edges you declare.'),
          ('What is CrewAI’s core idea?', ['Graphs', 'Agents defined by role and goal working as a crew', 'A protocol', 'A cloud service'], 1, 'Roles, goals and a process.'),
          ('Microsoft Agent Framework succeeds which projects?', ['LangChain and LlamaIndex', 'AutoGen and Semantic Kernel', 'MCP and A2A', 'TensorFlow and Keras'], 1, 'It merges both.'),
          ('In the handoff style, who decides the branch?', ['Your code', 'The model', 'The user', 'The cloud vendor'], 1, 'The model chooses to hand off.'),
          ('Which style is usually easiest for a risk reviewer to follow?', ['Model handoffs', 'Explicit graph', 'Random routing', 'None'], 1, 'The path is visible in code.')],
    takeaways=['Graph, crew or primitives: three styles.', 'Know who decides the path: code, framework or model.', 'Open source plus optional paid layers.'],
    next='[9.3 Cloud-Native Agent Builders](./9-3-cloud-native-agent-builders-at-a-glance.mdx).',
    deeper='each framework’s history, licensing and commercial layer'))

write(P + '9-3-cloud-native-agent-builders-at-a-glance.mdx', dict(
    ch='9.3', deck=D, n=14, level='Beginner', minutes=10, hands=10,
    summary='The three hyperscaler agent platforms: Amazon Bedrock AgentCore, Microsoft Foundry Agent Service and Google’s Gemini Enterprise Agent Platform (formerly Vertex AI). What a managed platform includes and how its costs compare with running a framework yourself.',
    prereqs=[('9.2 Orchestration frameworks', U + '9-2-orchestration-frameworks-at-a-glance')],
    objectives=['Name the three hyperscaler agent platforms', 'Explain what a managed platform provides', 'Compare managed and self-run costs by volume', 'Know where Phases 14 and 15 go deeper'],
    minute=['Each big cloud now sells a **managed agent platform**: AWS **Bedrock AgentCore**, Microsoft **Foundry Agent Service**, Google **Gemini Enterprise Agent Platform**.',
            'You don’t import them: they are the vendor’s runtime, identity, tool gateway, memory, tracing and billing under your agent.',
            'Managed is cheaper at **low volume**; running a framework yourself can win at **high volume**, but you then build and operate those services.'],
    why="Platform choice ties an agent to a cloud’s identity system, data residency, contracts and audit evidence. For banks and hospitals that already have an approved cloud, the managed platform can shorten approval by months, but it also deepens lock-in.",
    idea='''### Three platforms

| Vendor | Platform | Notes |
| --- | --- | --- |
| AWS | Amazon Bedrock AgentCore | Runtime, identity, gateway, memory, observability, evaluation services |
| Microsoft | Microsoft Foundry Agent Service | Hosted agents on Azure; pairs with Microsoft Agent Framework |
| Google Cloud | Gemini Enterprise Agent Platform | Announced April 2026 as the evolution of Vertex AI |

### What “managed” includes

Runtime and scaling, agent identity and credentials, a tool gateway (often speaking MCP), memory, tracing and evaluation, policy hooks, and compliance attestations you can show an auditor.

### What it costs you

Per-use pricing that grows with volume, and **switching cost**: moving off a vendor’s identity, memory and gateway services is a migration project. Chapter 9.5 compares the trade-offs.

Step through the comparison.''',
    flow=fd('Managed platform or run it yourself?',
            [('a', 'Your agent', None, 90, 130, 130, 'model'), ('m', 'Managed platform', 'vendor runs services', 320, 60, 200, 'data'),
             ('s', 'Self-run framework', 'you run services', 320, 210, 200, 'process'), ('v', 'Volume?', None, 560, 130, 120, 'decision'),
             ('lo', 'Low: managed cheaper', None, 740, 60, 190, 'output'), ('hi', 'High: self-run may win', None, 740, 210, 200, 'output')],
            [('a', 'm'), ('a', 's'), ('m', 'v'), ('s', 'v'), ('v', 'lo'), ('v', 'hi')],
            [('Two ways to run', 'The same agent can run on a vendor’s platform or on your own infrastructure.', ['a', 'm', 's'], ['a>m', 'a>s']),
             ('Count what is included', 'Managed includes runtime, identity, gateway, memory and tracing; self-run means building them.', ['m', 's'], []),
             ('Check volume', 'Per-use pricing grows with traffic; self-run has a large fixed cost.', ['v'], ['m>v', 's>v']),
             ('Decide with switching cost in mind', 'Low volume favors managed; high volume may favor self-run, if you can operate it.', ['lo', 'hi'], ['v>lo', 'v>hi'])], w=860),
    ex_title='where the cost lines cross',
    example='''Illustrative prices: managed at 0.004 per request plus a 500 platform fee; self-run at 2,000 fixed infrastructure, 0.0008 per request and a quarter of an engineer (3,750) a month.

| Requests a month | Managed | Self-run |
| --- | --- | --- |
| 100,000 | 900 | 5,830 |
| 1,000,000 | 4,500 | 6,550 |
| 5,000,000 | 20,500 | 9,750 |

The lines cross near **1.6 million requests a month**. Below that, managed is cheaper even before counting the services you would otherwise build.''',
    nb=NB + '9-3-managed-vs-self-run-cost.ipynb', nb_min=10, nb_title='Managed platform or self-run: where costs cross',
    nb_text='You will model both cost lines, find the crossover and list what the managed price includes. Then add a migration cost and see how it changes the choice.',
    mistakes=[('Comparing list prices only.', 'self-run looks cheap until you build identity, tracing and gateways.', 'count the services and people needed.'),
              ('Ignoring switching cost.', 'a later move becomes a long migration.', 'keep an adapter layer and portable data.'),
              ('Assuming the platform satisfies compliance.', 'attestations cover the vendor’s part, not your agent’s behavior.', 'map shared responsibility explicitly.')],
    uc=dict(finance=[('Using the approved cloud to speed approval', 'A bank’s first agent stalled for months while security reviewed a new self-hosted stack.', 'Rebuilt on the bank’s already-approved cloud platform, it reused existing identity, logging and data-residency controls.', 'Choosing the platform for approval speed can lock high-volume use cases into per-request pricing later.')],
            healthcare=[('Data residency for patient-facing agents', 'A hospital group needed patient data to stay in-country.', 'It chose the managed platform region and services that met residency requirements, and documented which services were in scope.', 'Some platform features may not be available in every region; check before designing around them.')]),
    quiz=[('Which is AWS’s agent platform?', ['Foundry Agent Service', 'Bedrock AgentCore', 'Gemini Enterprise Agent Platform', 'LangGraph'], 1, 'AgentCore runs agents on AWS.'),
          ('What did Google announce as the evolution of Vertex AI?', ['AgentCore', 'Gemini Enterprise Agent Platform', 'CrewAI', 'A2A'], 1, 'April 2026, at Cloud Next.'),
          ('What does a managed platform typically include?', ['Only a model', 'Runtime, identity, tool gateway, memory and tracing', 'Nothing', 'Your confirmation policy'], 1, 'Services you would otherwise build.'),
          ('In the notebook, where did the cost lines cross?', ['10,000 a month', 'About 1.6 million a month', '100 million a month', 'Never'], 1, 'Illustrative prices.'),
          ('What is the main hidden cost of a managed platform?', ['Speed', 'Switching cost', 'Accuracy', 'Fonts'], 1, 'Moving off its services is a migration.')],
    takeaways=['Three hyperscaler platforms, all managed.', 'Count what is included before comparing prices.', 'Weigh switching cost.'],
    next='[9.4 Protocol Layer: MCP and A2A](./9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page.mdx).',
    deeper='each platform’s history, renames and components'))

write(P + '9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page.mdx', dict(
    ch='9.4', deck=D, n=19, level='Beginner', minutes=10, hands=12,
    summary='The two agent protocols: MCP connects an AI application to tools and data; A2A connects independently built agents to each other. How each works in outline, and why both now sit under the Agentic AI Foundation.',
    prereqs=[('8.4 Tool use', A + '8-4-tool-use-and-function-calling-deep-dive'), ('9.3 Cloud platforms', U + '9-3-cloud-native-agent-builders-at-a-glance')],
    objectives=['Explain the problem MCP solves', 'Explain the problem A2A solves', 'Read a simple MCP exchange and an A2A agent card', 'Know who governs both protocols'],
    minute=['**MCP** (Model Context Protocol) connects an AI application to **tools and data**: write a tool server once, use it from many agents.',
            '**A2A** (Agent2Agent) connects **agents to agents**: discover another agent’s skills from its agent card and delegate tasks.',
            'Both began with one vendor (Anthropic, Google) and now sit under the Linux Foundation’s **Agentic AI Foundation**.'],
    why="Without shared protocols, every agent needs a custom connector for every system and every other agent: a cost that grows with each pair. Standard protocols let a bank expose its payment tools once, or let a hospital’s scheduling agent work with a partner’s agent, with security reviewed once.",
    idea='''### MCP: agent ↔ tools and data

An **MCP server** exposes tools, resources and prompts. An application’s **MCP client** connects, lists the tools and calls them with JSON-RPC messages. One server can serve many agents and frameworks.

### A2A: agent ↔ agent

Each agent publishes an **agent card**: its name, skills and endpoint. Another agent reads the card and sends a **task**; the remote agent works on it, possibly over time, and returns **status** and **artifacts**. The remote agent stays opaque: its tools and reasoning are not exposed.

### Who governs them

MCP was donated by Anthropic to the Linux Foundation’s Agentic AI Foundation (AAIF) in December 2025. A2A, created by Google and moved to the Linux Foundation in 2025, joined AAIF in August 2026. Both are open specifications, not products.

Step through both protocols.''',
    flow=fd('Two protocols, two problems',
            [('ag', 'Your agent', None, 380, 130, 140, 'model'), ('mc', 'MCP client', None, 200, 60, 130, 'process'),
             ('ms', 'MCP server', 'tools and data', 60, 160, 150, 'data'), ('ac', 'Agent card', 'skills, endpoint', 600, 60, 160, 'data'),
             ('ra', 'Remote agent', 'opaque', 720, 180, 150, 'model')],
            [('ag', 'mc'), ('mc', 'ms', ", label: 'tools/call'"), ('ag', 'ac', ", label: 'discover'"), ('ag', 'ra', ", label: 'task'")],
            [('One agent, two needs', 'It needs tools and data, and sometimes help from another team’s agent.', ['ag'], []),
             ('MCP for tools', 'The MCP client lists tools on a server and calls them with JSON-RPC.', ['mc', 'ms'], ['ag>mc', 'mc>ms']),
             ('A2A for agents', 'Read the remote agent’s card to see its skills.', ['ac'], ['ag>ac']),
             ('Delegate a task', 'Send a task; the remote agent returns status and artifacts without exposing its internals.', ['ra'], ['ag>ra'])]),
    ex_title='an FX tool over MCP and a KYC agent over A2A',
    example='''**MCP.** The client sends `initialize`, then `tools/list` (one tool: `get_fx_rate`), then `tools/call` with `{"pair": "EURUSD"}` and receives `1.09`.

**A2A.** The client reads the KYC agent’s card, finds the skill `screen_customer`, and sends two tasks:

| Task | Status | Artifact |
| --- | --- | --- |
| Ana Silva | completed | clear |
| Ivan Petrov | completed | POSSIBLE MATCH, review |

The client never sees which lists the KYC agent checked: A2A keeps the remote agent opaque.''',
    nb=NB + '9-4-mcp-and-a2a-messages.ipynb', nb_min=12, nb_title='MCP and A2A messages, side by side',
    nb_text='You will exchange simplified MCP messages with a tool server and delegate tasks to an A2A-style agent. Then add a task that needs more input.',
    mistakes=[('Using A2A where MCP fits.', 'a "remote agent" wrapped around a simple lookup.', 'use MCP for tools and data; A2A for real agents.'),
              ('Trusting any MCP server.', 'a malicious or compromised server injects instructions or leaks data.', 'allow-list servers and review their tools.'),
              ('Treating protocols as security.', 'authentication and authorization left undefined.', 'add identity, scopes and logging around both.')],
    uc=dict(finance=[('One MCP server for market data', 'Five agent teams each wrote their own connector to the market-data service, with different entitlement checks.', 'A single internal MCP server now exposes market-data tools with one entitlement check and one audit log.', 'Duplicated connectors drift apart and multiply security reviews.')],
            healthcare=[('Delegating eligibility checks over A2A', 'A hospital’s scheduling agent needed insurance eligibility answers from a payer’s agent.', 'The payer publishes an agent card with an eligibility skill; the hospital sends tasks and receives results without seeing the payer’s systems.', 'Agent-to-agent links still need contracts, authentication and data-sharing agreements.')]),
    quiz=[('What does MCP connect?', ['Agents to agents', 'An AI application to tools and data', 'Clouds to clouds', 'Users to models'], 1, 'Agent-to-tool.'),
          ('What does A2A connect?', ['Agents to agents', 'Models to GPUs', 'Tools to databases', 'Prompts to logs'], 0, 'Independently built agents.'),
          ('What does an A2A agent card describe?', ['Its weights', 'Its name, skills and endpoint', 'Its passwords', 'Its training data'], 1, 'For discovery.'),
          ('Which message lists an MCP server’s tools?', ['tools/call', 'tools/list', 'agent/card', 'task/send'], 1, 'Then tools/call invokes one.'),
          ('Who governs both protocols now?', ['One cloud vendor', 'The Agentic AI Foundation (Linux Foundation)', 'A government', 'Nobody'], 1, 'Vendor-neutral governance.')],
    takeaways=['MCP: agent to tools and data.', 'A2A: agent to agent, via agent cards and tasks.', 'Protocols need identity, scopes and logging around them.'],
    next='[9.5 Open-Source vs Managed Trade-offs](./9-5-open-source-vs-managed-proprietary-frameworks-hl-trade-offs.mdx).',
    deeper='each protocol’s origin, design and governance history'))

write(P + '9-5-open-source-vs-managed-proprietary-frameworks-hl-trade-offs.mdx', dict(
    ch='9.5', deck=D, n=24, level='Beginner', minutes=10, hands=10,
    summary='Two separate axes for every framework and platform: open or proprietary code, and self-run or managed operations. The trade-offs that follow (cost model, customization ceiling, switching cost) and how an adapter layer reduces lock-in.',
    prereqs=[('9.3 Cloud platforms', U + '9-3-cloud-native-agent-builders-at-a-glance')],
    objectives=['Separate the code axis from the operations axis', 'Compare cost models and customization ceilings', 'Estimate switching cost', 'Reduce lock-in with an adapter layer'],
    minute=['Two **separate** questions: is the code **open or proprietary**, and does **someone else operate** it?',
            'Each corner trades **cost model**, **customization** and **switching cost** differently; none is right for every team.',
            'Switching cost grows with every place your code calls one vendor directly; a **thin adapter** keeps it small.'],
    why="\"Open source\" is often taken to mean \"no lock-in\" and \"managed\" to mean \"no work\". Both are wrong. Teams that separate the two axes negotiate better contracts, plan exit strategies their regulators ask for, and avoid surprise migrations.",
    idea='''### Two axes

| | Self-run | Managed |
| --- | --- | --- |
| **Open code** | Open framework on your servers | Open framework with a vendor’s hosted layer |
| **Proprietary code** | A vendor SDK on your servers | A hyperscaler agent platform |

### Three trade-offs

- **Cost model**: self-run is mostly fixed (servers, people); managed is mostly per use.
- **Customization ceiling**: open code can be changed; managed services offer settings, not source.
- **Switching cost**: code tied to a framework’s abstractions, or data and identity tied to a vendor’s services, must be migrated to leave.

### Keeping switching cost low

Wrap vendor calls behind a small interface of your own (`run_agent`, `call_tool`, `store_memory`). Keep data in portable formats. Regulators increasingly ask for **exit plans** for critical outsourced services.

Step through the axes.''',
    flow=fd('Two axes, three trade-offs',
            [('opt', 'An option', None, 90, 130, 130, 'data'), ('code', 'Code', 'open or proprietary', 300, 60, 180, 'decision'),
             ('ops', 'Operations', 'self-run or managed', 300, 210, 180, 'decision'), ('tr', 'Trade-offs', 'cost, customization, switching', 540, 130, 230, 'risk'),
             ('ad', 'Adapter layer', 'keeps exit cheap', 760, 130, 150, 'process')],
            [('opt', 'code'), ('opt', 'ops'), ('code', 'tr'), ('ops', 'tr'), ('tr', 'ad')],
            [('Take any option', 'A framework, SDK or platform from this phase.', ['opt'], []),
             ('Ask two questions', 'Is the code open? Who operates it? The answers are independent.', ['code', 'ops'], ['opt>code', 'opt>ops']),
             ('Read the trade-offs', 'Where it lands sets its cost model, customization ceiling and switching cost.', ['tr'], ['code>tr', 'ops>tr']),
             ('Reduce lock-in', 'A thin adapter and portable data keep the exit affordable.', ['ad'], ['tr>ad'])]),
    ex_title='switching cost with and without an adapter',
    example='''The notebook counts vendor-specific calls across 20 modules of an agent codebase.

| Design | Vendor touchpoints | Estimated migration effort |
| --- | --- | --- |
| Modules call the vendor directly | 131 | about 196 engineer-hours |
| Modules call a thin adapter | 6 | about 36 engineer-hours |

The adapter does not remove switching cost (data, identity and testing still move), but it concentrates the code changes in one place.''',
    nb=NB + '9-5-two-axes-switching-cost.ipynb', nb_min=10, nb_title='Two axes and the cost of switching',
    nb_text='You will place options on two axes and estimate switching cost with and without an adapter. Then list what an adapter would hide.',
    mistakes=[('Equating open source with no lock-in.', 'deep use of one framework’s abstractions is still lock-in.', 'measure touchpoints, not licenses.'),
              ('Equating managed with no work.', 'you still own prompts, policy, evaluation and incidents.', 'map shared responsibility.'),
              ('No exit plan.', 'a forced migration under time pressure.', 'document an exit path and portable data formats.')],
    uc=dict(finance=[('An exit plan for a critical agent service', 'A bank’s outsourcing policy required an exit plan for any critical third-party service, including its managed agent platform.', 'The team kept memory in a bank-owned store, wrapped platform calls in an adapter, and tested a fallback deployment yearly.', 'Without an exit plan, a vendor change or outage becomes a business-continuity incident.')],
            healthcare=[('Customizing an open framework for clinical logging', 'A hospital needed a specific audit format for every agent action, which a managed service could not produce.', 'An open framework, self-run, allowed custom logging hooks that wrote to the hospital’s audit system.', 'Self-running shifts patching, scaling and on-call duties to the hospital’s own team.')]),
    quiz=[('What are the two axes?', ['Fast and slow', 'Open or proprietary code; self-run or managed operations', 'Cheap and expensive', 'Cloud and edge'], 1, 'They are independent.'),
          ('Which cost model is typical of managed services?', ['Mostly fixed', 'Mostly per use', 'Free', 'One-off'], 1, 'It grows with volume.'),
          ('Does open source mean no lock-in?', ['Yes', 'No: deep use of one framework’s abstractions is still lock-in', 'Only on weekends', 'Only for small teams'], 1, 'Count touchpoints.'),
          ('In the notebook, how many touchpoints remained with an adapter?', ['131', '6', '0', '20'], 1, 'Concentrated in one place.'),
          ('What do regulators increasingly ask for?', ['Faster models', 'Exit plans for critical outsourced services', 'More prompts', 'Fewer logs'], 1, 'Plan how you would leave.')],
    takeaways=['Two independent axes: code and operations.', 'Trade-offs: cost model, customization, switching cost.', 'Adapters and portable data keep exit affordable.'],
    next='[9.6 How to Pick a Starting Framework](./9-6-how-to-pick-a-starting-framework-for-your-first-project.mdx).',
    deeper='the two axes and each trade-off in detail'))

write(P + '9-6-how-to-pick-a-starting-framework-for-your-first-project.mdx', dict(
    ch='9.6', deck=D, n=29, level='Beginner', minutes=8, hands=10,
    summary='Four questions to choose a starting framework or platform: which cloud you are committed to, which model vendor you build on, whether the first project needs several agents, and whether you are standardized on Microsoft’s stack.',
    prereqs=[('9.5 Trade-offs', U + '9-5-open-source-vs-managed-proprietary-frameworks-hl-trade-offs')],
    objectives=['Ask the four starting questions', 'Map answers to candidate frameworks or platforms', 'Defer choices the first project does not need', 'Treat the choice as a starting point'],
    minute=['**1. Cloud commitment?** Start with that cloud’s platform. **2. Model vendor?** OpenAI-only teams have a short path with its Agents SDK.',
            '**3. Several agents from day one?** LangGraph, CrewAI or Microsoft Agent Framework handle it; otherwise defer. **4. Microsoft stack?** Microsoft Agent Framework.',
            'No commitments? A model-agnostic framework such as LangGraph keeps options open. It is a **starting point**, not a lifetime choice.'],
    why="Teams lose months comparing every framework before building anything. Four questions grounded in existing commitments narrow the field in an afternoon, so the first agent, built to the 8.10 blueprint, can reach a pilot quickly.",
    idea='''### Four questions

1. **Are you committed to a cloud?** AWS → Amazon Bedrock AgentCore; Azure → Microsoft Foundry Agent Service; Google Cloud → Gemini Enterprise Agent Platform. Identity, billing and approvals already exist.
2. **Which model vendor?** Building only on OpenAI models → the OpenAI Agents SDK is the shortest path. Want to swap models → a model-agnostic framework.
3. **Does the first project need several agents?** If yes → LangGraph, CrewAI or Microsoft Agent Framework. If no → defer this question.
4. **Standardized on Microsoft’s enterprise stack?** → Microsoft Agent Framework, which carries Semantic Kernel’s enterprise features.

### Not a permanent commitment

Both directions have switching costs (9.5). Build the first agent against the 8.10 blueprint behind an adapter, learn, and revisit.

Step through the questions.''',
    flow=fd('Four questions to a starting point',
            [('q1', 'Cloud?', None, 90, 130, 110, 'decision'), ('q2', 'Model vendor?', None, 260, 130, 140, 'decision'),
             ('q3', 'Several agents?', None, 440, 130, 150, 'decision'), ('q4', 'Microsoft stack?', None, 620, 130, 160, 'decision'),
             ('p', 'That cloud’s platform', None, 90, 230, 190, 'output'), ('o', 'OpenAI Agents SDK', None, 280, 40, 170, 'output'),
             ('m', 'Agent Framework', None, 640, 230, 160, 'output'), ('d', 'Default: model-agnostic', None, 780, 40, 200, 'output')],
            [('q1', 'q2'), ('q2', 'q3'), ('q3', 'q4'), ('q1', 'p', ", label: 'yes'"), ('q2', 'o', ", label: 'OpenAI'"), ('q4', 'm', ", label: 'yes'"), ('q4', 'd', ", dashed: true")],
            [('Cloud commitment', 'If you already run on one cloud, its platform reuses approved identity, billing and controls.', ['q1', 'p'], ['q1>p']),
             ('Model vendor', 'OpenAI-only teams have the shortest path with its SDK; others prefer model-agnostic tools.', ['q2', 'o'], ['q1>q2', 'q2>o']),
             ('Several agents and Microsoft stack', 'Multi-agent needs point to graph or crew frameworks; Microsoft shops to Agent Framework.', ['q3', 'q4', 'm'], ['q2>q3', 'q3>q4', 'q4>m']),
             ('No commitments', 'Start model-agnostic, behind an adapter, and revisit after the pilot.', ['d'], ['q4>d'])], w=900),
    ex_title='five teams, four questions',
    example='''| Team | Starting point |
| --- | --- |
| Bank already all-in on AWS | Amazon Bedrock AgentCore |
| Insurer on Azure using .NET and Semantic Kernel | Microsoft Foundry Agent Service, with Microsoft Agent Framework |
| Fintech building only on OpenAI models | OpenAI Agents SDK |
| Hospital research team, no cloud commitment, three cooperating agents | LangGraph or CrewAI |
| Startup that wants to swap models freely | LangGraph |

Each team still builds its first agent to the 8.10 blueprint.''',
    nb=NB + '9-6-pick-a-starting-framework.ipynb', nb_min=10, nb_title='Four questions to a starting point',
    nb_text='You will encode the four questions as a function and run it on five teams. Then run it for your own team.',
    mistakes=[('Comparing every framework before building.', 'months pass without a pilot.', 'ask the four questions and start.'),
              ('Choosing for capabilities you do not need yet.', 'complexity with no benefit.', 'defer multi-agent choices until needed.'),
              ('Treating the first choice as permanent.', 'fear of choosing at all.', 'build behind an adapter and revisit.')],
    uc=dict(finance=[('An afternoon instead of a quarter', 'A wealth manager’s innovation team had spent ten weeks comparing frameworks.', 'Applying the four questions (Azure, mixed models, one agent, Microsoft stack) pointed to Microsoft Agent Framework; a pilot shipped in five weeks.', 'Endless comparison delays the learning that only a real pilot provides.')],
            healthcare=[('Deferring multi-agent ambitions', 'A clinic group wanted a "team of agents" for its first project, a referral-intake assistant.', 'They started with one agent and a model-agnostic framework, planning to add agents only if the pilot showed a need.', 'Building multi-agent systems first multiplies failure points before the basics are proven.')]),
    quiz=[('A team is committed to AWS. Where should it start?', ['Gemini Enterprise Agent Platform', 'Amazon Bedrock AgentCore', 'CrewAI only', 'A2A'], 1, 'Reuse existing identity and approvals.'),
          ('A team builds only on OpenAI models. Shortest path?', ['OpenAI Agents SDK', 'Foundry Agent Service', 'MCP', 'None'], 0, 'Per the four questions.'),
          ('The first project needs only one agent. What about multi-agent choices?', ['Decide now', 'Defer them', 'Ban them', 'Buy all frameworks'], 1, 'Choose for needs you have.'),
          ('What is the default with no commitments?', ['A model-agnostic framework such as LangGraph', 'The most expensive platform', 'Nothing', 'Fine-tuning'], 0, 'Keeps options open.'),
          ('Is the first choice permanent?', ['Yes', 'No: build behind an adapter and revisit', 'Only for banks', 'Only for clouds'], 1, 'It is a starting point.')],
    takeaways=['Four questions: cloud, model vendor, several agents, Microsoft stack.', 'Defer what the first project doesn’t need.', 'Start, learn, revisit.'],
    next='[9.7 Landscape Comparison Table](./9-7-landscape-comparison-table.mdx).',
    deeper='the reasoning behind each of the four questions'))

write(P + '9-7-landscape-comparison-table.mdx', dict(
    ch='9.7', deck=D, n=34, level='Beginner', minutes=6, hands=8,
    summary='One reference table for the whole phase: every framework, platform and protocol named, who governs it, what changed recently, and where the course goes deeper.',
    prereqs=[('9.6 Picking a starting point', U + '9-6-how-to-pick-a-starting-framework-for-your-first-project')],
    objectives=['Find any product from this phase in one table', 'Compare governance across the three families', 'Know which later chapter goes deeper', 'Keep your own dated copy current'],
    minute=['This chapter collects **every option** from 9.2 to 9.4 into one table to bookmark.',
            'Frameworks are governed by their maintainers, platforms by their clouds, and both protocols by the **Agentic AI Foundation**.',
            'Keep a **dated** copy: the landscape changes every few months.'],
    why="Architecture reviews, procurement and vendor-risk teams need a single reference with dates. A shared, dated table prevents decisions based on last year’s product names.",
    idea='''### How to use the table

- **Find**: look up any product and its family.
- **Compare**: who governs it, and who runs it.
- **Go deeper**: frameworks and protocols in Phase 12; cloud platforms in Phases 14 and 15.

### Keep it current

Add a "checked on" date and the status you verified for each row. Re-check before any decision: names, ownership and availability have all changed within the last year.

Step through how to read it.''',
    flow=fd('Reading the landscape table',
            [('fw', 'Frameworks', '9.2', 130, 60, 160, 'process'), ('pf', 'Platforms', '9.3', 130, 130, 160, 'data'),
             ('pr', 'Protocols', '9.4', 130, 200, 160, 'output'), ('t', 'One table', 'family, governance, who runs it', 420, 130, 230, 'model'),
             ('d', 'Go deeper', 'Phases 12, 14, 15', 700, 130, 170, 'decision')],
            [('fw', 't'), ('pf', 't'), ('pr', 't'), ('t', 'd')],
            [('Three families', 'Everything named in 9.2 to 9.4 goes into one table.', ['fw', 'pf', 'pr'], []),
             ('One table', 'Each row: family, who governs it, who runs it and its core idea.', ['t'], ['fw>t', 'pf>t', 'pr>t']),
             ('Go deeper', 'Phase 12 builds with frameworks and protocols; Phases 14 and 15 cover cloud platforms.', ['d'], ['t>d'])]),
    ex_title='filtering the landscape',
    example='''The notebook loads the table and filters it.

| Filter | Result |
| --- | --- |
| Family = framework | LangGraph, CrewAI, Microsoft Agent Framework, OpenAI Agents SDK |
| Who runs it = vendor | Bedrock AgentCore (AWS), Foundry Agent Service (Microsoft), Gemini Enterprise Agent Platform (Google Cloud) |
| Governed by a foundation | Model Context Protocol, Agent2Agent |

It saves a CSV you can extend with your own "checked on" dates.''',
    nb=NB + '9-7-landscape-table.ipynb', nb_min=8, nb_title='A filterable landscape table',
    nb_text='You will load, filter and save the landscape table. Then add a dated status column.',
    mistakes=[('Using an undated table.', 'decisions based on renamed or retired products.', 'date every row you verify.'),
              ('Reading the table as a ranking.', 'choosing the "top" row.', 'use 9.5 and 9.6 to decide; the table is for reference.'),
              ('Skipping governance.', 'surprises when ownership changes.', 'note who governs each option.')],
    uc=dict(finance=[('A dated landscape for vendor risk', 'A bank’s third-party risk team kept assessing a product under its old name after a rename.', 'The architecture team now publishes a dated landscape table each quarter, with governance and status columns.', 'Stale product names lead to gaps in vendor assessments.')],
            healthcare=[('A shared reference for procurement', 'Clinical, IT and procurement teams each kept their own list of agent tools.', 'One shared table with families, governance and dates became the reference for every request.', 'Inconsistent lists cause duplicate purchases and unreviewed tools.')]),
    quiz=[('What is this chapter for?', ['Ranking products', 'A reference table for everything in the phase', 'Building agents', 'Training models'], 1, 'Bookmark and return to it.'),
          ('Who governs MCP and A2A?', ['AWS', 'The Agentic AI Foundation', 'OpenAI', 'Nobody'], 1, 'Both protocols.'),
          ('Where does the course build with frameworks?', ['Phase 9', 'Phase 12', 'Phase 2', 'Never'], 1, 'Implementation depth comes in Phase 12.'),
          ('Why add a “checked on” date?', ['Decoration', 'The landscape changes every few months', 'Required by law', 'For sorting'], 1, 'Re-check before deciding.'),
          ('Who runs a hyperscaler agent platform?', ['You', 'The vendor', 'A foundation', 'The model'], 1, 'Managed by the cloud.')],
    takeaways=['One table for the whole phase.', 'Note governance and who runs it.', 'Date your copy and re-check before deciding.'],
    next='Phase 10, [Agentic Architectures](../10-agentic-architectures/10-1-the-four-core-agentic-design-patterns.mdx).',
    deeper='notes on each column of the table'))

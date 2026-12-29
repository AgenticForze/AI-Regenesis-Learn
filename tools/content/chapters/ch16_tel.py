import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
W('16.3.1', 'AIOps', ['telecom', 'aiops', 'autonomous-networks', 'closed-loop', 'noc'], ['10.8', '15.3'],
  level='Advanced', minutes=14, hands=15,
  summary='Network operations agents correlate alarm storms to root causes using topology, propose fixes from runbooks and close the loop automatically only for low-risk, approved actions, the path operators follow toward TM Forum Level 4 autonomous networks.',
  objectives=['Correlate alarms to root causes with topology', 'Decide which fixes may run without a person', 'Map actions to autonomy levels', 'Measure AIOps by outcomes such as repair time'],
  minute=['One failure can trigger **hundreds of alarms**. Topology-aware correlation finds the **root cause** and suppresses the noise.',
          'TM Forum’s **Autonomous Networks** framework runs from Level 0 (manual) to Level 5; at **Level 4** networks reason and act on intent with minimal human involvement, in specific domains.',
          'Close the loop automatically only for **approved, low-risk runbook actions**; everything else waits for an operator.'],
  why="Network operations centers are flooded with alarms, and outages cost revenue and, for emergency services, safety. Agentic AI is the main engine behind operators’ push to Level 4, but only governed closed loops are safe to scale.",
  idea='''### Correlate

Walk the topology: if a parent element (an aggregation switch) alarms and its children (cells) alarm too, the parent is the root-cause candidate. Group, rank and open one ticket instead of many.

### Act, by risk

| Action risk | Example | Autonomy |
| --- | --- | --- |
| Low, in runbook | Restart a port | Act, then notify (L4 in that domain) |
| Medium | Rebalance traffic | Act after operator approval (L3) |
| High or novel | Reroute a core link | Recommend only (L2) |

### Measure

Mean time to detect and repair, tickets per incident, share of incidents closed automatically and rollback rate.

Step through an alarm storm.''',
  flow=fd('Alarm storm to closed loop',
          [('a', 'Alarms', 'storm', 80, 130, 100, 'input'), ('t', 'Topology', 'inventory', 220, 210, 120, 'data'), ('c', 'Correlate', 'root cause', 220, 70, 120, 'model'),
           ('r', 'Runbook', 'proposed fix', 390, 130, 130, 'process'), ('k', 'Risk gate', 'level', 550, 130, 120, 'decision'), ('x', 'Execute', 'and verify', 710, 60, 120, 'output'), ('o', 'Operator', 'approve', 710, 200, 120, 'risk')],
          [('a', 'c'), ('t', 'c', ", dashed: true"), ('c', 'r'), ('r', 'k'), ('k', 'x', ", label: 'low'"), ('k', 'o', ", label: 'other'"), ('o', 'x', ", dashed: true")],
          [('Correlate', 'Topology turns many alarms into one root cause.', ['a', 't', 'c'], ['a>c', 't>c']),
           ('Propose', 'A runbook action for that root cause.', ['r'], ['c>r']),
           ('Gate by risk', 'Low-risk approved actions run; others go to an operator.', ['k', 'o'], ['r>k', 'k>o']),
           ('Execute and verify', 'Check alarms clear; roll back if not.', ['x'], ['k>x', 'o>x'])]),
  ex_title='five alarms, two causes',
  example='''Five alarms arrive. Topology shows cells 101–103 sit under **agg-sw-3**, which also reports link loss, so one root cause explains four alarms. A **port restart** on agg-sw-3 is low risk and in the runbook, so it runs autonomously (L4). The latency alarm on cell-201 gets **rebalance traffic**, a medium-risk action that waits for operator approval (L3).''',
  nb=NB + '16-3-1-alarm-correlation-closed-loop.ipynb', nb_min=15, nb_title='Alarm correlation and a governed closed loop',
  nb_text='You will correlate an alarm storm to root causes using topology and gate each fix by risk. Then add a core router alarm.',
  mistakes=[('Automating every fix.', 'a bad action spreads an outage.', 'gate by risk; start with low-risk runbooks.'),
            ('Correlation without topology.', 'symptoms treated as causes.', 'keep inventory and topology accurate.'),
            ('No verification step.', 'actions “succeed” while customers stay down.', 'verify recovery and roll back.')],
  uc=dict(telecom=[('Mobile RAN operations', 'Thousands of cell alarms daily.', 'Correlation groups storms into incidents; low-risk fixes run automatically, others go to the NOC.', 'Multi-vendor alarms need normalization.'),
                   ('Energy saving', 'Cells ran at full power overnight.', 'An agent switches capacity layers off at low load and back on before demand rises.', 'Coverage must not drop for emergency calls.')],
          finance=[('IT incident management', 'Bank IT saw alert storms during outages.', 'Same topology-aware correlation and risk-gated runbooks for payments infrastructure.', 'Change freezes during trading hours.')]),
  comparison=ct(['L2-L3 operations', 'L4 in a domain'], [
      ('Who acts', ['Operators, with system suggestions', 'System acts on intent; people supervise'], True),
      ('Scope', ['Many tasks', 'Specific domains and scenarios first'], False),
      ('Prerequisites', ['Monitoring', 'Accurate topology, runbooks, verification, rollback'], True)],
      'Level 4 is reached domain by domain, on top of good data and governed actions.'),
  quiz=[('Why correlate alarms with topology?', ['Fewer screens', 'To find the root cause and suppress symptom alarms', 'Billing', 'Marketing'], 1, 'Parents explain children.'),
        ('What characterizes TM Forum Level 4?', ['Fully manual', 'Networks reason and act on intent with minimal human involvement, in defined domains', 'No monitoring', 'Only dashboards'], 1, 'Level 5 is full autonomy.'),
        ('Which action may run without approval?', ['Any', 'Low-risk, approved runbook actions', 'Core reroutes', 'None ever'], 1, 'Risk gate.'),
        ('In the notebook, how many alarms did agg-sw-3 explain?', ['One', 'Four', 'Five', 'None'], 1, 'Three cells plus itself.'),
        ('What must follow an automated fix?', ['Nothing', 'Verification and rollback if needed', 'A press release', 'Billing'], 1, 'Close the loop.')],
  takeaways=['Topology finds root causes.', 'Gate actions by risk.', 'Verify and roll back.'],
  deeper='autonomous networks, intents and measurement',
  deeper_md=f'''### Autonomous networks

TM Forum’s framework defines Levels 0–5 and evaluates autonomy per scenario. Catalyst projects in 2026 demonstrated Level 4 use cases with agentic AI (for example, cross-domain fault management), and operators have had specific scenarios validated at Level 4, such as RAN energy efficiency.

### Intent

Intent-based operations express goals (“keep latency under 20 ms for this slice”) rather than steps; agents translate intents into actions (16.3.6).

### Measurement

Report MTTR, incidents auto-resolved, false-action rate and customer minutes lost. NGMN and TM Forum both stress grounding autonomy in standard architecture (ODA) and APIs.

{S(TMF, ('TM Forum: Agentic NOC Catalyst', 'https://inform.tmforum.org/research-and-analysis/proofs-of-concept/agentic-noc-ai-native-operations-for-the-autonomous-telco'), ('NGMN: Agentic AI for autonomous mobile networks', 'https://www.ngmn.org/wp-content/uploads/2608_NGMN_Network-Automation-and-Autonomy-Phase-III_v1.0.pdf'))}'''),

W('16.3.2', 'Customer Care', ['telecom', 'customer-care', 'containment', 'escalation'], ['10.6', '15.5'],
  level='Intermediate', minutes=12, hands=10,
  summary='Telecom care agents explain bills, add services and diagnose outages through account and network APIs, verify identity before changes and escalate high-risk requests such as SIM swaps to people.',
  objectives=['Route requests by intent', 'Perform account actions through APIs with verification', 'Decide which requests always go to people', 'Measure containment together with satisfaction'],
  minute=['Most telecom contacts are routine: **bills, add-ons, outages, plan changes**. Agents can resolve them through account and network APIs.',
          '**Verify identity** before changes; keep **SIM swaps, cancellations and vulnerable customers** with trained people.',
          'Measure **containment and satisfaction together**; containment alone rewards trapping customers.'],
  why="Operators handle millions of contacts a month. Agents that actually resolve routine requests cut cost and wait times, while bad ones push frustrated customers to churn and expose them to fraud.",
  idea='''### Routing and actions

Classify intent; for each intent, call the right tools (billing, product catalog, order, network status) with the customer’s verified identity; confirm changes in plain language.

### Always-human list

| Request | Why |
| --- | --- |
| SIM swap or port-out | Common fraud route for account takeover |
| Cancellation | Retention and consent |
| Vulnerable customers | Duty of care |
| Unclear intent after two tries | Avoid loops |

### Network-aware answers

For “my internet is down”, check outage data first; a confirmed outage gets an honest estimate rather than troubleshooting scripts.

Step through a contact.''',
  flow=fd('A care contact',
          [('c', 'Customer', 'chat or voice', 80, 130, 120, 'input'), ('i', 'Intent', 'classify', 230, 130, 100, 'model'), ('v', 'Verify', 'identity', 370, 130, 100, 'risk'),
           ('h', 'High risk?', '', 510, 130, 110, 'decision'), ('t', 'Tools', 'billing, orders, network', 680, 60, 170, 'process'), ('p', 'Person', 'specialist', 680, 200, 110, 'output')],
          [('c', 'i'), ('i', 'v'), ('v', 'h'), ('h', 't', ", label: 'no'"), ('h', 'p', ", label: 'yes'")],
          [('Understand', 'Classify what the customer wants.', ['c', 'i'], ['c>i']),
           ('Verify', 'Confirm identity before any change.', ['v'], ['i>v']),
           ('Check the list', 'SIM swaps, cancellations and unclear cases go to people.', ['h', 'p'], ['v>h', 'h>p']),
           ('Act through tools', 'Billing, orders and network status APIs.', ['t'], ['h>t'])]),
  ex_title='5,000 simulated contacts',
  example='''Across 5,000 simulated contacts, the agent resolves **63%**, asks for verification in about 2% and escalates the rest: SIM swaps (always), cancellations (retention specialists) and unclear requests. Confirming outages from network data before troubleshooting would raise both resolution and satisfaction.''',
  nb=NB + '16-3-2-care-agent-containment.ipynb', nb_min=10, nb_title='A customer-care agent: route, act, escalate',
  nb_text='You will route simulated contacts by intent, act or escalate and measure containment. Then make outage handling depend on network data.',
  mistakes=[('Optimizing containment alone.', 'customers trapped in loops, churn rises.', 'measure satisfaction and repeat contacts too.'),
            ('Agent-performed SIM swaps.', 'account takeover fraud.', 'strong verification by trained staff.'),
            ('Ignoring network status.', 'scripts for problems that are outages.', 'check outages first.')],
  uc=dict(telecom=[('Bill explanation', 'Bill-shock calls spiked after roaming.', 'The agent reads the bill and explains charges line by line, offering roaming add-ons.', 'Credits above a limit need approval.'),
                   ('Outage handling', 'Call volumes spiked during outages.', 'The agent confirms the outage from network data and gives updates proactively.', 'Do not promise restoration times you cannot meet.')],
          finance=[('Card servicing', 'Banks handle card freezes and disputes.', 'Same verify-then-act pattern; high-risk changes go to people.', 'Fraud teams own disputes.')]),
  comparison=ct(['Scripted bot', 'Tool-using care agent'], [
      ('Resolves', ['FAQ answers', 'Account actions through APIs'], True),
      ('Risk handling', ['Rarely', 'Verification and always-human list'], True),
      ('Network awareness', ['None', 'Outage and usage data'], False)],
      'Tools and guardrails make care agents useful and safe.'),
  quiz=[('What must happen before an account change?', ['Nothing', 'Identity verification', 'A survey', 'An outage check'], 1, 'Verify first.'),
        ('Why do SIM swaps go to people?', ['They are slow', 'They are a common route for account takeover fraud', 'Agents cannot type', 'Billing'], 1, 'Fraud risk.'),
        ('Why measure satisfaction with containment?', ['For fun', 'Containment alone can reward trapping customers', 'Regulators forbid containment', 'Cost'], 1, 'Balance.'),
        ('In the notebook, what was containment?', ['About 63%', 'About 10%', '100%', '0%'], 0, 'The rest escalated or verified.'),
        ('What should the agent check first for “internet down”?', ['The customer’s router color', 'Outage data', 'Their bill', 'Nothing'], 1, 'Network-aware.')],
  takeaways=['Verify, then act.', 'Keep an always-human list.', 'Measure satisfaction with containment.'],
  deeper='voice, vulnerable customers and measurement',
  deeper_md=f'''### Voice

Voice agents need low latency and clear handoff with context, so customers never repeat themselves. Disclose that the customer is talking to AI (EU AI Act Art. 50 from August 2026).

### Vulnerable customers

Signals such as distress, bereavement or financial hardship route to trained staff. Regulators in several markets expect fair treatment of vulnerable customers.

### Measurement

Track resolution (no repeat contact in 7 days), satisfaction, escalation quality and fraud incidents, by intent.'''),

W('16.3.3', 'Churn Prevention', ['telecom', 'churn', 'uplift', 'retention', 'experimentation'], ['15.11', '15.9'],
  level='Advanced', minutes=14, hands=15,
  summary='Churn agents decide who gets a retention offer. Ranking by churn risk wastes money on customers who would leave or stay anyway; ranking by uplift, measured with control groups, targets the persuadable.',
  objectives=['Explain the difference between churn risk and uplift', 'Compare targeting strategies by net value', 'Design experiments with control groups', 'Keep offers fair and explainable'],
  minute=['A churn model predicts **who will leave**; a retention campaign needs **who an offer will change**. These are different groups.',
          'Uplift modeling estimates the **effect of the offer** per customer, learned from randomized control groups.',
          'Agents can personalize offers and timing, within **budget, fairness and consent** rules.'],
  why="Retention budgets are large, and much of them is wasted on customers who were never going to leave or will leave regardless. Getting targeting right turns a cost center into measurable value.",
  idea='''### Four kinds of customers

| Type | Without offer | With offer | Worth targeting? |
| --- | --- | --- | --- |
| Persuadable | Leaves | Stays | Yes |
| Sure thing | Stays | Stays | No (wasted cost) |
| Lost cause | Leaves | Leaves | No |
| Do not disturb | Stays | Leaves | No (offer triggers churn) |

### Uplift

Randomize offers to a sample, learn the treatment effect by segment and target the highest expected uplift times customer value, minus offer cost.

### The agent’s role

Choose the offer and channel, time the contact, and write the message, within approved offer catalogs and budgets.

Step through a campaign.''',
  flow=fd('Targeting by uplift',
          [('c', 'Customers', 'base', 80, 130, 110, 'input'), ('x', 'Experiment', 'random offers', 230, 130, 130, 'process'), ('u', 'Uplift model', 'effect per customer', 400, 130, 160, 'model'),
           ('t', 'Target', 'value minus cost', 580, 130, 140, 'decision'), ('o', 'Offer', 'agent personalizes', 740, 60, 130, 'output'), ('h', 'Holdout', 'measure', 740, 200, 110, 'data')],
          [('c', 'x'), ('x', 'u'), ('u', 't'), ('t', 'o'), ('t', 'h'), ('h', 'u', ", dashed: true")],
          [('Experiment', 'Random offers reveal the true effect.', ['c', 'x'], ['c>x']),
           ('Model uplift', 'Effect of the offer by customer.', ['u'], ['x>u']),
           ('Target', 'Highest value-weighted uplift, minus cost.', ['t'], ['u>t']),
           ('Offer and measure', 'The agent personalizes; holdouts keep measuring.', ['o', 'h'], ['t>o', 't>h', 'h>u'])]),
  ex_title='risk versus uplift',
  example='''With 20,000 customers, a budget of 2,000 offers, 400 of value per saved customer and 30 per offer: targeting the **top 2,000 by churn risk loses 42,009** (many lost causes), while targeting the **top 2,000 by estimated uplift earns 69,475**.''',
  nb=NB + '16-3-3-churn-uplift-targeting.ipynb', nb_min=15, nb_title='Churn prevention: target who an offer will change',
  nb_text='You will compare targeting by churn risk with targeting by uplift and count net value. Then double the offer cost.',
  mistakes=[('Targeting by churn risk.', 'money spent on lost causes and sure things.', 'target by uplift.'),
            ('No control group.', 'impact claimed but unproven.', 'always keep a holdout.'),
            ('Offers that trigger churn.', 'reminding content customers to shop around.', 'watch for negative uplift segments.')],
  uc=dict(telecom=[('Contract renewal', 'Customers coming off contract churned.', 'Uplift-targeted offers before renewal dates, with holdouts per segment.', 'Offers must comply with consumer rules on fairness.'),
                   ('Broadband speed issues', 'Customers with poor speeds left.', 'The agent fixes the network issue first, then offers; fixing beat discounting.', 'Root causes beat offers.')],
          finance=[('Deposit retention', 'Banks lose deposits when rates rise.', 'Uplift targeting for rate offers, with control groups.', 'Price discrimination rules.')]),
  comparison=ct(['Rank by churn risk', 'Rank by uplift'], [
      ('Targets', ['Likely leavers', 'Persuadable customers'], True),
      ('Needs', ['Historical churn', 'Randomized experiments'], False),
      ('Notebook net value', ['−42,009', '+69,475'], True)],
      'Who will leave is not who you can keep.'),
  quiz=[('What does uplift measure?', ['Churn probability', 'The effect of an offer on a customer’s behavior', 'Revenue', 'Network speed'], 1, 'Treatment effect.'),
        ('Why not target the highest churn risk?', ['Illegal', 'Many will leave regardless, wasting offers', 'Too few', 'Too slow'], 1, 'Lost causes.'),
        ('How is uplift learned?', ['Guessing', 'From randomized offers with control groups', 'From surveys only', 'From prices'], 1, 'Experiments.'),
        ('What is a “do not disturb” customer?', ['Never contacted', 'Someone an offer makes more likely to leave', 'A VIP', 'A new customer'], 1, 'Negative uplift.'),
        ('In the notebook, which strategy made money?', ['Churn risk', 'Uplift', 'Both', 'Neither'], 1, '+69,475.')],
  takeaways=['Target the persuadable.', 'Keep holdouts.', 'Fix root causes first.'],
  deeper='uplift methods and fairness',
  deeper_md=f'''### Methods

Two-model (T-learner), transformed-outcome and causal forests estimate heterogeneous treatment effects; evaluate with Qini or uplift curves on held-out experiments.

### Fairness

Personalized pricing and offers can disadvantage groups; review offer allocation by segment and follow consumer protection rules (15.9).

### Measurement

Report incremental retained revenue against a holdout, not raw retention of contacted customers (15.11).'''),

W('16.3.4', 'Field Dispatch', ['telecom', 'field-service', 'dispatch', 'optimization'], ['10.6', '16.3.1'],
  level='Intermediate', minutes=12, hands=15,
  summary='Field-service agents assign jobs to technicians by skill, location and SLA, explain the plan in plain language and let dispatchers override, combining optimizers with local knowledge.',
  objectives=['Formulate dispatch as an assignment problem', 'Compare simple ordering rules by SLA misses and travel', 'Combine an optimizer with an explaining agent', 'Design dispatcher overrides and feedback'],
  minute=['Dispatch assigns jobs to technicians with the right **skills**, close enough to meet the **SLA**, with as little **travel** as possible.',
          'Optimizers solve the math; an agent **explains** plans, handles changes (sick technician, urgent outage) and talks to customers.',
          'Dispatchers **override** with local knowledge, and overrides become feedback.'],
  why="Truck rolls are one of an operator’s biggest operating costs, and missed appointments drive complaints. Better assignment saves money and keeps promises.",
  idea='''### The problem

Jobs have a skill, location, duration and SLA; technicians have skills, locations and schedules. Assign and sequence to minimize SLA misses and travel.

### Who does what

| Part | Tool |
| --- | --- |
| Assignment and routing | Optimizer (heuristics or solvers) |
| Explanations and changes | LLM agent calling the optimizer as a tool |
| Customer updates | Agent messages with arrival windows |
| Judgment | Dispatcher overrides |

### Avoid truck rolls

Before dispatch, run remote diagnostics (16.3.1); many issues can be fixed without a visit.

Step through a morning.''',
  flow=fd('Dispatch with an optimizer and an agent',
          [('j', 'Jobs', 'skill, SLA', 80, 130, 100, 'input'), ('r', 'Remote fix?', 'diagnostics', 220, 130, 130, 'decision'), ('o', 'Optimizer', 'assign, route', 390, 130, 130, 'process'),
           ('a', 'Agent', 'explain, adapt', 560, 130, 120, 'model'), ('d', 'Dispatcher', 'override', 720, 60, 120, 'risk'), ('c', 'Customer', 'arrival window', 720, 200, 130, 'output')],
          [('j', 'r'), ('r', 'o', ", label: 'no'"), ('o', 'a'), ('a', 'd'), ('a', 'c'), ('d', 'o', ", dashed: true")],
          [('Try remote first', 'Diagnostics may avoid a visit.', ['j', 'r'], ['j>r']),
           ('Optimize', 'Assign by skill, distance and SLA.', ['o'], ['r>o']),
           ('Explain and adapt', 'The agent explains the plan and replans on changes.', ['a'], ['o>a']),
           ('Override and inform', 'Dispatchers adjust; customers get windows.', ['d', 'c'], ['a>d', 'a>c', 'd>o'])]),
  ex_title='ordering by SLA',
  example='''Eighteen jobs, six technicians with two skills each. First come, first served leaves **6 SLA misses** and 394 km of travel. Serving the **tightest SLA first** removes all misses at 424 km. A real optimizer would also cut travel; the agent’s job is to explain trade-offs like this to the dispatcher.''',
  nb=NB + '16-3-4-field-dispatch.ipynb', nb_min=15, nb_title='Field dispatch: assign jobs by skill, distance and SLA',
  nb_text='You will assign jobs greedily and by SLA order and count misses and travel. Then add a technician with all skills.',
  mistakes=[('Letting an LLM do the math.', 'plausible but poor schedules.', 'optimizer as a tool; the agent explains.'),
            ('Ignoring overrides.', 'dispatchers stop trusting the system.', 'capture overrides as feedback.'),
            ('Dispatching fixable issues.', 'wasted truck rolls.', 'remote diagnostics first.')],
  uc=dict(telecom=[('Fiber installs', 'Installs missed windows when jobs overran.', 'The agent replans the day when a job overruns and messages affected customers.', 'Permits and access constraints.'),
                   ('Storm restoration', 'Outages after storms swamped crews.', 'Priority by customers affected and critical sites (hospitals) first.', 'Safety rules for crews.')],
          healthcare=[('Home-health visits', 'Nurses visit patients at home.', 'Same skill-location-window assignment with clinical priority.', 'Patient preferences and continuity of care.')]),
  comparison=ct(['Manual dispatch', 'Optimizer + agent + dispatcher'], [
      ('SLA misses', ['Higher', 'Lower'], True),
      ('Explanations', ['In the dispatcher’s head', 'Plain-language plan'], False),
      ('Local knowledge', ['Yes', 'Yes, via overrides'], True)],
      'Optimizers compute, agents explain and dispatchers decide.'),
  quiz=[('What does dispatch optimize?', ['Colors', 'SLA misses and travel given skills', 'Marketing', 'Billing'], 1, 'Assignment.'),
        ('What should do the scheduling math?', ['An LLM alone', 'An optimizer called as a tool', 'Guessing', 'Customers'], 1, 'Agent explains.'),
        ('In the notebook, what did SLA ordering achieve?', ['More misses', 'Zero misses with a bit more travel', 'Less travel and more misses', 'No change'], 1, '6 to 0.'),
        ('Why capture overrides?', ['Blame', 'They teach the system local knowledge', 'Billing', 'Legal'], 1, 'Feedback.'),
        ('What comes before dispatch?', ['Nothing', 'Remote diagnostics', 'Invoicing', 'Marketing'], 1, 'Avoid truck rolls.')],
  takeaways=['Optimize with a solver.', 'Explain with an agent.', 'Learn from overrides.'],
  deeper='solvers and measurement',
  deeper_md=f'''### Solvers

Vehicle routing with time windows is NP-hard; production systems use heuristics and solvers such as OR-Tools. The agent calls them as tools and translates constraints from natural language (“Maria can’t climb today”).

### Measurement

Track first-time fix rate, SLA attainment, travel per job, truck rolls avoided by remote fixes, and override rates by dispatcher.'''),

W('16.3.5', 'TM Forum & CAMARA', ['telecom', 'tm-forum', 'open-apis', 'camara', 'mcp'], ['12.6', '15.5'],
  level='Advanced', minutes=14, hands=15,
  summary='TM Forum Open APIs (product catalog, ordering, trouble tickets, service orders) and CAMARA network APIs (such as SIM swap) give agents standard, vendor-neutral tools; wrapped as MCP tools, every call gets identity and an audit trail.',
  objectives=['Name core TM Forum Open APIs and what they do', 'Wrap standard APIs as agent tools with audit logging', 'Use CAMARA network APIs such as SIM swap for fraud checks', 'Explain why standards make agents portable'],
  minute=['**TM Forum Open APIs** standardize BSS/OSS operations: product catalog (TMF620), product ordering (TMF622), trouble tickets (TMF621), service ordering (TMF641) and many more.',
          '**CAMARA** (a Linux Foundation project with GSMA support) standardizes **network APIs** exposed to developers, such as SIM swap, number verification and quality on demand.',
          'Wrapping these as **MCP tools** (12.6) gives agents portable tools with identity, permissions and audit logs.'],
  why="Telecom stacks are multi-vendor and complex. Agents that speak standard APIs work across vendors and operators, and standard network APIs let banks and others use operator signals against fraud.",
  idea='''### TM Forum Open APIs

| API | What it does |
| --- | --- |
| TMF620 Product Catalog | List offerings and prices |
| TMF622 Product Ordering | Create and track orders |
| TMF621 Trouble Ticket | Open and update tickets |
| TMF641 Service Ordering | Turn orders into service changes |
| TMF639 Resource Inventory | What equipment exists where |

They sit within TM Forum’s Open Digital Architecture (ODA), whose components expose these APIs.

### CAMARA

Network capabilities as simple APIs: **SIM Swap** (was the SIM changed recently?), **Number Verification**, **Device Location** (with consent) and **Quality on Demand**.

### As agent tools

Each API becomes a tool with a schema, scoped credentials (15.5) and an audit record per call.

Step through an order.''',
  flow=fd('Standard APIs as agent tools',
          [('ag', 'Agent', 'care or sales', 80, 130, 110, 'model'), ('m', 'MCP tools', 'scoped', 230, 130, 110, 'process'), ('s', 'SIM swap', 'CAMARA', 400, 50, 120, 'risk'),
           ('c', 'Catalog', 'TMF620', 400, 130, 110, 'data'), ('o', 'Order', 'TMF622', 400, 210, 110, 'data'), ('so', 'Service order', 'TMF641', 580, 210, 140, 'process'), ('au', 'Audit', 'every call', 580, 90, 120, 'output')],
          [('ag', 'm'), ('m', 's'), ('m', 'c'), ('m', 'o'), ('o', 'so'), ('m', 'au', ", dashed: true")],
          [('Agent calls tools', 'Standard APIs wrapped as MCP tools.', ['ag', 'm'], ['ag>m']),
           ('Check risk', 'SIM-swap check before high-value changes.', ['s'], ['m>s']),
           ('Order', 'Catalog lookup, then a product order.', ['c', 'o', 'so'], ['m>c', 'm>o', 'o>so']),
           ('Audit', 'Each call logged with identity and arguments.', ['au'], ['m>au'])]),
  ex_title='an order with a fraud check',
  example='''The agent lists offerings (TMF620), then checks SIM swap for two customers. **+15550001** had a swap 6 hours ago, so the high-value change is **blocked and routed to the fraud team**. **+15550002** has no recent swap, so the fiber order is created (TMF622, state acknowledged) and a trouble ticket is opened (TMF621). All five calls appear in the audit log.''',
  nb=NB + '16-3-5-tmf-and-camara-tools.ipynb', nb_min=15, nb_title='TM Forum Open APIs and CAMARA as agent tools',
  nb_text='You will wrap TM Forum-style APIs and a CAMARA-style SIM-swap check as audited tools and run an order. Then add a service-order tool.',
  mistakes=[('Custom APIs per vendor.', 'agents break when vendors change.', 'standard Open APIs and ODA components.'),
            ('Broad credentials.', 'an agent can change any account.', 'scoped tools and per-call identity.'),
            ('Skipping network signals.', 'account takeovers succeed.', 'SIM-swap checks before risky actions.')],
  uc=dict(telecom=[('Multi-vendor BSS', 'An operator ran two billing stacks after a merger.', 'Agents use TMF APIs so the same tools work on both.', 'Implementations vary in conformance.'),
                   ('Enterprise self-service', 'Business customers wanted bandwidth on demand.', 'Agents order capacity via TMF641 and Quality on Demand.', 'Pricing approval for large changes.')],
          finance=[('Bank fraud check', 'A bank saw account takeovers after SIM swaps.', 'Before high-value transfers it calls CAMARA SIM Swap through operator aggregators.', 'Coverage differs by country and operator.')]),
  comparison=ct(['Proprietary integrations', 'Open APIs as tools'], [
      ('Portability', ['Per vendor', 'Across vendors and operators'], True),
      ('Agent tooling', ['Custom per system', 'Reusable schemas'], False),
      ('Security', ['Varies', 'Scoped, audited per call'], True)],
      'Standards make agents portable and auditable.'),
  quiz=[('What does TMF622 do?', ['Catalog', 'Product ordering', 'Tickets', 'Inventory'], 1, 'Orders.'),
        ('What is CAMARA?', ['A billing system', 'An open project standardizing network APIs such as SIM swap', 'A phone brand', 'A TM Forum API number'], 1, 'Linux Foundation and GSMA.'),
        ('Why check SIM swap before a risky change?', ['Billing', 'A recent swap is a strong account-takeover signal', 'Speed', 'Marketing'], 1, 'Fraud.'),
        ('What does wrapping APIs as MCP tools add?', ['Nothing', 'Schemas, scoped identity and audit per call', 'Lower prices', 'Faster networks'], 1, '12.6.'),
        ('In the notebook, why was +15550001 blocked?', ['No credit', 'Recent SIM swap', 'Wrong product', 'Outage'], 1, '6 hours ago.')],
  takeaways=['Speak standard APIs.', 'Check network signals.', 'Audit every call.'],
  deeper='ODA, conformance and network API ecosystems',
  deeper_md=f'''### ODA

TM Forum’s Open Digital Architecture defines components (for example, product catalog management) that expose Open APIs. Agentic work at TM Forum in 2026 grounds autonomy scenarios in ODA components and APIs, and addresses agent interaction security.

### Conformance

Vendors certify API conformance; test the versions you use and pin them in tool schemas.

### Network APIs

CAMARA APIs reach developers through operators and aggregators (for example, GSMA Open Gateway). Use them with consent and data-minimization; location APIs need explicit user consent.'''),

W('16.3.6', 'Slices & SLAs', ['telecom', '5g', 'network-slicing', 'sla', 'intent'], ['16.3.1', '10.7'],
  level='Advanced', minutes=14, hands=15,
  summary='Network slices give customers dedicated virtual networks with SLAs. An agent forecasts SLA breaches, adds capacity early within guardrails that protect other slices, and escalates when limits are reached.',
  objectives=['Explain network slices and slice SLAs', 'Forecast a breach before it happens', 'Act within guardrails that protect shared capacity', 'Escalate and report when limits are hit'],
  minute=['5G **network slicing** runs several virtual networks on shared infrastructure, each with its own **SLA** (latency, throughput, reliability).',
          'An agent watches slice metrics, **forecasts breaches** and **reallocates capacity** before customers notice.',
          '**Guardrails** cap how much it can borrow from shared pools; at the cap it **escalates** rather than starving other slices.'],
  why="Slices are how operators sell guaranteed performance to enterprises, broadcasters and emergency services. SLA breaches cost penalties and trust; over-provisioning costs money. Intent-driven agents manage the balance.",
  idea='''### Intent and SLA

A customer intent (“broadcast-quality uplink at the stadium, latency under 20 ms”) becomes a slice with targets. The agent translates the intent into resource settings.

### Forecast, then act

| Step | Detail |
| --- | --- |
| Monitor | Latency, load, packet loss per slice |
| Forecast | Short-term trend, minutes ahead |
| Act | Add capacity from a shared pool |
| Guardrail | Max borrowing; protected slices untouched |
| Escalate | At the cap, notify operator and customer |

Queues mean latency rises sharply as load nears capacity, so acting early matters.

Step through an event.''',
  flow=fd('Guarding a slice SLA',
          [('i', 'Intent', 'latency < 20 ms', 80, 130, 120, 'input'), ('m', 'Monitor', 'slice metrics', 240, 130, 120, 'data'), ('f', 'Forecast', '10 min ahead', 400, 130, 120, 'model'),
           ('g', 'Within cap?', '', 560, 130, 110, 'decision'), ('a', 'Add capacity', 'shared pool', 720, 60, 130, 'process'), ('e', 'Escalate', 'operator', 720, 200, 110, 'risk')],
          [('i', 'm'), ('m', 'f'), ('f', 'g'), ('g', 'a', ", label: 'yes'"), ('g', 'e', ", label: 'no'"), ('a', 'm', ", dashed: true")],
          [('Set the intent', 'The SLA target for this slice.', ['i'], []),
           ('Monitor and forecast', 'Predict latency minutes ahead.', ['m', 'f'], ['i>m', 'm>f']),
           ('Act within limits', 'Borrow capacity up to the cap.', ['g', 'a'], ['f>g', 'g>a', 'a>m']),
           ('Escalate at the cap', 'Tell people instead of starving other slices.', ['e'], ['g>e'])]),
  ex_title='a stadium event',
  example='''Over 120 minutes of rising demand, without the agent the slice spends **98 minutes** over its 20 ms SLA. Forecasting ten minutes ahead and adding capacity in 5% steps cuts that to **43 minutes**. The agent reaches its **+30% borrowing cap** at minute 34; the remaining breaches are where it must escalate to the operator.''',
  nb=NB + '16-3-6-slice-sla-guard.ipynb', nb_min=15, nb_title='Network slices: predict SLA breaches and act within limits',
  nb_text='You will monitor a slice, forecast breaches and add capacity within a cap. Then lower the cap and decide what to tell the operator.',
  mistakes=[('Reacting after breaches.', 'latency spikes before capacity arrives.', 'forecast and act early.'),
            ('Unlimited borrowing.', 'one slice starves others.', 'caps and protected slices.'),
            ('Silent failure at the cap.', 'customers find out first.', 'escalate and report.')],
  uc=dict(telecom=[('Live broadcast slice', 'Broadcasters needed guaranteed uplink at events.', 'The agent pre-scales before kick-off from ticket data and forecasts during the event.', 'Emergency-service slices are never borrowed from.'),
                   ('Enterprise campus', 'A factory needed low-latency robotics traffic.', 'Intent-based slice with automated scaling and monthly SLA reports.', 'Penalty clauses need accurate measurement.')],
          healthcare=[('Ambulance connectivity', 'Paramedics streamed video to hospitals.', 'A priority slice with protected capacity and strict guardrails.', 'Life-critical: highest protection, no borrowing from it.')]),
  comparison=ct(['Static provisioning', 'Forecast-and-act agent'], [
      ('Breach minutes (notebook)', ['98 of 120', '43 of 120'], True),
      ('Cost', ['Over-provision or breach', 'Capacity when needed'], False),
      ('Protection of others', ['Fixed', 'Caps and protected slices'], True)],
      'Forecasting plus guardrails beats both over-provisioning and reacting.'),
  quiz=[('What is a network slice?', ['A billing plan', 'A virtual network with its own SLA on shared infrastructure', 'A phone', 'A cable'], 1, '5G.'),
        ('Why act before the breach?', ['Cost', 'Latency rises sharply near capacity', 'Billing', 'Regulation'], 1, 'Queues.'),
        ('What protects other slices?', ['Hope', 'Borrowing caps and protected slices', 'More marketing', 'Nothing'], 1, 'Guardrails.'),
        ('What happens at the cap?', ['Take more', 'Escalate to the operator', 'Shut down', 'Nothing'], 1, 'People decide.'),
        ('In the notebook, breach minutes fell from 98 to?', ['0', '43', '90', '120'], 1, 'With the agent.')],
  takeaways=['Forecast, then act.', 'Cap borrowing.', 'Escalate at the limit.'],
  deeper='slicing standards and intent',
  deeper_md=f'''### Standards

3GPP defines network slicing and slice management; TM Forum intent management APIs and the Autonomous Networks framework describe intent-driven operations. GSMA’s generic slice template (GST) lists slice attributes customers can request.

### Measurement

SLA reports need trusted measurement at the right points; agree methodology with customers before penalties apply.

### Safety

Slices for emergency services and critical infrastructure get the strictest guardrails; changes there should require human approval.'''),

W('16.4', 'Cross-Domain Patterns', ['cross-domain', 'patterns', 'lessons', 'platform'], ['16.1.1', '16.2.1', '16.3.1'],
  level='Advanced', minutes=12, hands=10,
  summary='The 15 domain agents in this phase share a small set of patterns: evidence trails, human review, deterministic limits, standard APIs, monitors and grounded citations. Build them once as platform capabilities and let domain teams focus on domain logic.',
  objectives=['Identify patterns that recur across finance, healthcare and telecom', 'Decide which to build once as platform capabilities', 'Apply lessons learned from regulated deployments', 'Plan the next domain agent faster'],
  minute=['Across 15 agents in three industries, **evidence trails** appear in all 15 and **human review** in 12.',
          'Deterministic limits, standard APIs and fairness or safety monitors appear in **every domain**; grounded citations matter wherever agents read documents.',
          'Build these **once**, as shared platform services (15.10), so each new domain agent is mostly domain logic.'],
  why="Teams that build each agent from scratch rebuild logging, review queues and guardrails every time. Teams that recognize the patterns ship the second and third agents in a fraction of the time, with better controls.",
  idea='''### The patterns

| Pattern | Finance | Healthcare | Telecom |
| --- | --- | --- | --- |
| Evidence trail | Case narratives, model records | Signed notes, packets | Audit of API calls |
| Human review | Declines, filings | Signing, denials | Medium-risk actions |
| Deterministic limits | Pre-trade checks | Criteria checks | Risk gates, caps |
| Standard APIs | Data feeds, CAMARA | FHIR | TMF, CAMARA |
| Monitors | Fairness | Safety, faithfulness | Satisfaction, SLA |
| Grounded citations | Research, investigations | Notes, packets, trials | Less common |

### Lessons learned

1. **Agents prepare; accountable people decide** where decisions affect people’s money, health or safety.
2. **Put limits outside the model.**
3. **Measure the error you fear** (wrong numbers, invented medications, starved slices), not only time saved.
4. **Map rules by activity** and reuse controls.
5. **Start narrow** and widen autonomy as evidence builds.

Step through the platform.''',
  flow=fd('Shared platform, domain agents',
          [('f', 'Finance', 'agents', 90, 50, 110, 'model'), ('h', 'Healthcare', 'agents', 90, 130, 120, 'model'), ('t', 'Telecom', 'agents', 90, 210, 110, 'model'),
           ('pl', 'Platform', 'shared services', 330, 130, 140, 'process'), ('ev', 'Evidence', 'logs, trails', 560, 40, 120, 'data'), ('hr', 'Review', 'queues', 560, 105, 110, 'risk'),
           ('li', 'Limits', 'policy engine', 560, 170, 130, 'decision'), ('mo', 'Monitors', 'quality, fairness', 560, 235, 150, 'output')],
          [('f', 'pl'), ('h', 'pl'), ('t', 'pl'), ('pl', 'ev'), ('pl', 'hr'), ('pl', 'li'), ('pl', 'mo')],
          [('Domain agents', 'Each industry builds its own logic.', ['f', 'h', 't'], []),
           ('One platform', 'They share common services.', ['pl'], ['f>pl', 'h>pl', 't>pl']),
           ('Evidence and review', 'Trails and review queues, built once.', ['ev', 'hr'], ['pl>ev', 'pl>hr']),
           ('Limits and monitors', 'Policy and quality monitoring, built once.', ['li', 'mo'], ['pl>li', 'pl>mo'])]),
  ex_title='counting the patterns',
  example='''Tagging the 15 agents in this phase by pattern: **evidence trail 15**, **human review 12**, **deterministic limits 8**, **standard APIs 7**, and grounded citations, monitors and forecast-then-act **5 each**. Five patterns appear in all three domains: deterministic limits, human review, evidence trail, standard APIs and fairness or safety monitors.''',
  nb=NB + '16-4-cross-domain-patterns.ipynb', nb_min=10, nb_title='Patterns that repeat across finance, healthcare and telecom',
  nb_text='You will tag the phase’s agents by pattern and find the ones every domain shares. Then add a pattern of your own.',
  mistakes=[('Rebuilding controls per agent.', 'slow delivery and inconsistent audits.', 'shared platform services.'),
            ('Copying a domain’s rules to another.', 'wrong obligations.', 'reuse patterns, re-map rules per domain.'),
            ('Starting with full autonomy.', 'early failures end the program.', 'start narrow, widen with evidence.')],
  uc=dict(finance=[('Second agent in a bank', 'After a research copilot, the bank built a surveillance agent.', 'It reused the logging, review queue and evaluation harness, cutting build time sharply.', 'Different model risk tier, different validation.')],
          healthcare=[('Health system AI platform', 'Scribe, prior-auth and coordination agents shared PHI controls.', 'One BAA-covered gateway, one audit store and one review tool.', 'Each still needs its own safety case.')],
          telecom=[('Operator agent platform', 'Care, AIOps and dispatch agents used TMF tools.', 'A shared MCP tool registry with scoped credentials and audit.', 'Tool versions must be managed centrally.')]),
  comparison=ct(['Agent by agent', 'Platform plus domain logic'], [
      ('Time to second agent', ['Same as the first', 'Much shorter'], True),
      ('Audit consistency', ['Varies', 'One standard'], True),
      ('Domain fit', ['High', 'High, with shared controls'], False)],
      'Patterns repeat; build them once.'),
  quiz=[('Which pattern appeared in all 15 agents?', ['Forecasting', 'Evidence trail', 'Uplift', 'Voice'], 1, '15 of 15.'),
        ('Where should limits live?', ['In prompts', 'Outside the model, in deterministic checks', 'In marketing', 'Nowhere'], 1, 'A lesson in every domain.'),
        ('What should be built once?', ['Domain logic', 'Shared services such as logging, review queues, limits and monitors', 'Every prompt', 'Nothing'], 1, 'Platform.'),
        ('What does “measure the error you fear” mean?', ['Ignore errors', 'Track the specific harmful failures, not just time saved', 'Measure speed only', 'Count users'], 1, 'Wrong numbers, invented meds.'),
        ('Why re-map rules per domain?', ['Fun', 'Obligations differ by activity and industry', 'They never differ', 'Cost'], 1, 'Patterns transfer; rules do not.')],
  takeaways=['Patterns repeat across industries.', 'Build controls once.', 'Agents prepare; people decide.'],
  deeper='turning patterns into a platform',
  deeper_md=f'''### Platform services

Map each pattern to a service in the reference architecture (15.10): evidence trail (tracing and audit store, 15.3), human review (review queues with SLAs, 10.6), limits (policy engine, 15.5), monitors (evaluation and drift, 18.1), standard APIs (MCP tool registry, 12.6).

### Roadmap

Start with one high-value, narrow agent per domain; extract shared services as you build the second; measure delivery time and control coverage.

### Capstones

Phase 18 turns these patterns into capstone projects you can build end to end.'''),

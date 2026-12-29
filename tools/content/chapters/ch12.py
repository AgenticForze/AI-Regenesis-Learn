import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from mkch import write, fd
D = 'phase-12-frameworks-protocols-deep-dive.html'
P = WORK + '/new/12-agentic-frameworks-protocols-deep-dive/'
F = '/docs/agentic-frameworks-landscape/'
M = '/docs/multi-agent-systems/'
write(P + '12-1-framework-landscape-recap-and-selection-criteria.mdx', dict(
    ch='12.1', deck=D, n=4, level='Advanced', minutes=15, hands=15,
    summary='Choosing an agent framework you can defend: maturity and release-health signals, ecosystem and governance, total cost of ownership, regulated-industry requirements, and a reproducible weighted scorecard.',
    prereqs=[('9.6 Picking a starting point', F + '9-6-how-to-pick-a-starting-framework-for-your-first-project'), ('11.7 Frameworks on five dimensions', M + '11-7-multi-agent-orchestration-frameworks-compared')],
    objectives=['Read maturity and release-health signals', 'Estimate total cost of ownership for self-hosted and managed options', 'Add regulated-industry requirements to the criteria', 'Produce a documented, reproducible weighted decision'],
    minute=['9.6 gives a quick starting point; 11.7 verifies capabilities. This chapter turns both into a **decision you can defend** in a budget or risk review.',
            'Add four lenses: **maturity** (release history, stars, commits), **ecosystem and governance**, **total cost of ownership**, and **regulated-industry needs** (isolation, BAAs, residency, audit).',
            'Score with **explicit weights** for your team. Different teams rightly reach different answers from the same facts.'],
    why="A framework commitment lasts years and touches security, procurement and model-risk reviews. Teams that pick by popularity or a demo end up re-platforming; teams with a documented, weighted decision can explain it, revisit it when facts change, and pass review.",
    idea='''### Four lenses beyond capability

| Lens | What to check (as of September 2026) |
| --- | --- |
| **Maturity** | Release history (Microsoft Agent Framework: RC Feb 2026, 1.0 GA Apr 2026), stars and commits, what happened to predecessors (AutoGen and Semantic Kernel moved to maintenance) |
| **Ecosystem and governance** | Integrations, community, who controls the roadmap, protocol support (MCP, A2A) |
| **Total cost of ownership** | Engineering ramp and maintenance for self-hosting vs platform fees that grow with usage |
| **Regulated needs** | Network isolation, BAAs for health data, data residency, audit logging, model-risk documentation |

### Lock-in is not uniform

Orchestration logic (your graphs, crews and agents) is the most expensive layer to leave; observability is the cheapest to swap. A common hybrid: self-host the orchestration, buy managed observability.

### A reproducible scorecard

Pick dimensions, set **weights that sum to 1** for your team, score each option 1 to 5 **with cited evidence**, and keep the record. When facts change, re-run it.

Step through a decision.''',
    flow=fd('From starting point to a defensible decision',
            [('q', '9.6 questions', 'starting point', 100, 60, 160, 'data'), ('c', '11.7 capabilities', 'verified', 100, 210, 170, 'data'),
             ('l', 'Four lenses', 'maturity, ecosystem, TCO, regulated', 360, 130, 260, 'process'), ('w', 'Weights', 'for this team', 600, 60, 140, 'decision'),
             ('s', 'Scorecard', 'cited scores', 600, 210, 150, 'model'), ('r', 'Decision record', 'revisit when facts change', 760, 130, 190, 'output')],
            [('q', 'l'), ('c', 'l'), ('l', 'w'), ('l', 's'), ('w', 'r'), ('s', 'r')],
            [('Start from what you have', 'The four starting questions (9.6) and verified capabilities (11.7).', ['q', 'c'], []),
             ('Apply four lenses', 'Maturity, ecosystem and governance, total cost of ownership, regulated needs.', ['l'], ['q>l', 'c>l']),
             ('Weight and score', 'Weights reflect this team; every score cites its evidence.', ['w', 's'], ['l>w', 'l>s']),
             ('Keep the record', 'A documented decision you can defend and re-run when facts change.', ['r'], ['w>r', 's>r'])], w=870),
    ex_title='a healthcare payer vs a fintech, same facts',
    example='''A healthcare payer on Azure, with health data in scope and several agents from day one, weights multi-agent maturity 0.30, isolation 0.30, Azure fit 0.20, maturity 0.10 and iteration speed 0.10:

| Framework | Payer score | Fintech score |
| --- | --- | --- |
| Microsoft Agent Framework | **4.70** | 3.80 |
| LangGraph | 4.10 | 3.80 |
| CrewAI | 4.00 | **4.70** |
| OpenAI Agents SDK | 2.50 | 3.80 |

A cloud-neutral fintech building one agent fast (iteration speed 0.50) gets a different winner from the **same scores**.

**Three-year cost (illustrative):** self-hosting about 80,500 in year 1 then 50,000 a year (180,500 total); managed fees of 60,000 growing 35% a year with usage (250,350 total).''',
    nb='notebooks/phase-12/12-1-framework-selection-scorecard.ipynb', nb_min=15, nb_title='A reproducible framework scorecard',
    nb_text='You will score four frameworks for two teams, see the ranking change with the weights, and model three-year cost. Then add a dimension of your own.',
    mistakes=[('Choosing by stars or a demo.', 'a framework that fails security or cost review later.', 'apply all four lenses with documented evidence.'),
              ('Hidden weights.', 'decisions nobody can explain or revisit.', 'write weights down and make them sum to 1.'),
              ('Ignoring growth in managed fees.', 'a pricing cliff after a successful pilot.', 'model cost at three times today’s usage.')],
    uc='finance=1 healthcare=1',
    quiz=[('What does this chapter add to 9.6 and 11.7?', ['A new framework', 'A documented, weighted decision across four more lenses', 'A benchmark', 'A protocol'], 1, 'Defensible, not just quick.'),
          ('Which layer is usually most expensive to leave?', ['Observability', 'Orchestration logic', 'Logging', 'Dashboards'], 1, 'Your graphs and agents encode business logic.'),
          ('Why must weights be documented?', ['For style', 'Different teams rightly reach different answers', 'Law requires 1.0', 'They don’t matter'], 1, 'The weights are the decision.'),
          ('In the notebook, which framework led for the payer?', ['LangGraph', 'CrewAI', 'Microsoft Agent Framework', 'OpenAI Agents SDK'], 2, 'Azure fit and isolation weighted heavily.'),
          ('What does a regulated buyer add?', ['Nothing', 'Isolation, BAAs, residency, audit and model-risk documentation', 'Only price', 'Only speed'], 1, 'These can be deciding factors.')],
    takeaways=['Four lenses: maturity, ecosystem, cost, regulation.', 'Explicit weights, cited scores.', 'Keep and re-run the record.'],
    next='Back to the [course overview](/docs/intro), or continue with the planned Phase 12 chapters as they are published.',
    deeper='maturity signals, ecosystem and governance, total cost of ownership, regulated-industry considerations and the full scoring script'))

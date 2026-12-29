import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from mkch import write, fd
import json
js = lambda s: json.dumps(s, ensure_ascii=False)


def _fm(title, label, pos, ch, pre, tags):
    return (f'title: {js(title)}\nsidebar_label: {js(label)}\nsidebar_position: {pos}\nphase: 12\nchapter: "{ch}"\n'
            f'prerequisites: {js(pre)}\ntags: {js(tags)}\n')


def ct(cols, rows, caption):
    r = ',\n'.join('    {aspect: %s, values: [%s]%s}' % (js(a), ', '.join(js(v) for v in vals), ', decisive: true' if dec else '') for a, vals, dec in rows)
    return '<ComparisonTable\n  columns={[%s]}\n  rows={[\n%s,\n  ]}\n  caption=%s\n/>' % (', '.join(js(c) for c in cols), r, js(caption))


D = 'phase-18-production-evals-fde.html'
P = ROOT + '/docs/18-capstones-and-contributing/'
NB = 'notebooks/phase-18/'


def fm(*a):
    return _fm(*a).replace('phase: 12', 'phase: 18')


write(P + '18-1-evals-measuring-ai-systems-you-can-trust.mdx', dict(
    fm=fm('Evals: Measuring AI Systems You Can Trust', '18.1 Evals', 2, '18.1', ['1.6', '6.8', '18.0'], ['evals', 'evaluation', 'llm-as-judge', 'agents', 'regression-testing', 'production']),
    ch='18.1', deck=D, n=10, level='Intermediate', minutes=20, hands=20,
    summary='How to build evaluations for LLM apps and agents: tasks, trials, graders and transcripts; code-based, model-based and human grading; pass@k and pass^k; calibrating LLM judges; offline and online evals; and gating releases in CI.',
    prereqs=[('1.6 Evaluation metrics', '/docs/ai-ml-foundations/1-6-evaluation-metrics'), ('6.8 Evaluating RAG', '/docs/rag-knowledge-systems/6-8-evaluating-rag-systems'), ('18.0 Foundation to Production Ready', '/docs/capstones-and-contributing/18-0-foundations-to-production-the-complete-journey')],
    objectives=['Write eval tasks with clear success criteria', 'Choose code, model or human graders for each criterion', 'Run several trials and report pass@k and pass^k', 'Calibrate an LLM judge and gate releases on evals'],
    minute=['An **eval** gives an AI system an input and applies **grading logic** to what it does. For agents, grade the **outcome** (the final state) and the **transcript** (the steps), not just the last message.',
            'Use **code graders** where you can, **model graders** (LLM-as-judge with a rubric) for judgment calls, and **people** to calibrate both.',
            'Agents vary run to run: run each task several times. **pass^k** (every run succeeds) is what users feel; **pass@k** (at least one succeeds) flatters.'],
    why="Every row of the production checklist depends on being able to measure whether a change made things better or worse. Without evals, teams find problems in production, fix one and break another. In banks and hospitals, evals are also the evidence that model-risk, compliance and clinical reviewers ask for before anything ships.",
    idea='''### The vocabulary

| Term | Meaning | Claims-agent example |
| --- | --- | --- |
| **Task** | One test case: input plus success criteria | “Claim C-3, 7,500: must end pending approval” |
| **Trial** | One run of a task (agents are non-deterministic, so run several) | 4 trials of C-3 |
| **Transcript** | Everything the system did: messages, tool calls, results | get_policy → get_claim → request_approval |
| **Outcome** | The final state of the world | Case status = pending_approval |
| **Grader** | Logic that scores one aspect | “Required tools called, in order” |
| **Harness** | Runs tasks and trials, records transcripts, aggregates scores | The notebook’s `evaluate()` |

### Three kinds of grader

| Grader | Good for | Watch out for |
| --- | --- | --- |
| **Code-based** | Exact outcomes, schemas, tool order, budgets | Brittle when several paths are valid |
| **Model-based** (LLM-as-judge) | Tone, faithfulness, rubric criteria | Bias (verbosity, position); must be calibrated |
| **Human** | Ground truth, edge cases, calibrating judges | Slow and costly; needs clear guidelines |

### Capability and regression evals

**Capability evals** ask “can it do this at all?” and start with low pass rates. **Regression evals** ask “can it still do this?” and should stay near 100%. As a capability is mastered, its tasks graduate into the regression suite.

### Offline and online

**Offline** evals run before release on a fixed set. **Online** evals score live traffic (sampled traces, user feedback, production metrics). Production failures become new offline tasks: that loop is how the suite grows.

Step through a harness.''',
    flow=fd('An eval harness for an agent',
            [('t', 'Tasks', 'inputs + criteria', 100, 130, 150, 'data'), ('a', 'Agent', 'k trials each', 290, 130, 140, 'model'),
             ('tr', 'Transcripts', 'outcome + steps', 480, 130, 160, 'data'), ('g', 'Graders', 'code · judge · human', 690, 60, 200, 'process'),
             ('gate', 'Release gate', 'bar + no regressions', 690, 210, 200, 'decision')],
            [('t', 'a'), ('a', 'tr'), ('tr', 'g'), ('g', 'gate'), ('gate', 't', ", dashed: true, label: 'new failures'")],
            [('Write tasks', 'Each task has an input and what success means, including hard and adversarial cases.', ['t'], []),
             ('Run trials', 'Run each task several times; record every transcript.', ['a', 'tr'], ['t>a', 'a>tr']),
             ('Grade', 'Code checks outcomes and tool order; a calibrated judge scores the reply.', ['g'], ['tr>g']),
             ('Gate and grow', 'Ship only above the bar with no regressions; add new failures as tasks.', ['gate'], ['g>gate', 'gate>t'])], w=820),
    ex_title='a claims agent, a baseline and a candidate',
    example='''The notebook evaluates a non-deterministic claims agent on 10 tasks, 4 trials each.

| Version | pass@1 | pass@4 | pass^4 |
| --- | --- | --- | --- |
| v1 (baseline) | 60% | **100%** | **50%** |
| v2 (candidate) | 100% | 100% | 70% |

pass@4 says both are perfect; pass^4 shows that v1 fails half the tasks at least once. Reading v1’s transcripts finds the causes: **6** runs skipped the policy lookup and **4** paid a claim that needed approval.

The rubric grader agreed with people **85%** of the time (Cohen’s kappa **0.63**) and passed 2 replies people rejected, so it needs calibrating before it can gate. The release gate **blocks** v2: pass^4 is 70% against an 80% bar, and task C-1, which v1 passed every time, now fails once.''',
    nb=NB + '18-1-agent-eval-harness.ipynb', nb_min=20, nb_title='An evaluation harness for an agent',
    nb_text='You will write tasks, grade outcomes, trajectories and replies, compare pass@k with pass^k, check a grader against human labels and gate a release. Then raise the bar and add an adversarial task.',
    mistakes=[('Grading only the final message.', 'an agent that says “refund issued” but never issued it passes.', 'grade the outcome in the system of record, and the transcript.'),
              ('One run per task.', 'flaky behavior hides behind a lucky pass.', 'run 3–5 trials and report pass^k.'),
              ('Trusting an uncalibrated judge.', 'scores drift from what people would say.', 'compare with human labels; recalibrate when agreement drops.'),
              ('Over-specifying the path.', 'valid new solutions fail the eval.', 'check required steps and outcomes, not one exact sequence.'),
              ('A suite that never grows.', 'the same production failures return.', 'turn every incident into a regression task.')],
    uc=dict(finance=[('Evals as model-risk evidence', 'A bank’s model-risk team would not approve a complaints-classification agent without evidence of accuracy and stability.', 'The team built 600 tasks from historic complaints, graded outcomes with code and explanations with a calibrated judge, ran five trials each and reported pass^5 per product line in the validation pack.', 'A single overall number can hide a product line where the agent misroutes regulated complaints.')],
            healthcare=[('Clinician-calibrated grading', 'A hospital’s discharge-summary assistant needed a quality score clinicians would trust.', 'Clinicians labeled 200 summaries against a rubric; the LLM judge was tuned until its agreement with them was high, then used for every release, with clinicians re-checking a sample monthly.', 'If the judge is never re-checked, a model update can shift its scores without anyone noticing.')]),
    comparison=ct(['Code grader', 'Model grader (LLM-as-judge)', 'Human grader'], [
        ('Speed and cost', ['Instant, near free', 'Seconds, cents per item', 'Minutes, expensive'], False),
        ('Best for', ['Outcomes, schemas, tool order, budgets', 'Faithfulness, tone, rubric criteria', 'Ground truth, edge cases'], True),
        ('Main risk', ['Brittle to valid alternatives', 'Bias and drift', 'Inconsistency between people'], False),
        ('Role in CI', ['Blocking gate on every change', 'Nightly or pre-release suite', 'Calibration and audits'], True)],
        'Combine all three: code where possible, judges where needed, people to keep both honest.'),
    quiz=[('What is the difference between a transcript and an outcome?', ['None', 'The transcript is what the agent did; the outcome is the final state of the world', 'The outcome is the last message', 'The transcript is the score'], 1, 'Grade both.'),
          ('An agent passes 4 trials of a task 3 times. Does it pass pass@4 and pass^4?', ['Both', 'pass@4 yes, pass^4 no', 'pass^4 yes, pass@4 no', 'Neither'], 1, 'pass^k needs every trial to pass.'),
          ('When should you use a code grader?', ['Never', 'When success can be checked exactly, such as an end state or tool order', 'Only for tone', 'Only in production'], 1, 'Fast, cheap and deterministic.'),
          ('In the notebook, why was v2 blocked?', ['It was slower', 'pass^4 was below the bar and one task regressed', 'The judge crashed', 'It skipped every tool'], 1, '70% against 80%, and C-1 regressed.'),
          ('What happens to a capability eval the system now masters?', ['Delete it', 'It graduates into the regression suite', 'Ignore it', 'Raise its temperature'], 1, 'It guards against backsliding.')],
    takeaways=['Tasks, trials, transcripts, outcomes, graders.', 'Code where possible, judges where needed, people to calibrate.', 'Report pass^k; gate releases; grow the suite from failures.'],
    next='[18.2 The Forward Deployed Engineer](./18-2-the-forward-deployed-engineer.mdx), the role that builds these evals inside customer environments.',
    deeper='designing tasks, grader patterns, judge calibration, statistics, online evals, tooling and regulated-industry notes',
    deeper_md='''### Designing tasks

- **Start from real requests.** Twenty to fifty tasks drawn from actual failures and user requests are enough to start; grow from there.
- **Write unambiguous success criteria.** Two experts should agree on whether a run passed. If they would not, the task (not the agent) needs fixing.
- **Include hard cases:** boundaries (exactly 5,000), adversarial inputs (prompt injection in a document), refusals that *should* happen and ones that should not.
- **Isolate the environment.** Each trial starts from a clean state, so one run cannot leak into another.
- **Balance** the suite across segments (products, languages, customer types), and report per segment.

### Grader patterns

Outcome checks against the system of record; schema and argument validation; trajectory checks (required tools present and in order, step and cost budgets, forbidden tools never called); and rubric judges with one criterion per question. Let a judge answer “unknown” when the evidence is insufficient. Avoid grading one exact path: agents often find valid alternatives.

### Calibrating LLM judges

Label a sample (at least 50 items, more for rare failure types) with people who follow written guidelines. Measure agreement with the judge, using a chance-corrected statistic such as Cohen’s kappa, and inspect the disagreements. Pin the judge model and prompt version, test for verbosity and position bias, and re-check on a schedule and after any model change.

### Statistics

Agents are non-deterministic, so a single run is a sample, not a measurement. Run several trials, report pass^k alongside pass@1, and report uncertainty (for example, a confidence interval) when comparing versions. Small differences on small suites are often noise; a nine-point “improvement” can come from a lucky path or a changed environment.

### Online evaluation

Sample production traces (12.8) and score them with the same graders; track user signals (escalations, corrections, thumbs-down); watch for drift in inputs and scores. Feed every confirmed failure back into the offline suite.

### Tooling

Many platforms support this workflow, including MLflow (3.x) with built-in judges and tracing, LangSmith, Arize Phoenix and AX, Langfuse, DeepEval, TruLens and the agentevals trajectory evaluators. The concepts in this chapter carry across all of them; choose by where your traces already live.

### Regulated industries

Evals are validation evidence. For model-risk management (for example, the Federal Reserve’s SR 11-7 in the US), keep the task set, grader versions, results and sign-offs. For clinical use, involve clinicians in rubric design and calibration, and keep evals that check for unsafe advice and missing escalation.

**Sources:** [Demystifying evals for AI agents (Anthropic, January 2026)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) · [Evaluating AI agents (DataCamp, September 2026)](https://www.datacamp.com/tutorial/evaluating-ai-agents) · [MLflow agent evaluation guide](https://mlflow.org/articles/tags/agent-evaluations/)'''))

write(P + '18-2-the-forward-deployed-engineer.mdx', dict(
    fm=fm('The Forward Deployed Engineer', '18.2 Forward Deployed Engineer', 3, '18.2', ['18.0', '18.1'], ['forward-deployed-engineer', 'fde', 'careers', 'deployment', 'production']),
    ch='18.2', deck=D, n=16, level='Intermediate', minutes=15, hands=15,
    summary='The forward deployed engineer (FDE): where the role came from, what FDEs do in an AI deployment from discovery to production, the skills it needs, how it differs from neighboring roles, and how to prepare for it.',
    prereqs=[('18.0 Foundation to Production Ready', '/docs/capstones-and-contributing/18-0-foundations-to-production-the-complete-journey'), ('18.1 Evals', '/docs/capstones-and-contributing/18-1-evals-measuring-ai-systems-you-can-trust')],
    objectives=['Explain what a forward deployed engineer does and why the role grew', 'Follow an engagement from discovery to production', 'Name the technical and customer skills it needs', 'Plan how to build those skills with this course'],
    minute=['A **forward deployed engineer** works inside a customer’s environment to get an AI system **into production and keep it there**: real data, real systems, real users.',
            'The role started at **Palantir**; AI labs and cloud providers adopted it as enterprise pilots stalled between demo and production.',
            'FDEs combine **engineering** (integration, agents, evals, operations) with **customer work** (discovery, business cases, change management), and feed what they learn back to the product.'],
    why="Many enterprise AI pilots never reach production, and the reason is rarely the model: it is messy data, undocumented workflows, legacy systems, missing evals and unclear ownership. FDEs are the people who close that gap, which is why AI companies, banks and health systems are hiring them, and why this course has aimed at exactly these skills.",
    idea='''### Where the role came from

Palantir created the forward deployed engineer role around two decades ago: engineers embedded with customers, writing production code against the customer’s real data. AI companies adopted the model as they moved into large enterprises. OpenAI formed an FDE team in 2024; Anthropic expanded its Applied AI group; Google Cloud and others are hiring for the same function, sometimes under other titles such as applied AI engineer.

### What FDEs actually do

| Stage | FDE work | Course chapters |
| --- | --- | --- |
| **Discover** | Map the workflow, data and systems; find where time and risk sit | 1.7, 18.0 |
| **Frame** | Pick the first use case by value, feasibility and risk; write the business case | 12.1, 18.0 |
| **Build** | Integrate with systems (MCP, APIs), build RAG and agents, add guardrails | 6, 8–12 |
| **Prove** | Build an eval suite with the customer’s experts; run a pilot on real cases | 18.1 |
| **Ship and run** | Tracing, budgets, approvals, on-call, documentation for risk and compliance | 10.6, 10.9, 12.8 |
| **Feed back** | Turn repeated custom work into product features | 18.2 notebook |

### How it differs from neighbors

A **solutions engineer** mostly helps sell and configure; a **consultant** advises and often hands over; a **product engineer** builds for many customers at once. An FDE **writes production code inside one customer’s environment and owns the outcome**, then brings patterns back to the product.

Step through an engagement.''',
    flow=fd('A forward deployed engagement',
            [('d', 'Discover', 'workflow, data, systems', 100, 130, 170, 'data'), ('f', 'Frame', 'value · feasibility · risk', 290, 130, 180, 'decision'),
             ('b', 'Build', 'integrate, RAG, agents', 480, 50, 170, 'process'), ('p', 'Prove', 'evals + pilot', 480, 210, 150, 'risk'),
             ('s', 'Ship and run', 'tracing, approvals', 690, 130, 170, 'output')],
            [('d', 'f'), ('f', 'b'), ('b', 'p'), ('p', 'b', ", dashed: true, label: 'fix'"), ('p', 's', ", label: 'gates pass'")],
            [('Discover', 'Sit with the people doing the work; map volumes, time, data and systems.', ['d'], []),
             ('Frame', 'Choose the first use case by value, feasibility and risk, with a business case the sponsor can check.', ['f'], ['d>f']),
             ('Build and prove', 'Build against real systems, then prove it with evals and a pilot; failures loop back into the build.', ['b', 'p'], ['f>b', 'b>p', 'p>b']),
             ('Ship and run', 'Go live only when every gate passes, then operate it and feed lessons back to the product.', ['s'], ['p>s'])], w=820),
    ex_title='an anti-money-laundering triage engagement',
    example='''The notebook follows an FDE at a bank (all figures illustrative).

| Stage | Result |
| --- | --- |
| Discover | 5 workflow steps scored; **alert triage** comes first (about 1,080 analyst hours a month saveable, feasibility 4/5, risk 3/5) |
| Frame | Value about 91,800 a month against 6,500 running cost; payback in about **1.4 months** |
| Prove | 400 historic cases: 91% agreement with analysts, p95 latency 6.2 s, cost 0.38 per case, 52% time saved, but **1 missed true alert**, so the pilot **fails** |
| Fix | The miss was a name-transliteration case; it becomes an eval task and the pilot is re-run |
| Feed back | Across four customers, three requests repeat (transliteration matching, core-system connector, analyst feedback buttons) and become **product features** |''',
    nb=NB + '18-2-fde-discovery-to-production.ipynb', nb_min=15, nb_title='A forward deployed engagement, end to end',
    nb_text='You will score workflow steps, estimate value, run a pilot gate and find product signals in a field log. Then change the pilot results and see the decision move.',
    mistakes=[('Leading with the model.', 'a clever demo nobody uses.', 'start from the workflow and its costs.'),
              ('Pilots without gates.', 'endless pilots that never ship.', 'agree pass criteria with the sponsor before building.'),
              ('Bespoke everything.', 'every customer becomes a one-off to maintain.', 'log custom work; productize what repeats.'),
              ('Ignoring change management.', 'a working system staff route around.', 'involve users early; train and measure adoption.')],
    uc=dict(finance=[('Embedded AML co-build', 'A financial-technology provider wanted an anti-money-laundering agent for its bank clients but had no in-house agent experience.', 'An AI lab embedded engineers with the provider’s team to co-design and build the agent against real case data, with evals built alongside the provider’s investigators.', 'Missed suspicious activity is the costliest error; recall on true alerts must be a hard gate.')],
            healthcare=[('Prior-authorization in a health system', 'A health system’s prior-authorization backlog kept growing, and an earlier pilot stalled after the demo.', 'An FDE mapped the real workflow, connected the EHR and payer portals, built evals with nurses and launched one service line first, with clinician sign-off on every submission.', 'Integration with clinical systems needs security review and PHI controls from day one, not at launch.')]),
    comparison=ct(['Forward deployed engineer', 'Solutions engineer', 'Consultant'], [
        ('Writes production code', ['Yes, in the customer’s environment', 'Demos and configuration', 'Sometimes; often hands over'], True),
        ('Owns', ['The production outcome', 'The technical sale', 'Recommendations and delivery plan'], True),
        ('Time with customer', ['Embedded for the deployment', 'Short engagements', 'Project-based'], False),
        ('Feeds back to product', ['Directly, as a core duty', 'Sometimes', 'Rarely'], False)],
        'The defining traits: production code, embedded with the customer, accountable for the outcome.'),
    quiz=[('Where did the forward deployed engineer role start?', ['OpenAI', 'Palantir', 'Google', 'IBM'], 1, 'About twenty years ago.'),
          ('What is an FDE mainly accountable for?', ['Closing the sale', 'Getting the system into production and keeping it there', 'Writing slides', 'Training models'], 1, 'The production outcome.'),
          ('Why do many enterprise AI pilots stall?', ['The models are too weak', 'Messy data, legacy systems, missing evals and unclear ownership', 'Too many GPUs', 'Users dislike AI'], 1, 'Rarely the model.'),
          ('In the notebook, why did the pilot fail?', ['Too slow', 'Too expensive', 'One missed true alert against a zero bar', 'Low agreement'], 2, 'Missed alerts are the costliest error.'),
          ('What happens to custom work that repeats across customers?', ['Ignore it', 'It becomes a product feature', 'Delete it', 'Charge more'], 1, 'Field to product.')],
    takeaways=['Embedded, production code, owns the outcome.', 'Discover, frame, build, prove, ship and run, feed back.', 'This course’s chapters map onto the FDE skill set.'],
    next='Capstone project briefs for each industry are next in this phase. Until then, revisit [18.0](./18-0-foundations-to-production-the-complete-journey.mdx) and pick one use case to take from discovery to a gated pilot.',
    deeper='the history, the market in 2026, the skill map, interviews and a learning plan',
    deeper_md='''### History

Palantir built its early government and commercial work around engineers embedded with customers, modeled on a forward-deployed unit stationed close to the action. The insight: enterprise data and workflows are messy, so shipping a working system requires engineers on site, writing code against reality.

### The market in 2026

Job postings for FDEs rose sharply from 2025. OpenAI set up its FDE team in 2024 and, in 2026, launched a separate deployment venture built around staffing enterprises with FDEs. Anthropic expanded its Applied AI team and embedded engineers with clients, for example co-building an anti-money-laundering agent with the financial-technology company FIS. Google Cloud and other cloud and services firms are hiring for the same function. Titles vary (forward deployed engineer, applied AI engineer, deployment engineer), so read the job description, not the title.

### The skill map

| Skill | What it looks like | Where in this course |
| --- | --- | --- |
| Discovery and framing | Workflow mapping, value and risk scoring, business cases | 1.7, 12.1, 18.0 |
| Integration | APIs, MCP servers, identity and permissions, data pipelines | 8.4, 12.6, 12.7 |
| LLM engineering | Prompting, RAG, structured outputs, fine-tuning decisions | 5, 6, 7 |
| Agents | Tool use, workflows, approvals, sandboxing | 8, 10, 11, 12 |
| Evaluation | Task design, graders, judge calibration, release gates | 18.1 |
| Operations | Tracing, budgets, incident response, rollback | 10.9, 12.8 |
| Governance | System cards, model risk, privacy, domain regulation | 1.9, 18.0 |
| Communication | Explaining trade-offs to executives and front-line staff | Every worked example |

### Interviews

Expect a coding exercise, a system-design problem set in a messy customer scenario (“their data is in three systems and a spreadsheet”), and a customer role-play: discovering requirements, pushing back on scope, explaining a failed pilot. Bring a portfolio project that went from problem to a measured result.

### A learning plan with this course

1. Pick one real workflow in finance or healthcare.
2. Map it and choose a first use case (18.0 notebook).
3. Build it with one framework from Phase 12, connected through one MCP server.
4. Write 30 eval tasks with someone who does the work, and gate a pilot (18.1).
5. Trace it, write a one-page system card, and present the result as a business case.

**Sources:** [Why OpenAI and Anthropic are hiring FDE teams (The New Stack, May 2026)](https://thenewstack.io/forward-deployed-engineers-ai/) · [FDE: AI’s hottest job (The New Stack)](https://thenewstack.io/forward-deployed-engineer-fde-openai-google/) · [Why forward-deployed engineers are in high demand (eWeek)](https://www.eweek.com/news/openai-anthropic-cohere-ai-hiring/)'''))

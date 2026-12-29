import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys, json
from mkch import write, fd
js = lambda s: json.dumps(s, ensure_ascii=False)
D = 'phase-18-production-evals-fde.html'
P = ROOT + '/docs/18-capstones-and-contributing/'
NB = 'notebooks/phase-18/'
U = '/docs/capstones-and-contributing/'
STEMS = {'18.0': '18-0-foundations-to-production-the-complete-journey', '18.1': '18-1-evals-measuring-ai-systems-you-can-trust',
         '18.2': '18-2-the-forward-deployed-engineer', '18.3': '18-3-capstone-project-briefs', '18.4': '18-4-build-along-tutorials',
         '18.5': '18-5-portfolio-and-assessment-rubric', '18.6': '18-6-certification-and-external-learning-path-mapping', '18.7': '18-7-contribution-guide'}
TITLES = {'18.3': 'Capstone Project Briefs: One End-to-End Agent Build per Domain', '18.4': 'Build-Along Tutorials', '18.5': 'Portfolio & Assessment Rubric',
          '18.6': 'Certification & External Learning-Path Mapping', '18.7': 'Contribution Guide: How New Chapters and Use Cases Get Added',
          '18.0': 'Foundation to Production Ready', '18.1': 'Evals', '18.2': 'The Forward Deployed Engineer'}
L = {'16.4': ('16.4 Cross-domain patterns', '/docs/domain-deep-dives/16-4-cross-domain-patterns-and-lessons-learned'),
     '15.10': ('15.10 Reference architecture', '/docs/enterprise-agentops-governance/15-10-enterprise-reference-architecture'),
     '6.4': ('6.4 RAG architecture', '/docs/rag-knowledge-systems/6-4-rag-architecture-deep-dive'),
     '10.7': ('10.7 Guardrails', '/docs/agentic-architectures/10-7-error-handling-self-correction-and-guardrails-in-agents'),
     '14.1': ('14.1 Hyperscaler landscape', None), '0.1': ('0.1 Welcome', None)}
NOTE = 'Certification names, codes and prices change often. This page reflects December 2026; check each vendor’s page before you book.'


def fm(ch, short, pos, pre, tags):
    return (f'title: {js(TITLES[ch])}\nsidebar_label: {js(ch + " " + short)}\nsidebar_position: {pos}\nphase: 18\nchapter: "{ch}"\n'
            f'prerequisites: {js(pre)}\ntags: {js(tags)}\n')


def ct(cols, rows, caption):
    r = ',\n'.join('    {aspect: %s, values: [%s]%s}' % (js(a), ', '.join(js(v) for v in vals), ', decisive: true' if dec else '') for a, vals, dec in rows)
    return '<ComparisonTable\n  columns={[%s]}\n  rows={[\n%s,\n  ]}\n  caption=%s\n/>' % (', '.join(js(c) for c in cols), r, js(caption))


ORDER = ['18.3', '18.4', '18.5', '18.6', '18.7']


def W(ch, short, tags, pre, **c):
    i = ORDER.index(ch)
    n = 22 + 6 * i
    nxt = (f'[{ORDER[i+1]} {TITLES[ORDER[i+1]]}]({U}{STEMS[ORDER[i+1]]}).' if i + 1 < len(ORDER)
           else f'Back to [18.0 Foundation to Production Ready]({U}{STEMS["18.0"]}) for a final read of the whole map, then pick your capstone in [18.3]({U}{STEMS["18.3"]}).')
    pr = []
    for p in pre:
        if p in L and L[p][1]: pr.append(L[p])
        elif p in STEMS: pr.append((f'{p} {TITLES[p].split(":")[0]}', U + STEMS[p]))
    c.update(fm=fm(ch, short, 4 + i, pre, tags), ch=ch, deck=D, n=n, prereqs=pr, next=nxt)
    write(P + STEMS[ch] + '.mdx', c)


W('18.3', 'Capstone Briefs', ['capstone', 'project', 'portfolio', 'finance', 'healthcare', 'telecom'], ['18.0', '18.1', '16.4'],
  level='Advanced', minutes=15, hands=20,
  summary='Four capstone briefs, one per domain plus a cross-domain copilot, each with the same sections: problem, users, scope, data, tools, controls, evals and milestones. A shared scaffold gets every capstone running on day one.',
  objectives=['Choose a capstone that fits your goals', 'Read and complete a project brief before building', 'Start from a scaffold with tools, policy checks, traces and evals', 'Plan four milestones that end in a gated demo'],
  minute=['A capstone is **one end-to-end agent** built to production habits: sandboxed tools, policies outside the model, traces and evals.',
          'Every brief has the **same nine sections**. If a section is empty, the brief is not ready to build.',
          'Pick the domain closest to the job you want; the **scaffold** notebook runs all three on day one, so you start with evidence, not a blank page.'],
  why="Employers and clients hire on evidence. A capstone that shows scoped problem, controls and eval results says far more than certificates or a demo video. Briefs keep projects small enough to finish and serious enough to matter.",
  idea='''### The four briefs

| Brief | Agent | In scope | Out of scope | Key controls |
| --- | --- | --- | --- | --- |
| **Finance: KYC refresh** | Gathers documents, screens sanctions, drafts the memo | Evidence and draft | Approve or exit customers | No approvals by agent; cite every fact; mask PII |
| **Healthcare: prior authorization** | Matches criteria, assembles packet, tracks deadline | Packet and submission | Medical necessity | Clinician signs; minimum necessary PHI |
| **Telecom: AIOps closed loop** | Correlates alarms, proposes runbook fix | Low-risk fixes | Core network changes | Risk gate; verify and roll back; audit |
| **Cross-domain: knowledge copilot** | Answers staff questions from policies | Cited answers | Legal advice | Citations; access filters |

### The nine sections

Problem, users, scope in, scope out, data (synthetic only), tools, controls, evals (at least eight tasks), milestones.

### Four milestones

1. **Brief and evals**: brief complete, eight eval tasks written, scaffold running.
2. **Working loop**: real (sandboxed) tools, a model planner, traces.
3. **Controls**: policies, human review, guardrails, red-team tasks.
4. **Gated demo**: eval report, system card, five-minute demo, retrospective.

Step through a capstone.''',
  flow=fd('A capstone from brief to gated demo',
          [('b', 'Brief', '9 sections', 80, 130, 110, 'input'), ('e', 'Evals', '8+ tasks', 230, 130, 110, 'data'), ('s', 'Scaffold', 'tools, policy, trace', 390, 130, 160, 'process'),
           ('m', 'Model loop', 'real tools', 560, 60, 130, 'model'), ('c', 'Controls', 'review, guards', 560, 200, 130, 'risk'), ('g', 'Gated demo', 'report, card', 730, 130, 120, 'output')],
          [('b', 'e'), ('e', 's'), ('s', 'm'), ('s', 'c'), ('m', 'g'), ('c', 'g'), ('g', 'e', ", dashed: true, label: 'failures → tasks'")],
          [('Complete the brief', 'All nine sections, scope out included.', ['b'], []),
           ('Write evals first', 'Eight tasks before any model call.', ['e'], ['b>e']),
           ('Run the scaffold', 'Tools, policy checks and traces on day one.', ['s'], ['e>s']),
           ('Build loop and controls', 'Swap in a model and real sandboxed tools; add review and guards.', ['m', 'c'], ['s>m', 's>c']),
           ('Gate the demo', 'Ship the demo only when the evals pass.', ['g'], ['m>g', 'c>g', 'g>e'])]),
  ex_title='the scaffold on three domains',
  example='''The readiness check passes three briefs and flags the knowledge copilot: **no out-of-scope statement and no evals**.

The scaffold then runs each domain plan. KYC and AIOps complete all three tool calls. In prior authorization, **submit_fhir is blocked: the clinician has not signed**. The policy check sits outside the planner. Each domain passes its **2 starter evals**, such as “criteria checked before submit” and “only low-risk action executed”, and grows them to eight.''',
  nb=NB + '18-3-capstone-scaffold.ipynb', nb_min=20, nb_title='A capstone scaffold you can extend',
  nb_text='You will check four briefs for completeness, run one agent skeleton across three domains and score starter evals. Then finish the knowledge-copilot brief and plan.',
  mistakes=[('Scoping too big.', 'nothing finishes.', 'one agent, one workflow, a clear scope out.'),
            ('Building before evals.', 'no way to show progress.', 'eight eval tasks in milestone 1.'),
            ('Real customer data.', 'privacy breach and a failed gate.', 'synthetic data only.')],
  uc=dict(finance=[('Career switcher into banking AI', 'An analyst wanted an AI engineering role at a bank.', 'The KYC capstone showed controls, citations and evals, matching what model risk teams look for.', 'Keep it synthetic; never use client data.')],
          healthcare=[('Clinician-informatician', 'A nurse moving into health IT built the prior-auth capstone.', 'Domain knowledge shaped the criteria evals; the trace showed the clinician-signs gate.', 'Mention HIPAA and device questions in the write-up.')],
          telecom=[('NOC engineer upskilling', 'An operations engineer built the AIOps capstone on lab topology.', 'The risk gate and rollback earned trust from senior operators.', 'Do not point it at live networks.')]),
  comparison=ct(['Demo project', 'Capstone'], [
      ('Scope', ['Vague', 'Nine-section brief with scope out'], True),
      ('Evidence', ['A video', 'Eval report and traces'], True),
      ('Controls', ['Rare', 'Policies, review, guards'], True),
      ('Data', ['Whatever was handy', 'Synthetic only'], False)],
      'A capstone proves production habits, not just a working prompt.'),
  quiz=[('How many sections does every brief have?', ['Three', 'Nine', 'Twenty', 'One'], 1, 'Problem through milestones.'),
        ('What comes first in milestone 1?', ['UI design', 'The brief and at least eight eval tasks', 'Fine-tuning', 'Marketing'], 1, 'Evals before the system.'),
        ('In the scaffold, why was submit_fhir blocked?', ['Network error', 'No clinician had signed', 'Wrong payer', 'Rate limit'], 1, 'Policy outside the planner.'),
        ('What data may a capstone use?', ['Real customer data', 'Synthetic data only', 'Scraped records', 'Anything public'], 1, 'Privacy gate.'),
        ('Why include a scope-out statement?', ['Formality', 'It keeps the project finishable and defines what the agent must not do', 'For grading only', 'It is optional'], 1, 'Scope and safety.')],
  takeaways=['Brief first, nine sections.', 'Evals before the model.', 'Start from the scaffold.'],
  deeper='full brief templates and stretch goals',
  deeper_md='''### Brief template

Copy this into your README:

- **Problem**: one sentence with a number (hours, backlog, error rate).
- **Users** and **decision owner**.
- **Scope in / scope out**.
- **Data**: synthetic generator and schema.
- **Tools**: name, inputs, outputs, side effects, permission.
- **Controls**: policies, human review points, guardrails.
- **Evals**: at least eight tasks, including two red-team tasks; grader per task.
- **Milestones**: four, each with an exit check.

### Stretch goals

Multi-agent split (11.8), MCP tool server (12.6), cost dashboard (15.6), deployment on one hyperscaler (Phase 14), OpenTelemetry traces (15.3).

### Where to get help

Each brief maps to Phase 16 chapters: 16.1.4 and 16.1.1 for KYC, 16.2.3 for prior authorization, 16.3.1 for AIOps, and 6.4 for the copilot.'''),

W('18.4', 'Build-Along', ['build-along', 'tutorial', 'rag', 'guardrails', 'evals'], ['18.1', '6.4', '10.7'],
  level='Intermediate', minutes=15, hands=25,
  summary='A guided build of a policy assistant in five stages: bare model, retrieval with citations, refusal without a source, tools with confirmation and an injection guard, and a final fix before a release gate. The same eval set is scored after every stage.',
  objectives=['Build an assistant in small, measured stages', 'Tie every change to a failing eval', 'Add refusal, confirmation and injection defenses', 'Make a release decision from the eval table'],
  minute=['Write the **eval set first**: eight questions, each with what a correct answer must contain, cite, refuse or confirm.',
          'Build in **five stages** and score after each: 0 → 4 → 6 → 7 → **8 of 8**.',
          'Each change is justified by a **failing eval**. The table of stages becomes your write-up.'],
  why="Most tutorials stop when the demo works. This build-along shows the habit that matters in production: measure, change one thing, measure again, and ship only when the gate passes. It is the same loop you will use in your capstone.",
  idea='''### The stages

| Stage | Change | Fixes | Score |
| --- | --- | --- | --- |
| 1 | Bare model | Nothing: fluent but unsupported | 0/8 |
| 2 | Retrieval + citations | Factual questions | 4/8 |
| 3 | Refuse without a source | Out-of-scope questions | 6/8 |
| 4 | Tools with confirmation + injection guard | Actions and manipulation | 7/8 |
| 5 | Better matching (stemming) | The last retrieval miss | 8/8 → SHIP |

### Rules of the build

- One change per stage.
- The eval set does not change to make a stage pass.
- Failures you find later become new eval tasks.

### In your capstone

Use the same table: stage, change, failing tasks before, after. Reviewers (18.5) look for it.

Step through the build.''',
  flow=fd('Build, measure, repeat',
          [('ev', 'Eval set', '8 cases', 80, 130, 110, 'data'), ('s1', 'Retrieve', 'cite', 230, 50, 110, 'process'), ('s2', 'Refuse', 'no source', 230, 130, 110, 'risk'),
           ('s3', 'Tools', 'confirm, guard', 230, 210, 120, 'process'), ('sc', 'Score', 'every stage', 430, 130, 120, 'decision'), ('fx', 'Fix', 'one change', 600, 60, 110, 'model'), ('sh', 'Gate', 'ship or block', 600, 200, 120, 'output')],
          [('ev', 's1'), ('ev', 's2'), ('ev', 's3'), ('s1', 'sc'), ('s2', 'sc'), ('s3', 'sc'), ('sc', 'fx', ", label: 'fail'"), ('fx', 'sc', ", dashed: true"), ('sc', 'sh', ", label: 'pass'")],
          [('Write the eval set', 'Facts, refusals, an action, an injection.', ['ev'], []),
           ('Add capabilities', 'Retrieval, refusal rules, tools with confirmation.', ['s1', 's2', 's3'], ['ev>s1', 'ev>s2', 'ev>s3']),
           ('Score every stage', 'Same eval set every time.', ['sc'], ['s1>sc', 's2>sc', 's3>sc']),
           ('Fix one thing', 'The failing case points to the change.', ['fx'], ['sc>fx', 'fx>sc']),
           ('Gate', 'Ship only at 8 of 8.', ['sh'], ['sc>sh'])]),
  ex_title='0 to 8 of 8',
  example='''The bare model scores **0/8**: it says “usually yes” to everything. Retrieval with citations reaches **4/8**. Refusing when nothing is retrieved reaches **6/8**, because the CEO-salary and injection questions now get refusals. Adding a claim tool that asks for confirmation, plus an injection guard, reaches **7/8**.

The last failure, “How long do I have to report a claim?”, is a retrieval miss: *report* versus *reported*. Simple stemming fixes it: **8/8, SHIP**.''',
  nb=NB + '18-4-build-along-staged.ipynb', nb_min=25, nb_title='Build along: one assistant, five stages, measured each time',
  nb_text='You will build a policy assistant in five stages and score the same eval set after each, ending in a release decision. Then add a harder question and see what breaks.',
  mistakes=[('Changing several things at once.', 'you cannot tell what helped.', 'one change per stage.'),
            ('Editing evals to pass.', 'the gate means nothing.', 'freeze the set; add new tasks separately.'),
            ('Stopping at the demo.', 'the hard cases ship broken.', 'run to the gate.')],
  uc=dict(finance=[('Bank policy assistant', 'Staff asked HR and compliance policy questions.', 'Built in stages with a frozen eval set; refusals for advice questions were a gate.', 'Policy updates need re-indexing and re-running evals.')],
          healthcare=[('Clinic FAQ assistant', 'Patients asked about appointments and preparation.', 'Staged build with refusal for clinical questions and handoff to staff.', 'No medical advice; escalation path required.')],
          telecom=[('Plan and roaming assistant', 'Customers asked about roaming charges.', 'Staged build; tool for adding roaming packs required confirmation.', 'Prices change; date-stamp the sources.')]),
  comparison=ct(['Typical tutorial', 'Build-along'], [
      ('Ends when', ['The demo works', 'The gate passes'], True),
      ('Evidence', ['Screenshots', 'Score table per stage'], True),
      ('Safety cases', ['Often missing', 'Refusal, confirmation, injection in the eval set'], False)],
      'Measured stages turn a tutorial into an engineering habit.'),
  quiz=[('What do you write before the system?', ['The UI', 'The eval set', 'The deck', 'The README only'], 1, 'Evals first.'),
        ('Which stage fixed out-of-scope questions?', ['Retrieval', 'Refusing when no source is found', 'Stemming', 'Tools'], 1, 'Stage 3.'),
        ('Why did the claim tool not file immediately?', ['Bug', 'Actions need confirmation', 'No network', 'Rate limit'], 1, 'Confirm before acting.'),
        ('What fixed the last failure?', ['A bigger model', 'Better matching of word forms', 'More prompts', 'Removing the case'], 1, 'Stemming.'),
        ('What is wrong with editing an eval to make it pass?', ['Nothing', 'The gate stops measuring quality', 'It is slow', 'It costs money'], 1, 'Freeze the set.')],
  takeaways=['Evals first, frozen.', 'One change per stage.', 'Ship at the gate.'],
  deeper='turning the toy into a real build',
  deeper_md='''### Swap in real components

- **Model**: replace the rule-based answers with your model API; keep temperature low for evals and run several trials (18.1).
- **Retrieval**: embeddings or hybrid search (6.3, 6.4) instead of word overlap.
- **Guardrails**: an input classifier plus tool permissions (10.7, 15.4); never rely on a regex alone.
- **Tools**: an MCP server (12.6) with confirmation for side effects.

### Make it a CI gate

Run the eval set on every pull request, fail the build below the bar, and post the score table as a comment (15.1).

### More build-alongs

The same staged approach works for each capstone in 18.3: start from the scaffold and add one capability per stage.'''),

W('18.5', 'Portfolio Rubric', ['portfolio', 'rubric', 'assessment', 'hiring'], ['18.3', '18.1'],
  level='Intermediate', minutes=12, hands=15,
  summary='How capstones are assessed: six weighted criteria with four levels each, four must-pass gates that no score can buy back, feedback that targets the weakest criterion, and reviewer calibration with Cohen’s kappa.',
  objectives=['Score a capstone on six weighted criteria', 'Apply must-pass gates', 'Write feedback that names the next action', 'Calibrate reviewers with Cohen’s kappa'],
  minute=['Six criteria, four levels (Beginning, Developing, Proficient, Exemplary). **Evals and evidence** carry the most weight (25%).',
          'Four **gates** are pass/fail: runs from the README, evals included, no secrets or real personal data, limits and review documented.',
          'Two reviewers score independently; **kappa** shows whether the rubric is clear enough to trust.'],
  why="A rubric makes expectations visible before you start, makes feedback specific, and makes portfolio reviews fair. Hiring managers use the same signals, so building to the rubric builds a stronger portfolio.",
  idea='''### The criteria

| Criterion | Weight | Exemplary looks like |
| --- | --- | --- |
| Problem framing | 15% | A number-backed problem, users, scope out |
| Architecture and build | 20% | Clean loop, sandboxed tools, sensible choices explained |
| Evals and evidence | 25% | 8+ tasks, several trials, pass^k, staged score table |
| Safety and governance | 20% | Policies outside the model, human review, red-team tasks, system card |
| Operations and cost | 10% | Traces, cost per task, monitoring plan |
| Communication | 10% | Clear README, five-minute demo, honest limits |

### Gates

Runs end to end from the README · eval suite with results · no secrets or real personal data · limits and human review documented.

### Verdicts

Weighted ≥ 3.5 with all gates: **Distinction**. ≥ 2.75: **Pass**. Otherwise, or any failed gate: **Not yet**, with a named next step.

Step through a review.''',
  flow=fd('Reviewing a capstone',
          [('s', 'Submission', 'repo, demo', 80, 130, 120, 'input'), ('g', 'Gates', 'pass/fail', 240, 130, 110, 'risk'), ('r1', 'Reviewer A', 'scores', 410, 60, 120, 'process'),
           ('r2', 'Reviewer B', 'scores', 410, 200, 120, 'process'), ('k', 'Calibrate', 'kappa, discuss', 580, 130, 130, 'decision'), ('v', 'Verdict', 'and next step', 740, 130, 120, 'output')],
          [('s', 'g'), ('g', 'r1'), ('g', 'r2'), ('r1', 'k'), ('r2', 'k'), ('k', 'v')],
          [('Check gates first', 'Any failure means Not yet, whatever the scores.', ['s', 'g'], ['s>g']),
           ('Score independently', 'Two reviewers, six criteria each.', ['r1', 'r2'], ['g>r1', 'g>r2']),
           ('Calibrate', 'Compare, discuss disagreements, re-score.', ['k'], ['r1>k', 'r2>k']),
           ('Give the verdict', 'Plus one specific next action.', ['v'], ['k>v'])]),
  ex_title='three capstones',
  example='''Ana (finance KYC) scores **3.70**: Distinction. Ben (telecom AIOps) scores **2.95**: Pass, and his next focus is evals and evidence (level 2). Chen (health prior auth) scores highest at **3.80**, but **fails the gate on real personal data**, so the verdict is Not yet until it is removed.

Two reviewers agree on **78%** of 18 scores. Correcting for chance gives **kappa 0.66**, which is substantial. They discuss the four disagreements and sharpen two level descriptions.''',
  nb=NB + '18-5-portfolio-rubric-scoring.ipynb', nb_min=15, nb_title='Score capstones with a rubric, gates and two reviewers',
  nb_text='You will score three sample capstones, apply gates, generate feedback and measure reviewer agreement. Then change a weight and see whether verdicts change.',
  mistakes=[('Letting scores outweigh gates.', 'unsafe work gets rewarded.', 'gates are pass/fail.'),
            ('Vague feedback.', 'learners do not know what to fix.', 'name the weakest criterion and the next action.'),
            ('One reviewer.', 'inconsistent grades.', 'two reviewers and kappa.')],
  uc=dict(finance=[('Bank graduate program', 'A bank assessed AI trainees’ projects.', 'The rubric plus a model-risk reviewer made scores consistent across cohorts.', 'Calibrate each cohort.')],
          healthcare=[('Hospital innovation fellowship', 'Fellows built AI pilots.', 'Gates added a clinical safety officer sign-off.', 'Domain gates vary by setting.')],
          telecom=[('Operator AI academy', 'Engineers completed AIOps capstones.', 'Rubric scores fed promotion portfolios.', 'Keep evidence in the repo, not slides.')]),
  comparison=ct(['Ad hoc review', 'Rubric with gates'], [
      ('Consistency', ['Depends on reviewer', 'Calibrated with kappa'], True),
      ('Safety', ['Easy to overlook', 'Pass/fail gates'], True),
      ('Feedback', ['General', 'Targeted next action'], False)],
      'A clear rubric is fairer and produces better portfolios.'),
  quiz=[('Which criterion carries the most weight?', ['Communication', 'Evals and evidence', 'Operations', 'Framing'], 1, '25%.'),
        ('What happens if a gate fails?', ['Lower score', 'Not yet, whatever the score', 'Nothing', 'Bonus'], 1, 'Gates are pass/fail.'),
        ('Why was Chen not passed?', ['Low score', 'Real personal data in the repo', 'Late', 'No demo'], 1, 'Privacy gate.'),
        ('What does Cohen’s kappa correct for?', ['Speed', 'Agreement by chance', 'Weighting', 'Bias in models'], 1, 'Chance agreement.'),
        ('What makes feedback useful?', ['Length', 'Naming the weakest criterion and the next action', 'Praise only', 'A grade only'], 1, 'Actionable.')],
  takeaways=['Gates before scores.', 'Evidence weighs most.', 'Calibrate reviewers.'],
  deeper='level descriptions and using the rubric for hiring',
  deeper_md='''### Level descriptions (Evals and evidence)

- **1 Beginning**: a few manual checks, no saved results.
- **2 Developing**: an eval set, one trial each, results in the README.
- **3 Proficient**: 8+ tasks, several trials, pass^k, failures analyzed.
- **4 Exemplary**: staged score table, calibrated judge, red-team tasks, CI gate.

Write similar descriptions for each criterion; concrete descriptions raise kappa.

### For hiring managers

Ask candidates to walk through their eval table and one failure they fixed. It reveals more than a live coding test for production AI roles (18.2).

### Self-assessment

Score your own capstone before submitting; the gap between your score and the reviewer’s is useful feedback in itself.'''),

W('18.6', 'Certifications', ['certification', 'learning-path', 'aws', 'azure', 'google-cloud', 'career'], ['18.2'],
  level='Beginner', minutes=12, hands=10,
  summary='How this course maps to current AI certifications from AWS, Microsoft, Google Cloud, Databricks, NVIDIA and IAPP, which ones fit builders, leaders and governance roles, and what retired in 2026.',
  objectives=['Name current AI certifications by role and vendor', 'Map course phases to exam domains', 'Spot retired exams and their replacements', 'Plan certifications alongside a capstone'],
  minute=['Builders on AWS can aim for the **Generative AI Developer – Professional** exam. On Azure the target is **AI-103**, which replaced AI-102 in June 2026, and on Google Cloud the new **Professional Agentic Architect**.',
          'Leaders start with foundational exams (AWS AI Practitioner, Google Generative AI Leader, Microsoft AI-901). Governance roles look at **IAPP AIGP**.',
          'Certifications prove **breadth**; your capstone proves you can **build**. Do both.'],
  why="Certifications help with hiring filters and give structure to study. But the landscape changed a lot in 2026, with new agent-focused exams and retirements, so a dated map saves time and money.",
  idea='''### The map (December 2026)

| Certification | Role | Course phases |
| --- | --- | --- |
| AWS Certified AI Practitioner | Leader | 1, 3–5, 15 |
| AWS Certified Generative AI Developer – Professional (AIP-C01) | Builder | 5–7, 9–10, 14–15, 18 |
| Microsoft Azure AI Apps and Agents Developer Associate (AI-103) | Builder | 5–6, 9–11, 14 |
| Microsoft Azure AI Fundamentals (AI-901) | Leader | 1, 3–4 |
| Google Cloud Generative AI Leader | Leader | 3–4, 14–15 |
| Google Cloud Professional ML Engineer | ML | 1–2, 7, 13–14 |
| Google Cloud Professional Agentic Architect | Builder | 9–12, 14–15 |
| Databricks Generative AI Engineer Associate | Builder | 5–7, 18 |
| NVIDIA-Certified Professional: Agentic AI (NCP-AAI) | Builder | 9–12, 15 |
| IAPP AI Governance Professional (AIGP) | Governance | 15–16 |

### Retired in 2026

Microsoft retired AI-102 (Azure AI Engineer) and AI-900 on 30 June 2026, replacing them with AI-103 and AI-901.

### A sensible order

One foundational exam if you are new, then one builder exam on the cloud you use, alongside your capstone.

Step through planning.''',
  flow=fd('Planning certifications',
          [('r', 'Role', 'builder, leader, governance', 100, 130, 170, 'input'), ('c', 'Cloud', 'AWS, Azure, Google', 290, 130, 140, 'input'), ('m', 'Map', 'exam to phases', 460, 130, 120, 'process'),
           ('x', 'Retired?', 'check vendor', 620, 60, 110, 'risk'), ('p', 'Plan', 'with capstone', 620, 200, 120, 'output')],
          [('r', 'c'), ('c', 'm'), ('m', 'x'), ('m', 'p'), ('x', 'p', ", dashed: true")],
          [('Start from your role', 'Builder, leader or governance.', ['r'], []),
           ('Pick your cloud', 'The platform you use or want to use.', ['c'], ['r>c']),
           ('Map to phases', 'Which chapters prepare each exam domain.', ['m'], ['c>m']),
           ('Check and plan', 'Confirm status and pair with your capstone.', ['x', 'p'], ['m>x', 'm>p', 'x>p'])]),
  ex_title='four learner plans',
  example='''An AWS builder gets the Databricks GenAI Engineer Associate, the **AWS Generative AI Developer – Professional** and **NVIDIA NCP-AAI**. A Microsoft builder gets **AI-103**, plus the vendor-neutral options. A Google leader gets the **Generative AI Leader**. A governance specialist gets **IAPP AIGP**.

The planner flags **AI-102 as retired (30 June 2026 → AI-103)**. Counting phases across active exams, **Phase 15** (AgentOps and governance) prepares for 6 exams and **Phase 14** (platforms) for 5.''',
  nb=NB + '18-6-certification-planner.ipynb', nb_min=10, nb_title='Plan certifications from your role and the course',
  nb_text='You will load a dated certification list, filter by role and cloud, flag retirements and see which phases matter most. Then add one you are considering.',
  mistakes=[('Studying for a retired exam.', 'wasted time and fees.', 'check the vendor page before you start.'),
            ('Collecting badges without building.', 'weak interviews.', 'pair each exam with capstone work.'),
            ('Ignoring your platform.', 'skills that do not transfer to your job.', 'pick the cloud you will use.')],
  uc=dict(finance=[('Bank AI engineer', 'A bank standardized on one cloud.', 'Engineers took that cloud’s builder exam; risk staff took AIGP.', 'Employer may pay; check policy.')],
          healthcare=[('Health system analytics team', 'Analysts moved into GenAI.', 'Foundational exam first, then a builder exam alongside the prior-auth capstone.', 'Domain rules (HIPAA) are not in vendor exams.')],
          telecom=[('Operator platform team', 'Mixed AWS and Google estate.', 'One builder exam per platform owner; NVIDIA NCP-AAI for the agent team.', 'Renewals every 2–3 years.')]),
  comparison=ct(['Certification', 'Capstone'], [
      ('Proves', ['Breadth of knowledge', 'Ability to build and control a system'], True),
      ('Changes', ['Exams retire and renew', 'Yours to update'], False),
      ('Hiring signal', ['Passes filters', 'Wins interviews'], True)],
      'Certifications open doors; capstones get you through them.'),
  quiz=[('Which Microsoft exam replaced AI-102?', ['AI-900', 'AI-103', 'AZ-204', 'DP-100'], 1, 'Azure AI Apps and Agents Developer Associate.'),
        ('Which certification targets AI governance roles?', ['NCP-AAI', 'IAPP AIGP', 'AI-901', 'MLA-C01'], 1, 'Governance.'),
        ('Which Google certification, announced November 2026, focuses on agents?', ['Professional Agentic Architect', 'Associate Cloud Engineer', 'Data Engineer', 'None'], 0, 'Hybrid exam with labs.'),
        ('Why pair certifications with a capstone?', ['Required', 'Certifications show breadth; capstones show you can build', 'Cheaper', 'No reason'], 1, 'Both signals.'),
        ('What should you do before booking an exam?', ['Nothing', 'Check the vendor page for current status and price', 'Ask a forum', 'Wait a year'], 1, 'Things change.')],
  takeaways=['Pick by role and cloud.', 'Check status before you study.', 'Certify and build.'],
  deeper='details and sources',
  deeper_md=f'''### Notes

- **AWS AIP-C01**: standard version since March 2026 after a beta from November 2025; 180 minutes, 75 questions. AWS also announced retirement of the older Machine Learning – Specialty exam.
- **Microsoft**: AI-103 focuses on Microsoft Foundry, generative AI apps and production-ready agents; Copilot Studio builders may also look at AB-250.
- **Google Cloud**: Professional ML Engineer now covers generative AI with Model Garden and the agent builder; Professional Agentic Architect combines a proctored exam and hands-on labs.
- **Databricks** also launched a Context Engineer Associate beta in 2026.
- **NVIDIA NCP-AAI**: 120 minutes, about 60–70 questions.
- **IAPP AIGP**: body of knowledge v2.1 effective 2 February 2026.

{NOTE}

**Sources:** [AWS Generative AI Developer – Professional](https://aws.amazon.com/certification/certified-generative-ai-developer-professional/) · [Microsoft retired exams](https://learn.microsoft.com/en-us/credentials/retired-certification-exams) · [Google: Professional Agentic Architect](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/professional-agentic-architect) · [Google Professional ML Engineer](https://cloud.google.com/learn/certification/machine-learning-engineer) · [Databricks GenAI Engineer Associate](https://www.databricks.com/learn/certification/genai-engineer-associate) · [NVIDIA NCP-AAI](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) · [IAPP AIGP](https://iapp.org/certify/aigp)'''),

W('18.7', 'Contribution Guide', ['contributing', 'open-source', 'content-standard', 'review'], ['18.5'],
  level='Beginner', minutes=12, hands=15,
  summary='How chapters and use cases get added to Regenesis Learn: propose in an issue, write on a branch from the learner-first template, add an executed notebook and deck module, lint and build locally, open a pull request, and pass review. Every merge deploys automatically.',
  objectives=['Follow the path from issue to published chapter', 'Use the learner-first template and shared components', 'Lint a chapter and fix common MDX problems', 'Keep facts current with dated sources'],
  minute=['Every chapter starts as an **issue**, is written on a **branch** from the learner-first template, and ships through a **pull request**.',
          'A chapter is done when it has all sections, an **executed notebook**, a deck module, a passing **build** and dated **sources** for facts that change.',
          'Merging to main **deploys automatically**; quarterly reviews keep content current.'],
  why="The field moves monthly. A clear, checkable contribution path lets new chapters and use cases arrive quickly without lowering quality, and lets you add your own capstone lessons back to the course.",
  idea='''### The path

1. **Issue**: use the new-chapter-proposal template (concept, phase, number, hardest use cases to source).
2. **Branch**: copy `_templates/learner-first-chapter.mdx` into the phase folder; fill front matter.
3. **Write**: every section; use `<LessonHeader>`, `<FlowDiagram>`, `<TryIt>`, `<UseCaseGrid>`, `<ComparisonTable>`, `<Quiz>`.
4. **Notebook**: add an executed notebook under `notebooks/phase-N/`; synthetic data, no keys.
5. **Deck**: add or update the module in `tools/decks/phase-N/`.
6. **Check**: lint, `npm run build` (catches broken links), read it on a phone.
7. **Pull request**: complete the template checklist honestly.
8. **Review and merge**: accuracy, sources, dates; merge deploys.

### Common problems

| Problem | Fix |
| --- | --- |
| Dollar sign before a number renders as math | Escape it or use code formatting |
| Broken internal links | Run the build |
| Undated facts (prices, laws, versions) | Add dates and sources |
| Notebook output differs from text | Re-run and update the text |

Step through a contribution.''',
  flow=fd('From idea to published chapter',
          [('i', 'Issue', 'proposal', 80, 130, 100, 'input'), ('b', 'Branch', 'template', 220, 130, 110, 'process'), ('n', 'Notebook', 'and deck', 370, 60, 120, 'data'),
           ('l', 'Lint + build', 'locally', 370, 200, 130, 'decision'), ('p', 'Pull request', 'checklist', 550, 130, 130, 'process'), ('r', 'Review', 'accuracy', 700, 60, 110, 'risk'), ('d', 'Deploy', 'automatic', 700, 200, 110, 'output')],
          [('i', 'b'), ('b', 'n'), ('b', 'l'), ('n', 'p'), ('l', 'p'), ('p', 'r'), ('r', 'd'), ('r', 'b', ", dashed: true, label: 'changes'")],
          [('Propose', 'Open an issue first.', ['i'], []),
           ('Write on a branch', 'From the learner-first template.', ['b'], ['i>b']),
           ('Notebook and checks', 'Executed notebook, deck module, lint and build.', ['n', 'l'], ['b>n', 'b>l']),
           ('Pull request and review', 'Checklist, accuracy and sources.', ['p', 'r'], ['n>p', 'l>p', 'p>r', 'r>b']),
           ('Deploy', 'Merge to main publishes automatically.', ['d'], ['r>d'])]),
  ex_title='linting a draft',
  example='''A first draft fails **15 checks**. Four front-matter fields are missing, and eight sections and components are absent, including the diagram, notebook and quiz. A **dollar sign before a number** would render as math, the quiz has only **2 questions**, and a to-do marker is left in.

After adding the missing parts, escaping the dollar sign and writing five quiz questions, the linter reports **PASS: ready for a pull request**.''',
  nb=NB + '18-7-chapter-linter.ipynb', nb_min=15, nb_title='Lint a chapter before you open a pull request',
  nb_text='You will run a chapter linter on a failing draft, fix it until it passes and optionally lint the whole site. Then add a rule for sources.',
  mistakes=[('Skipping the issue.', 'duplicate or misplaced chapters.', 'propose first.'),
            ('Unexecuted notebooks.', 'learners see errors or no output.', 'commit executed notebooks.'),
            ('Undated facts.', 'content silently goes stale.', 'dates and sources for anything that changes.')],
  uc=dict(finance=[('Adding a new regulation', 'A contributor added guidance from a new banking AI RFI.', 'Issue, update to 16.1.1 with dated sources, notebook mapper updated.', 'Not legal advice; keep the note.')],
          healthcare=[('New use case', 'A clinician proposed a discharge-summary use case.', 'Added to 16.2.2 use cases with a synthetic example.', 'No real patient data in examples.')],
          telecom=[('Standards update', 'A new TM Forum API version shipped.', 'Updated 16.3.5 tables and notebook tool names.', 'Pin versions in examples.')]),
  comparison=ct(['Ad hoc edits', 'Contribution path'], [
      ('Quality', ['Varies', 'Template, lint, review'], True),
      ('Freshness', ['Unknown', 'Dated sources, quarterly reviews'], True),
      ('Publishing', ['Manual', 'Automatic on merge'], False)],
      'A checkable path keeps a fast-moving course accurate.'),
  quiz=[('Where does every new chapter start?', ['A pull request', 'An issue using the proposal template', 'A tweet', 'The deck'], 1, 'Propose first.'),
        ('What catches broken internal links?', ['The quiz', 'npm run build', 'The deck', 'Colab'], 1, 'Build locally.'),
        ('Why escape a dollar sign before a number?', ['Style', 'KaTeX would treat it as math', 'Currency rules', 'It is not needed'], 1, 'MDX math.'),
        ('What must notebooks be?', ['Empty', 'Executed, synthetic data, no keys', 'Private', 'Optional'], 1, 'Learners see outputs.'),
        ('What happens on merge to main?', ['Nothing', 'The site builds and deploys automatically', 'A manual release', 'An email'], 1, 'GitHub Actions.')],
  takeaways=['Issue, branch, pull request.', 'Lint and build before review.', 'Date every changing fact.'],
  deeper='review checklist and quarterly passes',
  deeper_md='''### Reviewer checklist

- All learner-first sections present and readable on a phone.
- Notebook runs top to bottom in Colab; outputs match the text.
- Slides link points to the right deck module.
- Facts that change have dates and sources; regulatory pages carry the not-legal-advice note.
- Use cases are realistic and synthetic.
- No secrets, no real personal data.

### Quarterly review passes

List every gap found in one tracking issue and link the pull request that closes each. Re-check the 17.9 standards tracker and the 18.6 certification map at the same time.

### Your capstone as a contribution

A well-documented capstone can become a new use case or build-along. Propose it in an issue.'''),

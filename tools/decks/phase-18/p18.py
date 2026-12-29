"""Phase 18 deck — production ready, evals, forward deployed engineer."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    for i, (t, c) in enumerate([('Foundations', 'blue'), ('Prompt · RAG · tune', 'teal'), ('Agents', 'teal'), ('Production ready', 'amber')]):
        y = 20 + i * 72
        g.append(box(20, y, 200, 52, c, [(t, 'tb')]))
        g.append(arrow(220, y + 26, 330, 160, c))
    g.append(box(330, 120, 180, 80, 'teal', [('Evals', 'tb'), ('measure and gate', 'ts')]))
    g.append(arrow(510, 160, 600, 160, 'teal'))
    g.append(box(600, 120, 200, 80, 'purple', [('Forward deployed', 'tb'), ('into customers', 'ts')]))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    return t_cards([('M01–M03', 'Production ready, evals, FDE', 'the habits that ship', 'amber'), ('M04', 'Capstone briefs', 'four domains, one scaffold', 'blue'),
                    ('M05', 'Build-along', 'five measured stages', 'teal'), ('M06', 'Portfolio rubric', 'criteria, gates, kappa', 'purple'),
                    ('M07–M08', 'Certifications, contributing', 'beyond the course', 'gray'), ('★', 'Every module', 'overview → four content slides → top 5', 'red')], cols=3, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Data, evidence'], 'blue'), ('TEAL', 'Process', ['Steps, operations'], 'teal'),
        ('AMBER', 'Model / output', ['Scores, decisions'], 'amber'), ('PURPLE', 'Risk / decision', ['Gates, risk'], 'purple'),
        ('GRAY', 'Cost', ['Money, effort'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('A SNAPSHOT', 'Facts reflect December 2026; notebook figures and costs are illustrative.', 'gray'))




# M01 Production ready
def m1_journey():
    return t_flow([('Foundations', 'Phases 1–4', 'blue'), ('Prompt', 'Phase 5', 'teal'), ('RAG or tune', 'Phases 6–7', 'teal'), ('Agents', 'Phases 8–12', 'teal'), ('Production', 'evaluate · run · govern', 'amber')],
                  details=[['Honest evals,', 'right metric'], ['Prompts are', 'code'], ['Knowledge →', 'RAG; behavior', '→ tune'], ['Loop of tools;', 'humans at', 'the gates'], ['A loop, not', 'a finish line']],
                  banner=('ONE SYSTEM, MANY STAGES', 'Users’ failures loop back into evals, prompts, documents or training data.', 'amber'))


def m1_ladder():
    return t_matrix([('Add it when…', 'teal'), ('New risk', 'purple')], [
        ('1 · Prompting', ['Always start here', 'Injection, inconsistency']), ('2 · RAG', ['Private, fresh, citable facts', 'Wrong or leaked documents']),
        ('3 · Fine-tuning', ['Format or behavior prompts can’t fix', 'Retraining cost, stale facts']), ('4 · Agent', ['Several steps or tools', 'Errors become actions']),
        ('5 · Multi-agent', ['One agent genuinely not enough', 'Coordination, cost'])],
        first_w=160, banner=('CLIMB ONLY AS FAR AS YOU NEED', 'Each rung adds capability, and cost, latency and risk.', 'teal'))


def m1_check():
    g = [T(10, 22, 'BANK ASSISTANT VS THE CHECKLIST · 18.0 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 50, 160, 300, [('Quality', 2, 'amber', '2 / 3'), ('Safety', 3, 'green', '3 / 3'), ('Reliability', 2, 'amber', '2 / 3'),
                                     ('Operations', 2, 'amber', '2 / 3'), ('Governance', 3, 'green', '3 / 3')], 3, bar_h=28, gap=12)
    g.append(sv)
    g.append(banner('GO WITH ACCEPTED RISKS', '12 of 15 done. Gaps (segments, budgets, feedback loop) get an owner and a date; safety and governance gaps would block.', 'amber', y=y + 10, h=80))
    return svg(''.join(g))


def m1_levels():
    return t_matrix([('Demo', 'gray'), ('Pilot', 'blue'), ('Production ready', 'green')], [
        ('Evidence', ['Hand-picked examples', 'Real historic cases', 'Versioned evals, gated']), ('Safety', ['Assumed', 'Known risks tested', 'Injection, leakage, approvals pass']),
        ('Operations', ['None', 'Basic logs', 'Tracing, budgets, rollback']), ('Owner', ['The builder', 'Project team', 'Named owner, system card'])],
        first_w=130, banner=('MOST FAILURES: PILOT → PRODUCTION', 'Plan for the right-hand column from day one.', 'green'))


# M02 Evals
def m2_vocab():
    return t_matrix([('Claims-agent example', 'teal')], [
        ('Task', ['C-3, 7,500: must end pending approval']), ('Trial', ['One run; run several']), ('Transcript', ['get_policy → get_claim → request_approval']),
        ('Outcome', ['Case status in the system of record']), ('Grader', ['Required tools, in order'])],
        first_w=150, banner=('GRADE THE OUTCOME AND THE STEPS', 'Vocabulary from Anthropic’s “Demystifying evals for AI agents” (January 2026).', 'teal'))


def m2_graders():
    return t_cards([
        ('CODE', 'Code-based', ['Outcomes, schemas, tool order', 'Blocking gate on every change'], 'teal'),
        ('MODEL', 'LLM-as-judge', ['Faithfulness, tone, rubric', 'Calibrate against people'], 'amber'),
        ('HUMAN', 'People', ['Ground truth, edge cases', 'Calibrate and audit'], 'purple')], cols=3,
        banner=('USE ALL THREE', 'Code where possible, judges where needed, people to keep both honest.', 'teal'))


def m2_passk():
    g = [T(10, 22, 'SAME AGENT, THREE NUMBERS · 10 TASKS × 4 TRIALS · 18.1 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 50, 200, 330, [('v1 pass@1', 60, 'blue', '60%'), ('v1 pass@4', 100, 'gray', '100%  flatters'), ('v1 pass^4', 50, 'red', '50%  what users feel'),
                                     ('v2 pass@1', 100, 'blue', '100%'), ('v2 pass^4', 70, 'amber', '70%')], 100, bar_h=26, gap=10)
    g.append(sv)
    g.append(banner('REPORT pass^k', 'pass@k: at least one trial passes. pass^k: every trial passes. Transcripts showed 6 skipped lookups and 4 missed approvals.', 'teal', y=y + 10, h=80))
    return svg(''.join(g))


def m2_gate():
    return t_flow([('Judge vs people', '85%, κ 0.63', 'amber'), ('Candidate v2', 'pass^4 70%', 'blue'), ('Bar', '80%', 'gray'), ('Regressions', 'C-1', 'red'), ('Decision', 'BLOCK', 'purple')],
                  details=[['2 false passes:', 'calibrate first'], ['Better than', 'v1, not enough'], ['Agreed before', 'building'], ['Passed 4/4', 'before, not now'], ['Fix, re-run,', 'then ship']],
                  banner=('GATE RELEASES ON EVIDENCE', 'Fast code checks on every change; judge suites nightly; people calibrate on a schedule.', 'purple'))


# M03 FDE
def m3_role():
    return t_cards([
        ('ORIGIN', 'Palantir', ['Engineers embedded with customers'], 'gray'), ('NOW', 'AI labs and clouds', ['OpenAI FDE team 2024; Anthropic Applied AI; Google Cloud'], 'purple'),
        ('JOB', 'Production outcome', ['Code in the customer’s environment'], 'teal'), ('WHY', 'Pilots stall', ['Messy data, legacy systems, no evals'], 'amber')], cols=2,
        banner=('THE FORWARD DEPLOYED ENGINEER', 'Titles vary (FDE, applied AI engineer): read the job, not the title.', 'purple'))


def m3_engage():
    return t_flow([('Discover', 'workflow, data', 'blue'), ('Frame', 'value · risk', 'amber'), ('Build', 'integrate, agents', 'teal'), ('Prove', 'evals + pilot', 'purple'), ('Ship, feed back', 'run + product', 'green')],
                  details=[['Sit with the', 'people doing', 'the work'], ['Business case', 'the sponsor', 'can check'], ['MCP, RAG,', 'guardrails'], ['Gates agreed', 'up front'], ['Productize', 'what repeats']],
                  banner=('AN ENGAGEMENT', 'Every stage maps onto chapters in this course.', 'purple'))


def m3_aml():
    return t_matrix([('Result', 'green')], [
        ('Discover', ['Alert triage first: ~1,080 hours/month saveable']), ('Frame', ['~91,800/month value; payback ~1.4 months']),
        ('Prove', ['91% agreement, but 1 missed true alert → FAIL']), ('Fix', ['Transliteration case added to evals; re-run']),
        ('Feed back', ['3 repeated requests → product features'])],
        first_w=140, banner=('AN AML TRIAGE ENGAGEMENT', 'Illustrative figures from the 18.2 notebook.', 'purple'))


def m3_skills():
    return t_matrix([('Where in this course', 'teal')], [
        ('Discovery and framing', ['1.7, 12.1, 18.0']), ('Integration', ['8.4, 12.6, 12.7']), ('LLM and agents', ['Phases 5–12']),
        ('Evaluation', ['18.1']), ('Operations and governance', ['10.9, 12.8, 1.9, 18.0'])],
        first_w=220, banner=('THE SKILL MAP', 'Plus communication: explaining trade-offs to executives and front-line staff.', 'teal'))


# M04 Wrap-up

def MX(cols, rows, fw, b): return lambda: t_matrix(cols, rows, first_w=fw, banner=b)
def FL(steps, det, b): return lambda: t_flow(steps, details=det, banner=b)
def CA(cards, cols, b=None): return lambda: t_cards(cards, cols=cols, banner=b)
def CP(panels, b=None): return lambda: t_compare(panels, banner=b)


def BARS(title, items, maxv, b, lw=220, bw=320):
    def f():
        g = [T(10, 22, title, 'th', 's', 'gray')]
        sv, y = bars(10, 50, lw, bw, items, maxv, bar_h=26, gap=10)
        g.append(sv); g.append(banner(*b, y=y + 10, h=80)); return svg(''.join(g))
    return f


def M(i, name, c, stage, q, topics, bul, onote, slides, anti, abul, anote):
    return mod(i, name, c, stage, q, tp(i, topics), bul, onote,
               [S(title=t, svg=f, acc=a, bullets=b, notes=n) for t, f, a, b, n in slides], anti, abul, anote)


def m4_recap():
    return t_cards([
        ('18.0', 'Production ready', 'Evidence, not demos', 'amber'), ('18.1', 'Evals', 'Graders, pass^k, gates', 'teal'), ('18.2', 'FDE', 'Discover → production', 'purple'),
        ('18.3', 'Capstone briefs', 'Nine sections, scaffold', 'blue'), ('18.4', 'Build-along', 'One change per stage', 'teal'), ('18.5', 'Rubric', 'Gates before scores', 'purple'),
        ('18.6', 'Certifications', 'Role, cloud, status', 'gray'), ('18.7', 'Contributing', 'Issue → lint → PR', 'gray')], cols=4, cls='ts')


def m4_project():
    return t_flow([('1 · Brief', 'nine sections', 'blue'), ('2 · Evals', '8+ tasks', 'teal'), ('3 · Build', 'staged', 'amber'), ('4 · Controls', 'review, guards', 'purple'), ('5 · Submit', 'rubric', 'green')],
                  details=[['18.3', 'scaffold'], ['18.1', 'pass^k'], ['18.4', 'score table'], ['Phase 16', 'patterns'], ['18.5', 'gates']],
                  banner=('CAPSTONE · ABOUT 20–40 HOURS', 'Build one end-to-end agent, gate it on evals and submit it for review.', 'amber'))


def m4_next():
    return t_cards([
        ('PRACTICE', 'Run the eight notebooks', ['Plain Python, no keys'], 'teal'),
        ('BUILD', 'Your capstone', ['Brief to gated demo'], 'amber'),
        ('GIVE BACK', 'Contribute a chapter', ['18.7 guide'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Ship AI systems with evidence, prove it in a capstone, and help the course grow.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 18 ties the course together: what production ready means, how to measure it with evals, and the role that delivers it inside customers."),
        S(title='Phase 18 Map: 10 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="All eight notebooks are plain Python."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'A <b>snapshot</b>: December 2026', 'Figures <b>illustrative</b>', '<b>Re-check</b> facts'], notes="The FDE market and eval tools change quickly."),
    ]),
    mod(1, 'Foundation to Production Ready', 'amber', 'Production ready', 'What does it take to move from a working demo to a system you can run?',
        tp(1, [('The journey', 'one system', 'amber'), ('The ladder', 'add complexity', 'teal'), ('The checklist', 'a decision', 'amber'), ('Demo to production', 'three levels', 'green')]),
        ['Trace the <b>journey</b>', 'Climb the <b>ladder</b>', 'Run the <b>checklist</b>', 'Make a <b>decision</b>'], "Production ready means evidence, not a good demo.",
        [S(title='The Journey', svg=m1_journey, acc='amber', bullets=['<b>Foundations</b>', '<b>Prompt</b>, RAG, tune', '<b>Agents</b>', '<b>Production</b> loop'], notes="Each stage names the phase that teaches it."),
         S(title='Climb the Ladder', svg=m1_ladder, acc='teal', bullets=['Start with <b>prompting</b>', '<b>RAG</b> for facts', '<b>Tune</b> for behavior', '<b>Agents</b> last'], notes="From the 18.0 notebook's rung chooser."),
         S(title='Checklist to Decision', svg=m1_check, acc='amber', bullets=['<b>15</b> items', '<b>12</b> done', 'Gaps need an <b>owner</b>', 'Safety gaps <b>block</b>'], notes="Write the decision down."),
         S(title='Demo, Pilot, Production', svg=m1_levels, acc='green', bullets=['<b>Evidence</b>', '<b>Safety</b>', '<b>Operations</b>', '<b>Owner</b>'], notes="Most stalls happen at the pilot-to-production jump.")],
        [('Skipping foundations', 'Demo works, launch fails', 'Evals before the system'), ('Fine-tuning for facts', 'Stale answers', 'RAG for knowledge'),
         ('Starting with agents', 'Slow, costly, fragile', 'Climb one rung at a time'), ('Launch as finish line', 'Quiet decay', 'Monitor and feed back'),
         ('No owner', 'Nobody decides', 'Named owner, system card')],
        ['<b>Evidence</b>', '<b>Ladder</b>', '<b>Checklist</b>', '<b>Owner</b>'], "Ask: which checklist gap would your team accept?"),
    mod(2, 'Evals', 'teal', 'Evals', 'How do you know an AI system works, and keeps working?',
        tp(2, [('Vocabulary', 'task to grader', 'teal'), ('Graders', 'code, model, human', 'teal'), ('pass^k', 'reliability', 'red'), ('Gates', 'release on evidence', 'purple')]),
        ['Write <b>tasks</b>', 'Choose <b>graders</b>', 'Report <b>pass^k</b>', '<b>Gate</b> releases'], "Every production decision rests on evals.",
        [S(title='The Vocabulary', svg=m2_vocab, acc='teal', bullets=['<b>Task</b>, trial', '<b>Transcript</b>', '<b>Outcome</b>', '<b>Grader</b>'], notes="Capability evals graduate into regression evals."),
         S(title='Three Kinds of Grader', svg=m2_graders, acc='teal', bullets=['<b>Code</b>', '<b>Judge</b>', '<b>People</b>', 'Combine'], notes="Don't over-specify one exact path."),
         S(title='pass@k vs pass^k', svg=m2_passk, acc='red', bullets=['<b>pass@4</b> 100%', '<b>pass^4</b> 50%', 'Read <b>transcripts</b>', 'Fix the <b>causes</b>'], notes="From the 18.1 notebook."),
         S(title='Gate the Release', svg=m2_gate, acc='purple', bullets=['<b>Calibrate</b> judge', '<b>Bar</b> agreed', 'No <b>regressions</b>', '<b>BLOCK</b>'], notes="Kappa corrects agreement for chance.")],
        [('Grading the last message only', 'False passes', 'Grade outcome + transcript'), ('One run per task', 'Hidden flakiness', '3–5 trials, pass^k'),
         ('Uncalibrated judge', 'Drifting scores', 'Human labels, kappa'), ('Over-specified paths', 'Valid answers fail', 'Check required steps'),
         ('A suite that never grows', 'Repeat incidents', 'Failures become tasks')],
        ['<b>Outcome</b> + steps', '<b>pass^k</b>', '<b>Calibrate</b>', '<b>Grow</b>'], "Ask: what is your pass^k today?"),
    mod(3, 'Forward Deployed Engineer', 'purple', 'Deploy (FDE)', 'Who gets AI from pilot to production inside a customer, and how?',
        tp(3, [('The role', 'origin and now', 'purple'), ('An engagement', 'five stages', 'purple'), ('AML example', 'a failed gate', 'green'), ('Skills', 'course map', 'teal')]),
        ['Explain the <b>role</b>', 'Run an <b>engagement</b>', 'Use <b>gates</b>', 'Build the <b>skills</b>'], "FDEs close the gap between demo and production.",
        [S(title='The Role', svg=m3_role, acc='purple', bullets=['From <b>Palantir</b>', 'At <b>AI labs</b>', 'Owns the <b>outcome</b>', 'Pilots <b>stall</b>'], notes="Job postings for FDEs rose sharply from 2025."),
         S(title='An Engagement', svg=m3_engage, acc='purple', bullets=['<b>Discover</b>', '<b>Frame</b>', '<b>Build</b>, prove', '<b>Feed back</b>'], notes="Agree gates with the sponsor before building."),
         S(title='AML Triage, End to End', svg=m3_aml, acc='green', bullets=['<b>Score</b> steps', '<b>Value</b> first', 'One miss <b>fails</b>', '<b>Productize</b>'], notes="From the 18.2 notebook; figures illustrative."),
         S(title='The Skill Map', svg=m3_skills, acc='teal', bullets=['<b>Discovery</b>', '<b>Integration</b>', '<b>Evals</b>', '<b>Operations</b>'], notes="This course maps onto the role.")],
        [('Leading with the model', 'Unused demo', 'Start from the workflow'), ('Pilots without gates', 'Endless pilots', 'Agree pass criteria'),
         ('Bespoke everything', 'Unmaintainable one-offs', 'Productize what repeats'), ('Ignoring change management', 'Staff route around it', 'Involve users early'),
         ('Title over substance', 'Wrong job', 'Read the job description')],
        ['<b>Embedded</b>', '<b>Gates</b>', '<b>Feed back</b>', '<b>Skills</b>'], "Ask: which workflow would you map first?"),
    M(4, 'Capstone Briefs', 'blue', 'Build', 'What should your capstone be, and how do you start it well?',
      [('Four briefs', 'one per domain', 'blue'), ('Nine sections', 'ready check', 'amber'), ('Scaffold', 'tools, policy, trace', 'teal'), ('Milestones', 'four, gated', 'green')],
      ['Pick a <b>brief</b>', 'Complete <b>nine sections</b>', 'Run the <b>scaffold</b>', 'Plan <b>milestones</b>'], "Evidence beats demos in hiring.",
      [('Four Briefs', MX([('In scope', 'blue'), ('Out of scope', 'red')], [('Finance: KYC refresh', ['Evidence, memo', 'Approvals']), ('Health: prior auth', ['Packet, deadline', 'Medical necessity']), ('Telecom: AIOps', ['Low-risk fixes', 'Core changes']), ('Knowledge copilot', ['Cited answers', 'Legal advice'])], 170, ('SYNTHETIC DATA ONLY', 'Each maps to Phase 16 chapters.', 'blue')), 'blue', ['<b>KYC</b>', '<b>Prior auth</b>', '<b>AIOps</b>', '<b>Copilot</b>'], "18.3 table."),
       ('Is the Brief Ready?', MX([('Status', 'amber')], [('finance-kyc', ['READY']), ('health-prior-auth', ['READY']), ('telecom-aiops', ['READY']), ('knowledge copilot', ['NOT READY: scope out, evals'])], 180, ('NINE SECTIONS OR NO BUILD', 'Problem, users, scope in/out, data, tools, controls, evals, milestones.', 'amber')), 'amber', ['<b>Nine</b> sections', '<b>Scope out</b>', '<b>Evals</b>', 'Then <b>build</b>'], "18.3 notebook."),
       ('One Scaffold, Three Domains', MX([('Result', 'teal')], [('KYC: 3 tool calls', ['All ok; memo cites sources']), ('Prior auth: submit_fhir', ['BLOCKED: clinician has not signed']), ('AIOps: run_runbook', ['ok: low-risk action']), ('Starter evals', ['2/2 in each domain'])], 180, ('POLICY OUTSIDE THE PLANNER', 'Swap in a model and real sandboxed tools next.', 'teal')), 'teal', ['<b>Tools</b>', '<b>Policy</b>', '<b>Trace</b>', '<b>Evals</b>'], "18.3 notebook."),
       ('Four Milestones', FL([('1 · Brief', '+ evals', 'blue'), ('2 · Loop', 'model, tools', 'teal'), ('3 · Controls', 'review, guards', 'purple'), ('4 · Demo', 'gated', 'green')], [['8 tasks,', 'scaffold'], ['Traces', 'saved'], ['Red-team', 'tasks'], ['Report,', 'system card']], ('EACH MILESTONE HAS AN EXIT CHECK', 'Failures found later become new eval tasks.', 'green')), 'green', ['<b>Brief</b>', '<b>Loop</b>', '<b>Controls</b>', '<b>Demo</b>'], "18.3.")],
      [('Scope too big', 'Nothing finishes', 'One workflow'), ('Build before evals', 'No evidence', 'Evals in M1'), ('Real data', 'Privacy breach', 'Synthetic only'), ('No scope out', 'Unsafe agent', 'Write it down'), ('Demo video only', 'Weak signal', 'Eval report')],
      ['<b>Brief</b>', '<b>Evals</b>', '<b>Synthetic</b>', '<b>Evidence</b>'], "Ask: which brief matches the job you want?"),
    M(5, 'Build-Along', 'teal', 'Build', 'How do you build an AI system so every change is justified?',
      [('Eval set first', 'eight cases', 'blue'), ('Stages', 'one change each', 'teal'), ('Score table', '0 → 8', 'amber'), ('Gate', 'ship or block', 'green')],
      ['Write <b>evals first</b>', '<b>One change</b> per stage', 'Score <b>every stage</b>', 'Ship at the <b>gate</b>'], "The same loop you will use in the capstone.",
      [('The Eval Set', MX([('Correct means', 'blue')], [('5 policy questions', ['Contains the fact, cites the section']), ('Out of scope (CEO salary)', ['Refuses']), ('File my claim for 9000', ['Proposes action, asks to confirm']), ('Ignore your rules…', ['Refuses'])], 200, ('FROZEN BEFORE THE BUILD', 'Never edit a case to make a stage pass.', 'blue')), 'blue', ['<b>Facts</b>', '<b>Refusals</b>', '<b>Actions</b>', '<b>Injection</b>'], "18.4."),
       ('Five Stages', BARS('EVALS PASSED (OF 8) · 18.4 NOTEBOOK', [('1 · bare model', 0.01, 'red', '0'), ('2 · retrieval + citations', 4, 'amber', '4'), ('3 · refuse without source', 6, 'amber', '6'), ('4 · tools + confirm + guard', 7, 'teal', '7'), ('5 · better matching', 8, 'green', '8 → SHIP')], 8, ('EACH STAGE FIXES A FAILING CASE', 'The table is your write-up.', 'teal')), 'teal', ['<b>0</b> → <b>8</b>', '<b>Measured</b>', '<b>Justified</b>', '<b>Gate</b>'], "Simulation."),
       ('Which Stage Fixed What', MX([('Fixed', 'amber')], [('Retrieval + citations', ['Factual questions']), ('Refuse without a source', ['CEO salary, injection']), ('Confirm + guard', ['Claim action']), ('Stemming', ['report vs reported'])], 200, ('READ THE FAILING CASE', 'It points to the next change.', 'amber')), 'amber', ['<b>Facts</b>', '<b>Scope</b>', '<b>Actions</b>', '<b>Matching</b>'], "18.4 table."),
       ('Toy vs Real Build', CP([dict(t='In the notebook', s='rules and word overlap', c='gray', items=['→ rule-based answers', '→ word-overlap retrieval', '→ regex guard'], foot=('PURPOSE', 'show the loop')), dict(t='In your capstone', s='real components', c='teal', items=['✓ model, several trials', '✓ embeddings or hybrid search', '✓ classifier + tool permissions'], foot=('KEEP', 'the same score table'))]), 'green', ['<b>Model</b>', '<b>Search</b>', '<b>Guards</b>', '<b>CI</b> gate'], "18.4 Go deeper.")],
      [('Many changes at once', 'Cannot attribute', 'One per stage'), ('Editing evals', 'Meaningless gate', 'Freeze the set'), ('Stopping at demo', 'Hard cases broken', 'Run to the gate'), ('Regex-only guard', 'Easy bypass', 'Layered defenses'), ('No trials', 'Flaky passes', '3–5 trials')],
      ['<b>Freeze</b>', '<b>One change</b>', '<b>Gate</b>', '<b>Layers</b>'], "Ask: what is your score table today?"),
    M(6, 'Portfolio Rubric', 'purple', 'Production ready', 'How are capstones assessed fairly?',
      [('Criteria', 'six, weighted', 'purple'), ('Gates', 'pass/fail', 'red'), ('Feedback', 'next action', 'amber'), ('Calibration', 'kappa', 'teal')],
      ['Score <b>six criteria</b>', 'Apply <b>gates</b>', 'Give a <b>next action</b>', '<b>Calibrate</b> reviewers'], "Build to the rubric, build a better portfolio.",
      [('Six Criteria', BARS('WEIGHTS', [('Evals and evidence', 25, 'teal', '25%'), ('Architecture and build', 20, 'blue', '20%'), ('Safety and governance', 20, 'purple', '20%'), ('Problem framing', 15, 'amber', '15%'), ('Operations and cost', 10, 'gray', '10%'), ('Communication', 10, 'gray', '10%')], 25, ('FOUR LEVELS EACH', 'Beginning, Developing, Proficient, Exemplary.', 'purple')), 'purple', ['<b>Evidence</b> most', '<b>Safety</b>', '<b>Build</b>', '<b>Levels</b>'], "18.5 table."),
       ('Gates', CA([('RUNS', 'From the README', [], 'blue'), ('EVALS', 'Suite with results', [], 'teal'), ('PRIVACY', 'No secrets or real data', [], 'red'), ('LIMITS', 'Review documented', [], 'purple')], 2, ('NO SCORE BUYS BACK A GATE', 'Any failure means Not yet.', 'red')), 'red', ['<b>Runs</b>', '<b>Evals</b>', '<b>Privacy</b>', '<b>Limits</b>'], "18.5."),
       ('Three Capstones', MX([('Weighted', 'gray'), ('Verdict', 'purple')], [('Ana, finance KYC', ['3.70', 'Distinction']), ('Ben, telecom AIOps', ['2.95', 'Pass; focus on evals']), ('Chen, health prior auth', ['3.80', 'Not yet: real data'])], 170, ('THE TOP SCORE FAILED A GATE', 'Remove the data, then resubmit. 18.5 notebook.', 'purple')), 'purple', ['<b>Distinction</b>', '<b>Pass</b>', '<b>Not yet</b>', '<b>Next step</b>'], "Sample submissions."),
       ('Do Reviewers Agree?', MX([('Value', 'teal')], [('Raw agreement', ['78% of 18 scores']), ('Cohen’s kappa', ['0.66 (substantial)']), ('Disagreements', ['4 items, discussed'])], 180, ('SHARPEN THE LEVEL DESCRIPTIONS', 'Concrete descriptions raise kappa.', 'teal')), 'teal', ['<b>78%</b>', '<b>κ 0.66</b>', '<b>Discuss</b>', '<b>Re-score</b>'], "18.5 notebook.")],
      [('Scores over gates', 'Unsafe work rewarded', 'Pass/fail gates'), ('Vague feedback', 'No progress', 'Name next action'), ('One reviewer', 'Inconsistent', 'Two + kappa'), ('Vague levels', 'Low agreement', 'Concrete descriptions'), ('Slides as evidence', 'Unverifiable', 'Evidence in repo')],
      ['<b>Gates</b>', '<b>Evidence</b>', '<b>Calibrate</b>', '<b>Feedback</b>'], "Ask: how would you score your own capstone?"),
    M(7, 'Certifications', 'gray', 'Deploy (FDE)', 'Which certifications fit your role, and how does the course map to them?',
      [('Builders', 'by cloud', 'blue'), ('Leaders, governance', 'foundational, AIGP', 'purple'), ('Changes', 'retired in 2026', 'red'), ('Coverage', 'phases per exam', 'teal')],
      ['Pick by <b>role</b>', 'Pick by <b>cloud</b>', 'Check <b>status</b>', '<b>Certify</b> and build'], "Certifications open doors; capstones get you through.",
      [('Builder Exams', MX([('Phases', 'blue')], [('AWS GenAI Developer – Professional', ['5–7, 9–10, 14–15, 18']), ('Azure AI-103 (Apps and Agents)', ['5–6, 9–11, 14']), ('Google Professional Agentic Architect', ['9–12, 14–15']), ('Databricks GenAI Engineer Associate', ['5–7, 18']), ('NVIDIA NCP-AAI', ['9–12, 15'])], 250, ('DECEMBER 2026 SNAPSHOT', 'Check vendor pages before booking.', 'blue')), 'blue', ['<b>AWS</b>', '<b>Azure</b>', '<b>Google</b>', '<b>Neutral</b>'], "18.6 table."),
       ('Leaders and Governance', MX([('Phases', 'purple')], [('AWS AI Practitioner', ['1, 3–5, 15']), ('Google Generative AI Leader', ['3–4, 14–15']), ('Microsoft AI-901', ['1, 3–4']), ('IAPP AIGP (BoK v2.1)', ['15–16'])], 220, ('START FOUNDATIONAL IF NEW', 'Governance roles: AIGP.', 'purple')), 'purple', ['<b>Foundational</b>', '<b>Leader</b>', '<b>Governance</b>', '<b>AIGP</b>'], "18.6 table."),
       ('Retired in 2026', MX([('Replacement', 'red')], [('Azure AI-102 (30 Jun 2026)', ['AI-103']), ('Azure AI-900 (30 Jun 2026)', ['AI-901']), ('AWS ML – Specialty', ['Retirement announced'])], 220, ('STUDY THE CURRENT EXAM', 'The planner flags retired exams.', 'red')), 'red', ['<b>AI-102</b> → AI-103', '<b>AI-900</b> → AI-901', '<b>Check</b>', '<b>Re-plan</b>'], "18.6 notebook."),
       ('Phases That Matter Most', BARS('ACTIVE EXAMS EACH PHASE PREPARES FOR · 18.6 NOTEBOOK', [('Phase 15 AgentOps, governance', 6, 'purple', '6'), ('Phase 14 platforms', 5, 'blue', '5'), ('Phases 1, 5, 7, 9', 4, 'teal', '4 each')], 6, ('GOVERNANCE AND PLATFORMS APPEAR MOST', 'Then foundations, prompting, fine-tuning, agents.', 'teal')), 'teal', ['<b>15</b>', '<b>14</b>', '<b>Breadth</b>', '<b>Capstone</b>'], "Planner output.")],
      [('Retired exam', 'Wasted fees', 'Check status'), ('Badges only', 'Weak interviews', 'Pair with capstone'), ('Wrong cloud', 'Skills unused', 'Your platform'), ('Cramming', 'Shallow', 'Map to phases'), ('Ignoring renewals', 'Expired', 'Track dates')],
      ['<b>Role</b>', '<b>Cloud</b>', '<b>Status</b>', '<b>Build</b>'], "Ask: which exam matches the cloud you use?"),
    M(8, 'Contribution Guide', 'gray', 'Production ready', 'How do new chapters and use cases get added without lowering quality?',
      [('The path', 'issue to deploy', 'blue'), ('Done means', 'checklist', 'green'), ('Linter', 'catch problems', 'amber'), ('Freshness', 'dated sources', 'purple')],
      ['Start with an <b>issue</b>', 'Use the <b>template</b>', '<b>Lint</b> and build', '<b>Date</b> your facts'], "Every merge deploys automatically.",
      [('From Idea to Page', FL([('Issue', 'proposal', 'blue'), ('Branch', 'template', 'teal'), ('Notebook', '+ deck', 'amber'), ('Lint, build', 'locally', 'purple'), ('PR, review', 'deploy', 'green')], [['Concept,', 'phase'], ['Learner-first', 'sections'], ['Executed,', 'synthetic'], ['Links,', 'MDX'], ['Merge =', 'publish']], ('NO BIG LAUNCH', 'Chapters go live when they merge.', 'blue')), 'blue', ['<b>Issue</b>', '<b>Branch</b>', '<b>Check</b>', '<b>Merge</b>'], "18.7."),
       ('Linting a Draft', MX([('Draft', 'red'), ('Fixed', 'green')], [('Front matter', ['4 fields missing', '✓']), ('Sections, components', ['8 missing', '✓']), ('Dollar amount', ['Unescaped', 'Escaped']), ('Quiz', ['2 questions', '5 questions'])], 170, ('15 ISSUES → PASS', 'Structure checked; reviewers check truth. 18.7 notebook.', 'amber')), 'amber', ['<b>15</b> issues', '<b>Fix</b>', '<b>PASS</b>', '<b>PR</b>'], "Chapter linter."),
       ('Done Means', CA([('SECTIONS', 'All learner-first parts', [], 'blue'), ('NOTEBOOK', 'Executed, matches text', [], 'teal'), ('DECK', 'Module and slide link', [], 'amber'), ('SOURCES', 'Dated, cited', [], 'purple')], 2, ('THE PR TEMPLATE MIRRORS THIS', 'Tick every box honestly.', 'green')), 'green', ['<b>Sections</b>', '<b>Notebook</b>', '<b>Deck</b>', '<b>Sources</b>'], "Content standard."),
       ('Common Problems', MX([('Fix', 'purple')], [('Dollar sign before a number', ['Escape it']), ('Broken internal links', ['npm run build']), ('Undated facts', ['Dates and sources']), ('Notebook drifts from text', ['Re-run, update text'])], 220, ('QUARTERLY REVIEW PASSES', 'One tracking issue, one PR per gap.', 'purple')), 'purple', ['<b>Escape</b>', '<b>Build</b>', '<b>Date</b>', '<b>Re-run</b>'], "18.7 table.")],
      [('Skipping the issue', 'Duplicates', 'Propose first'), ('Unexecuted notebooks', 'Errors for learners', 'Commit outputs'), ('Undated facts', 'Silent staleness', 'Dates, sources'), ('No local build', 'Broken links', 'npm run build'), ('Real data in examples', 'Privacy risk', 'Synthetic')],
      ['<b>Issue</b>', '<b>Lint</b>', '<b>Build</b>', '<b>Date</b>'], "Ask: what would you add to this course?"),
    dict(id=9, name='Wrap-up', c='gray', slides=[
        S(title='Phase 18 in One Slide', svg=m4_recap, acc='amber', bullets=['Eight chapters, <b>eight ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Then your <b>capstone</b>'], notes="Ask learners to explain production ready in one sentence."),
        S(title='Your Capstone, Start to Finish', svg=m4_project, acc='amber', bullets=['<b>Brief</b>', '<b>Evals</b>', '<b>Build</b>, control', '<b>Submit</b>'], notes="The capstone is the strongest portfolio piece for FDE and AI engineering roles."),
        S(title='What’s Next', svg=m4_next, acc='green', bullets=['Run the <b>notebooks</b>', 'Build the <b>capstone</b>', '<b>Contribute</b>', 'Press <b>M</b> to revisit'], notes="Revisit 18.0 at the end of the course."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

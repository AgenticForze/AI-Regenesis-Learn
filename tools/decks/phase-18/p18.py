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
    return t_cards([('M01', 'Foundation to Production Ready', 'map, ladder, checklist', 'amber'), ('M02', 'Evals', 'graders, pass^k, gates', 'teal'),
                    ('M03', 'Forward Deployed Engineer', 'discover to production', 'purple'), ('M04', 'Wrap-up', 'mini project', 'gray'),
                    ('★', 'Every module', 'overview → four content slides → top 5 anti-patterns', 'red')], cols=3, cls='ts')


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
def m4_recap():
    return t_cards([
        ('18.0', 'Production ready', 'Evidence, not demos', 'amber'), ('18.1', 'Evals', 'Graders, pass^k, gates', 'teal'), ('18.2', 'FDE', 'Discover → production', 'purple')], cols=3)


def m4_project():
    return t_flow([('1 · Pick', 'a real workflow', 'blue'), ('2 · Frame', 'value · risk', 'amber'), ('3 · Build', 'Phase 12 stack', 'teal'), ('4 · Evaluate', '30 tasks, gate', 'purple'), ('5 · Present', 'system card', 'green')],
                  details=[['Finance or', 'healthcare'], ['18.0 + 18.2', 'notebooks'], ['One MCP', 'server'], ['With a', 'domain expert'], ['Business case', '+ evidence']],
                  banner=('MINI PROJECT · ABOUT 8 HOURS', 'Take one use case from discovery to a gated pilot, and present it like an FDE.', 'amber'))


def m4_next():
    return t_cards([
        ('PRACTICE', 'Run the three notebooks', ['Plain Python, no keys'], 'teal'),
        ('BUILD', 'Your portfolio project', ['Discovery to gated pilot'], 'amber'),
        ('NEXT', 'Capstone briefs', ['Coming in Phase 18'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Judge production readiness, build evals that gate releases, and run a deployment the way an FDE does.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 18 ties the course together: what production ready means, how to measure it with evals, and the role that delivers it inside customers."),
        S(title='Phase 18 Map: 5 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="All three notebooks are plain Python."),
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
    dict(id=4, name='Wrap-up', c='gray', slides=[
        S(title='Phase 18 in One Slide', svg=m4_recap, acc='amber', bullets=['Three chapters, <b>three ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Capstones <b>next</b>'], notes="Ask learners to explain production ready in one sentence."),
        S(title='Mini Project: Discovery to Gated Pilot', svg=m4_project, acc='amber', bullets=['<b>Pick</b>', '<b>Frame</b>', '<b>Build</b>, evaluate', '<b>Present</b>'], notes="A strong portfolio piece for FDE roles."),
        S(title='What’s Next', svg=m4_next, acc='green', bullets=['Run the <b>notebooks</b>', 'Build the <b>project</b>', 'Capstones <b>coming</b>', 'Press <b>M</b> to revisit'], notes="Revisit 18.0 at the end of the course."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

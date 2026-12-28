"""Phase 12 deck — framework selection (M00–M02)."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    for i, (t, c) in enumerate([('Maturity', 'blue'), ('Ecosystem', 'teal'), ('Cost', 'gray'), ('Regulation', 'purple')]):
        y = 20 + i * 72
        g.append(box(20, y, 180, 52, c, [(t, 'tb')]))
        g.append(arrow(200, y + 26, 330, 160, c))
    g.append(box(330, 120, 180, 80, 'amber', [('Weighted', 'tb'), ('scorecard', 'tb')]))
    g.append(arrow(510, 160, 600, 160, 'amber'))
    g.append(box(600, 120, 200, 80, 'green', [('Decision record', 'tb'), ('re-run when facts change', 'ts')]))
    return svg(''.join(g), '0 0 820 320')


def m0_map():
    return t_cards([('M01', 'Selecting a Framework', 'lenses, weights, scorecard', 'amber'), ('M02', 'Wrap-up', 'mini project', 'gray'),
                    ('★', 'Module 1', 'overview → four content slides → top 5 anti-patterns', 'red')], cols=3, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Signals, evidence'], 'blue'), ('TEAL', 'Process', ['Ecosystems, operations'], 'teal'),
        ('AMBER', 'Model / output', ['Scores, decisions'], 'amber'), ('PURPLE', 'Risk / decision', ['Regulation, lock-in'], 'purple'),
        ('GRAY', 'Cost', ['Money, effort'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('A SNAPSHOT', 'Release facts and project statistics reflect September 2026. Re-check before deciding; costs are illustrative.', 'gray'))


def m1_lenses():
    return t_matrix([('What to check', 'teal')], [
        ('Maturity', ['Release history, stars, commits, predecessor status']), ('Ecosystem and governance', ['Integrations, roadmap control, MCP and A2A support']),
        ('Total cost of ownership', ['Engineering ramp and maintenance vs fees that grow']), ('Regulated needs', ['Isolation, BAAs, residency, audit, model-risk files'])],
        first_w=220, banner=('BEYOND CAPABILITY', '9.6 gives a starting point; 11.7 verifies capability; these lenses make the decision defensible.', 'amber'))


def m1_maturity():
    return t_matrix([('Stars', 'gray'), ('Milestone', 'blue')], [
        ('LangGraph', ['38.1k', 'Continuous releases']), ('CrewAI', ['58.9k', 'Continuous releases']),
        ('Microsoft Agent Framework', ['12.6k', 'RC Feb → 1.0 GA Apr 2026']), ('OpenAI Agents SDK', ['28.6k', 'GA; major update Apr 2026'])],
        first_w=220, banner=('READ SIGNALS, NOT HYPE', 'AutoGen and Semantic Kernel moved to maintenance when Agent Framework reached 1.0. September 2026 figures.', 'blue'))


def m1_tco():
    return t_matrix([('Year 1', 'gray'), ('Year 2', 'gray'), ('Year 3', 'gray'), ('Total', 'amber')], [
        ('Self-host', ['80,500', '50,000', '50,000', '180,500']), ('Managed (+35%/yr usage)', ['60,000', '81,000', '109,350', '250,350'])],
        first_w=200, banner=('LOCK-IN IS NOT UNIFORM', 'Orchestration logic is costliest to leave; observability cheapest to swap. Hybrid: self-host orchestration, buy observability. Illustrative.', 'gray'))


def m1_score():
    g = [T(10, 22, 'SAME SCORES, DIFFERENT WEIGHTS · 12.1 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 56, 'Healthcare payer on Azure, PHI, multi-agent', 'tb'))
    sv, y = bars(10, 66, 230, 430, [('Agent Framework', 4.7, 'green', '4.70'), ('LangGraph', 4.1, 'teal', '4.10'), ('CrewAI', 4.0, 'teal', '4.00'), ('Agents SDK', 2.5, 'gray', '2.50')], 5, bar_h=22, gap=8)
    g.append(sv)
    g.append(T(10, y + 16, 'Cloud-neutral fintech, one agent, speed first', 'tb'))
    sv, y = bars(10, y + 26, 230, 430, [('CrewAI', 4.7, 'green', '4.70'), ('LangGraph', 3.8, 'teal', '3.80'), ('Agent Framework', 3.8, 'teal', '3.80'), ('Agents SDK', 3.8, 'teal', '3.80')], 5, bar_h=22, gap=8)
    g.append(sv)
    return svg(''.join(g))


def m2_project():
    return t_flow([('1 · Profile', 'your team', 'blue'), ('2 · Dimensions', 'and weights', 'amber'), ('3 · Evidence', 'cited scores', 'teal'), ('4 · TCO', 'three years', 'gray'), ('5 · Record', 'and review date', 'green')],
                  details=[['Cloud, data,', 'agents'], ['Sum to 1'], ['Source per', 'score'], ['At 3× usage'], ['Re-run when', 'facts change']],
                  banner=('MINI PROJECT · ABOUT 3 HOURS', 'Produce a one-page framework decision record for a real use case, with weights, cited scores, cost and a review date.', 'amber'))


def m2_next():
    return t_cards([
        ('PRACTICE', 'Run the notebook', ['Add your own dimension'], 'teal'),
        ('NEXT', '18.0 The complete journey', ['How every phase fits together'], 'amber'),
        ('PLANNED', 'More Phase 12 chapters', ['LangGraph, CrewAI, MCP, A2A deep dives'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Choose an agent framework with a documented, reproducible decision that survives budget and risk review.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 12's live chapter turns framework knowledge into a decision you can defend."),
        S(title='Phase 12 Map', svg=m0_map, acc='gray', bullets=['One live <b>chapter</b>', 'An <b>overview</b>', 'Top 5 <b>anti-patterns</b>', 'Press <b>M</b> to jump'], notes="More Phase 12 chapters are planned."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'A <b>snapshot</b> in time', 'Costs <b>illustrative</b>', '<b>Re-check</b> facts'], notes="Date anything you record about products."),
    ]),
    mod(1, 'Selecting a Framework', 'amber', 'Lenses', 'How do you choose a framework you can defend in review?',
        tp(1, [('Four lenses', 'beyond capability', 'teal'), ('Maturity', 'signals', 'blue'), ('Cost', 'three years', 'gray'), ('Scorecard', 'weights matter', 'amber')]),
        ['Read <b>maturity</b> signals', 'Estimate <b>TCO</b>', 'Add <b>regulated</b> needs', 'Document <b>weights</b>'], "A framework choice lasts years; make it explainable.",
        [S(title='Four Lenses', svg=m1_lenses, acc='teal', bullets=['<b>Maturity</b>', '<b>Ecosystem</b>', '<b>Cost</b>', '<b>Regulation</b>'], notes="Regulated buyers often find isolation and BAAs decisive."),
         S(title='Maturity Signals', svg=m1_maturity, acc='blue', bullets=['<b>Releases</b>', '<b>Stars</b>, commits', '<b>Predecessors</b>', '<b>Re-check</b>'], notes="September 2026 figures from each project's repository."),
         S(title='Three-Year Cost', svg=m1_tco, acc='gray', bullets=['Self-host: <b>180k</b>', 'Managed: <b>250k</b>', 'Usage <b>grows</b>', '<b>Hybrid</b> option'], notes="Illustrative, from a vendor-neutral analysis."),
         S(title='Same Scores, Different Weights', svg=m1_score, acc='amber', bullets=['Payer: <b>Agent Framework</b>', 'Fintech: <b>CrewAI</b>', 'Weights <b>decide</b>', '<b>Document</b> them'], notes="From the 12.1 notebook.")],
        [('Choosing by stars', 'Fails later review', 'All four lenses'), ('Hidden weights', 'Unexplainable decision', 'Write weights down'),
         ('Ignoring fee growth', 'Pricing cliff', 'Model 3× usage'), ('Uncited scores', 'Opinion as evidence', 'Cite every score'),
         ('One-off decision', 'Stale choice', 'Review date, re-run')],
        ['<b>Four</b> lenses', '<b>Weights</b>', '<b>Evidence</b>', '<b>Re-run</b>'], "Ask: what weights would your risk team set?"),
    dict(id=2, name='Wrap-up', c='gray', slides=[
        S(title='Mini Project: A Decision Record', svg=m2_project, acc='amber', bullets=['<b>Profile</b>', '<b>Weights</b>', '<b>Evidence</b>', '<b>Record</b>'], notes="The record is what a review board expects."),
        S(title='What’s Next', svg=m2_next, acc='green', bullets=['Run the <b>notebook</b>', 'Read <b>18.0</b>', 'Use <b>Go deeper</b>', 'More chapters <b>planned</b>'], notes="18.0 summarizes the journey from foundations to production."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

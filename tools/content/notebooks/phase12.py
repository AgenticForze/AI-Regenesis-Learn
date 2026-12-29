import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build
OUT = ROOT + '/notebooks/phase-12/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/agentic-frameworks-protocols-deep-dive/'
md = lambda t: ('md', t)
build(OUT + '12-1-framework-selection-scorecard.ipynb', [
    md(f"""# 12.1 Hands-on: A reproducible framework scorecard

Part of **Regenesis Learn** · Phase 12 · [Chapter 12.1]({SITE}12-1-framework-landscape-recap-and-selection-criteria)

**What you'll do**
- Score four frameworks for one team profile with explicit, documented weights
- See how the ranking changes for a different team
- Compare three-year total cost of ownership for self-hosting and a managed platform

**Time:** about 15 minutes. Plain Python only. Scores are 1 to 5 ratings drawn from facts in Chapters 9.2, 11.7 and 12.1 (as of September 2026); replace them with your own evidence. Cost figures are illustrative, from a vendor-neutral analysis cited in the chapter."""),
    md("## 1. One team: a healthcare payer on Azure, PHI in scope, multi-agent from day one"),
    ('code', """FRAMEWORKS = ['LangGraph', 'CrewAI', 'Microsoft Agent Framework', 'OpenAI Agents SDK']
DIMS = ['multi_agent_maturity', 'isolation_control', 'azure_fit', 'maturity_signal', 'iteration_speed']
SCORES = {  # 1-5, with the evidence noted in the chapter
    'LangGraph':                 dict(multi_agent_maturity=5, isolation_control=4, azure_fit=3, maturity_signal=5, iteration_speed=3),
    'CrewAI':                    dict(multi_agent_maturity=4, isolation_control=4, azure_fit=3, maturity_signal=5, iteration_speed=5),
    'Microsoft Agent Framework': dict(multi_agent_maturity=5, isolation_control=5, azure_fit=5, maturity_signal=4, iteration_speed=3),
    'OpenAI Agents SDK':         dict(multi_agent_maturity=3, isolation_control=2, azure_fit=1, maturity_signal=3, iteration_speed=5)}
def rank(weights):
    assert abs(sum(weights.values()) - 1) < 1e-9, 'weights must sum to 1'
    s = {f: sum(SCORES[f][d] * w for d, w in weights.items()) for f in FRAMEWORKS}
    return sorted(s.items(), key=lambda x: -x[1])
PAYER = dict(multi_agent_maturity=0.30, isolation_control=0.30, azure_fit=0.20, maturity_signal=0.10, iteration_speed=0.10)
for f, s in rank(PAYER): print(f'{f:28s} {s:.2f}')"""),
    md("## 2. A different team: a cloud-neutral fintech building one agent fast"),
    ('code', """FINTECH = dict(multi_agent_maturity=0.10, isolation_control=0.20, azure_fit=0.00, maturity_signal=0.20, iteration_speed=0.50)
for f, s in rank(FINTECH): print(f'{f:28s} {s:.2f}')"""),
    md("The scores did not change; the **weights** did, and so did the winner. That is why a selection must document its weights, not just its result."),
    md("## 3. Three-year total cost of ownership (illustrative)\nSelf-hosting: about 8,000 for observability, 25,000 for governance and scaling, then about 50,000 a year of maintenance. Managed: about 60,000 a year in platform fees for a 50-person company running 5 to 10 agents, growing with usage."),
    ('code', """def self_host(years, first_agent=10_000):
    return [first_agent + 8_000 + 25_000 + 50_000 * 0.75] + [50_000] * (years - 1)     # maintenance starts a quarter into year 1
def managed(years, growth=0.35):
    return [60_000 * (1 + growth) ** y for y in range(years)]
sh, mg = self_host(3), managed(3)
print(f'{"year":>4s} {"self-host":>10s} {"managed":>10s}')
for y in range(3): print(f'{y + 1:>4d} {sh[y]:>10,.0f} {mg[y]:>10,.0f}')
print(f'{"3 yr":>4s} {sum(sh):>10,.0f} {sum(mg):>10,.0f}')"""),
    md("Lock-in is not uniform: orchestration logic is the costliest layer to leave; observability is the cheapest to swap. A common hybrid: self-host the orchestration you least want to rewrite, buy managed observability."),
    md("## Try it\n1. Add a dimension your organization cares about (for example, data residency) and re-weight.\n2. Set usage growth to 0% and 80%. When does managed stay cheaper?\n3. Save the weights, scores and evidence as your selection record."),
])

import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys, json
from mkch import write, fd
js = lambda s: json.dumps(s, ensure_ascii=False)
D = 'phase-16-domain-deep-dives.html'
P = ROOT + '/docs/16-domain-deep-dives/'
NB = 'notebooks/phase-16/'
U = '/docs/domain-deep-dives/'
E = '/docs/enterprise-agentops-governance/'
A = '/docs/agentic-architectures/'
L = {'15.7': ('15.7 Governance and compliance', E + '15-7-governance-risk-and-compliance-nist-ai-rmf-iso-42001-eu-ai-act'),
     '15.9': ('15.9 Oversight', E + '15-9-responsible-ai-and-human-oversight-for-autonomous-agents'),
     '15.4': ('15.4 Security', E + '15-4-security-for-agentic-ai'),
     '15.5': ('15.5 Identity and permissions', E + '15-5-identity-access-and-permissions-for-agents'),
     '15.3': ('15.3 Observability', E + '15-3-observability-and-tracing-for-agents'),
     '15.10': ('15.10 Reference architecture', E + '15-10-enterprise-reference-architecture'),
     '15.11': ('15.11 Business case and ROI', E + '15-11-ai-product-strategy-business-case-roi-modeling-and-build-measure-learn'),
     '6.4': ('6.4 RAG architecture', '/docs/rag-knowledge-systems/6-4-rag-architecture-deep-dive'),
     '6.6': ('6.6 Knowledge graphs', '/docs/rag-knowledge-systems/6-6-knowledge-graphs-and-llms'),
     '10.6': ('10.6 Human-in-the-loop', A + '10-6-human-in-the-loop-patterns'),
     '10.7': ('10.7 Guardrails', A + '10-7-error-handling-self-correction-and-guardrails-in-agents'),
     '10.8': ('10.8 Autonomy levels', A + '10-8-agent-autonomy-levels-l0-l5-framework-compared'),
     '12.6': ('12.6 MCP deep dive', '/docs/agentic-frameworks-protocols-deep-dive/12-6-model-context-protocol-mcp-deep-dive-and-architecture'),
     '11.8': ('11.8 Multi-agent blueprints', '/docs/multi-agent-systems/11-8-multi-agent-reference-architecture-blueprints'),
     '18.1': ('18.1 Evals', '/docs/capstones-and-contributing/18-1-evals-measuring-ai-systems-you-can-trust')}

STEMS = {
 '16.1.1': 'finance/16-1-1-financial-services-regulatory-landscape-for-agentic-ai',
 '16.1.2': 'finance/16-1-2-research-copilot-agent',
 '16.1.3': 'finance/16-1-3-underwriting-agent',
 '16.1.4': 'finance/16-1-4-fraud-investigation-agent',
 '16.1.5': 'finance/16-1-5-compliance-monitoring-agent',
 '16.1.6': 'finance/16-1-6-quantitative-backtesting-and-algorithmic-execution-agent',
 '16.2.1': 'healthcare/16-2-1-healthcare-regulatory-landscape-hipaa-fda-samd-clinical-safety',
 '16.2.2': 'healthcare/16-2-2-clinical-documentation-agent',
 '16.2.3': 'healthcare/16-2-3-prior-authorization-agent',
 '16.2.4': 'healthcare/16-2-4-care-coordination-agent',
 '16.2.5': 'healthcare/16-2-5-clinical-trial-matching-agent',
 '16.3.1': 'telecom/16-3-1-network-operations-and-aiops-agent',
 '16.3.2': 'telecom/16-3-2-customer-care-agent',
 '16.3.3': 'telecom/16-3-3-churn-prevention-agent',
 '16.3.4': 'telecom/16-3-4-field-service-dispatch-agent',
 '16.3.5': 'telecom/16-3-5-tm-forum-open-api-integration',
 '16.3.6': 'telecom/16-3-6-network-slice-management-and-sla-optimization',
 '16.4': '16-4-cross-domain-patterns-and-lessons-learned'}
TITLES = {
 '16.1.1': 'Financial Services Regulatory Landscape for Agentic AI', '16.1.2': 'Research Copilot Agent', '16.1.3': 'Underwriting Agent',
 '16.1.4': 'Fraud-Investigation Agent', '16.1.5': 'Compliance-Monitoring Agent', '16.1.6': 'Quantitative Backtesting & Algorithmic Execution Agent',
 '16.2.1': 'Healthcare Regulatory Landscape: HIPAA, FDA SaMD & Clinical Safety', '16.2.2': 'Clinical Documentation Agent',
 '16.2.3': 'Prior-Authorization Agent', '16.2.4': 'Care-Coordination Agent', '16.2.5': 'Clinical-Trial-Matching Agent',
 '16.3.1': 'Network Operations & AIOps Agent', '16.3.2': 'Customer-Care Agent', '16.3.3': 'Churn-Prevention Agent',
 '16.3.4': 'Field-Service Dispatch Agent', '16.3.5': 'TM Forum Open API & CAMARA Integration', '16.3.6': 'Network Slice Management & SLA Optimization',
 '16.4': 'Cross-Domain Patterns & Lessons Learned'}
ORDER = list(STEMS)
NOTLEGAL = 'This chapter describes rules as of December 2026 for learning purposes. It is not legal, clinical or investment advice; confirm requirements with your compliance, legal and clinical safety teams.'


def fm(title, label, pos, ch, pre, tags):
    return (f'title: {js(title)}\nsidebar_label: {js(label)}\nsidebar_position: {pos}\nphase: 16\nchapter: "{ch}"\n'
            f'prerequisites: {js(pre)}\ntags: {js(tags)}\n')


def ct(cols, rows, caption):
    r = ',\n'.join('    {aspect: %s, values: [%s]%s}' % (js(a), ', '.join(js(v) for v in vals), ', decisive: true' if dec else '') for a, vals, dec in rows)
    return '<ComparisonTable\n  columns={[%s]}\n  rows={[\n%s,\n  ]}\n  caption=%s\n/>' % (', '.join(js(c) for c in cols), r, js(caption))


def nxt(ch):
    i = ORDER.index(ch)
    if i + 1 < len(ORDER):
        c = ORDER[i + 1]; return f'[{c} {TITLES[c]}]({U}{STEMS[c]}).'
    return '[Phase 17: Frontier Topics](/docs/frontier-topics), starting with [17.1 Autonomous, Long-Horizon Agents](/docs/frontier-topics/17-1-autonomous-long-horizon-agents).'


def W(ch, short, tags, pre, **c):
    i = ORDER.index(ch) + 1
    n = 4 + 5 * (i - 1)
    pos = int(ch.split('.')[-1]) if ch != '16.4' else 3
    c.update(fm=fm(TITLES[ch], f'{ch} {short}', pos, ch, pre, tags), ch=ch, deck=D, n=n,
             prereqs=[L[p] if p in L else (f'{p} {TITLES[p].split(":")[0]}', U + STEMS[p]) for p in pre], next=nxt(ch))
    write(P + STEMS[ch] + '.mdx', c)


def S(*links): return '**Sources:** ' + ' · '.join(f'[{t}]({u})' for t, u in links)


SR = ('Federal Reserve SR 26-2', 'https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm')
OCC = ('OCC news release 2026-29', 'https://www.occ.gov/news-issuances/news-releases/2026/nr-occ-2026-29.html')
MAS = ('MAS Guidelines on AI Risk Management', 'https://www.mas.gov.sg/-/media/mas-media-library/regulation/guidelines/bd/guidelines-on-artificial-intelligence-risk-management-for-financial-institutions/guidelines-on-artificial-intelligence-risk-management.pdf')
CMS = ('CMS-0057-F fact sheet', 'https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-prior-authorization-final-rule-cms-0057-f')
FDA = ('FDA: AI-enabled medical devices', 'https://www.fda.gov/medical-devices/digital-health-center-excellence/artificial-intelligence-enabled-medical-devices')
TMF = ('TM Forum: Level 4 autonomy', 'https://inform.tmforum.org/research-and-analysis/proofs-of-concept/level-4-autonomy-starts-with-showing-the-value/')

exec(open(_os.path.join(_HERE, 'ch16_fin.py')).read())
exec(open(_os.path.join(_HERE, 'ch16_hc.py')).read())
exec(open(_os.path.join(_HERE, 'ch16_tel.py')).read())

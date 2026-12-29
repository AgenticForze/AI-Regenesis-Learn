import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
W('16.1.1', 'Finance Regulation', ['finance', 'model-risk', 'sr-26-2', 'mas', 'eu-ai-act', 'dora'], ['15.7', '15.9'],
  level='Advanced', minutes=14, hands=10,
  summary='The rules that shape agentic AI in banks, insurers and asset managers in 2026: US model risk guidance (SR 26-2, which replaced SR 11-7), fair lending and conduct rules, the EU AI Act and DORA, and Singapore’s new MAS AI risk guidelines, mapped to one set of controls.',
  objectives=['Name the main regimes for financial AI in the US, EU and Singapore', 'Explain what changed when SR 26-2 replaced SR 11-7', 'Map an agent’s activities to the obligations that apply', 'Build one control set that serves several regimes'],
  minute=['In April 2026 US bank regulators replaced **SR 11-7** with **SR 26-2**, a shorter, risk-based model risk guidance. Generative and agentic AI are **outside its formal scope** and are expected to follow each bank’s own governance while an AI-specific request for information is prepared.',
          'Singapore’s **MAS** issued final **Guidelines on AI Risk Management** in October 2026, covering generative AI and AI agents, with a 12-month transition.',
          'In the EU, **credit scoring is high-risk** under the AI Act (obligations now from December 2027), and **DORA** governs ICT and third-party risk. One control set can serve all of them.'],
  why="Finance has more AI rules than almost any industry, and they overlap. Teams that map obligations once, by what the agent does, ship faster and pass audits; teams that treat each regulation as a separate project drown in paperwork.",
  idea='''### Start from what the agent does

Obligations follow **activities**, not technology: deciding on credit, giving advice, monitoring transactions, talking to customers, relying on a vendor model. Describe the agent by its activities, then map.

### The main regimes (December 2026)

| Regime | Who | What it asks |
| --- | --- | --- |
| SR 26-2 / OCC 2026-13 | US banks | Risk-based model inventory, validation, monitoring; GenAI and agents via your own governance for now |
| Fair lending (ECOA, Reg B) | US lenders | Specific reasons for adverse action; no prohibited bases or proxies |
| SEC / FINRA | US broker-dealers, advisers | Supervision, recordkeeping, conflicts, marketing rules |
| EU AI Act | EU market | Credit scoring and life/health insurance pricing are high-risk; transparency for chatbots |
| DORA | EU financial entities | ICT risk, resilience testing, third-party oversight |
| MAS AI guidelines | Singapore FIs | Inventory, risk materiality, lifecycle controls, board oversight, third-party AI |

### One control set

Inventory and tiering, independent validation, explainable decisions, fairness testing, disclosures, human review, vendor management, logging and monitoring. Each control cites the regimes it serves (15.7).

Step through the mapping.''',
  flow=fd('From agent activities to controls',
          [('a', 'Agent', 'activities', 80, 130, 110, 'model'), ('m', 'Map', 'regimes', 230, 130, 110, 'process'), ('us', 'US', 'SR 26-2, fair lending', 400, 50, 170, 'risk'),
           ('eu', 'EU', 'AI Act, DORA', 400, 130, 170, 'risk'), ('sg', 'Singapore', 'MAS AI guidelines', 400, 210, 170, 'risk'), ('c', 'Controls', 'one set', 600, 130, 120, 'data'), ('ev', 'Evidence', 'for audit', 730, 130, 100, 'output')],
          [('a', 'm'), ('m', 'us'), ('m', 'eu'), ('m', 'sg'), ('us', 'c'), ('eu', 'c'), ('sg', 'c'), ('c', 'ev')],
          [('Describe activities', 'Credit decision? Advice? Customer chat? Vendor model?', ['a'], []),
           ('Map to regimes', 'Each activity triggers obligations by jurisdiction.', ['m', 'us', 'eu', 'sg'], ['a>m', 'm>us', 'm>eu', 'm>sg']),
           ('Build one control set', 'Each control cites every regime it satisfies.', ['c'], ['us>c', 'eu>c', 'sg>c']),
           ('Keep evidence', 'Validation reports, tests and logs answer every examiner.', ['ev'], ['c>ev'])]),
  ex_title='mapping a credit assistant',
  example='''A small-business credit assistant operating in the US, EU and Singapore, using a vendor model, maps to **seven obligations**: SR 26-2 model risk, fair lending adverse-action reasons, EU AI Act high-risk (credit), EU Art. 50 disclosure, DORA third-party risk, MAS AI guidelines, and third-party accountability.

Those collapse into **nine controls** (inventory, validation, reasons, fairness tests, disclosure, human review of declines, vendor due diligence, logging, monitoring). Turning on AML monitoring or investment advice adds two more regimes and their controls.''',
  nb=NB + '16-1-1-finance-obligation-mapper.ipynb', nb_min=10, nb_title='Map an agent to its obligations',
  nb_text='You will describe an agent by its activities, map it to US, EU and Singapore obligations and print a control checklist. Then switch on AML and advice and see what is added.',
  mistakes=[('Treating GenAI as out of scope because SR 26-2 says so.', 'agents run with no validation or inventory.', 'SR 26-2 expects your own governance to cover them; MAS covers them explicitly.'),
            ('One project per regulation.', 'duplicate evidence and conflicting controls.', 'one control set mapped to many regimes.'),
            ('Mapping by technology.', 'the same model gets different treatment in different uses.', 'map by activity and decision impact.')],
  uc=dict(finance=[('Regional bank’s AI inventory', 'A bank had dozens of AI tools and no single list.', 'It inventoried every model and agent, tiered them by impact, complexity and reliance (the MAS materiality factors), and focused validation on the top tier.', 'Shadow AI in spreadsheets and SaaS tools escapes inventories.'),
                   ('Insurer entering the EU', 'A US insurer launched AI pricing for EU life products.', 'It treated pricing as high-risk under the AI Act, added risk management, data governance and human oversight, and reused its US validation evidence.', 'Dates moved in 2026 (AI Omnibus); track the current timeline.')],
          telecom=[('Telco launching a payments service', 'A mobile operator added lending for handsets.', 'Credit decisions brought it into fair lending and consumer credit rules, so it borrowed the bank control set.', 'Non-banks are often surprised which rules apply.')]),
  comparison=ct(['SR 11-7 (2011)', 'SR 26-2 (2026)'], [
      ('Approach', ['Detailed, often applied prescriptively', 'Principles-based and risk-based'], True),
      ('Tiering', ['Allowed, little room in practice', 'Emphasized: effort matches model risk'], False),
      ('GenAI and agents', ['Not addressed', 'Out of formal scope; own governance; AI RFI planned'], True),
      ('Also replaced', ['—', 'SR 21-8 (BSA/AML model risk)'], False)],
      'SR 26-2 keeps the core ideas of model risk management and gives banks more room to tier.'),
  quiz=[('What replaced SR 11-7 in April 2026?', ['SR 26-2 revised model risk guidance', 'The EU AI Act', 'DORA', 'Nothing'], 0, 'Issued by the Fed, OCC and FDIC.'),
        ('How does SR 26-2 treat generative and agentic AI?', ['Bans them', 'Outside formal scope; follow your own governance, with an AI RFI planned', 'Requires FDA approval', 'Exempts them from everything'], 1, 'Not exempt from risk management.'),
        ('What do MAS’s 2026 guidelines cover?', ['Only trading', 'AI risk management in financial institutions, including GenAI and agents', 'Only banks over 1 trillion', 'Telecom'], 1, 'With proportionality.'),
        ('Under the EU AI Act, which finance use is high-risk?', ['Email drafting', 'Creditworthiness assessment', 'Meeting summaries', 'Code review'], 1, 'Annex III.'),
        ('Why map by activity?', ['It is shorter', 'Obligations follow what the agent does, not the technology', 'Regulators require it', 'It avoids audits'], 1, 'Same model, different uses.')],
  takeaways=['Map obligations by activity.', 'SR 26-2 replaced SR 11-7; agents follow your governance.', 'One control set, many regimes.'],
  deeper='SR 26-2, MAS guidelines and the EU timeline',
  deeper_md=f'''### SR 26-2

On 17 April 2026 the Federal Reserve, OCC and FDIC issued revised model risk management guidance (Fed SR 26-2, OCC Bulletin 2026-13), superseding SR 11-7 and SR 21-8. It is expected to be most relevant to banks over 30 billion in assets, is principles-based, and states that generative and agentic AI are novel and outside its scope; the agencies plan a request for information on banks’ use of AI, including agentic AI.

### MAS

MAS issued Guidelines on AI Risk Management on 7 October 2026 after a November 2025 consultation. They apply to all financial institutions proportionately: AI inventories, risk materiality assessment (at least impact, complexity and reliance), lifecycle controls and board oversight. Third-party AI does not move accountability away from the institution. They take effect after a 12-month transition.

### EU

The AI Omnibus (2026) moved Annex III high-risk obligations to 2 December 2027. DORA has applied since January 2025.

{NOTLEGAL}

{S(SR, OCC, MAS, ('Orrick summary of the revised guidance', 'https://www.orrick.com/de-DE/Insights/2026/04/Agencies-Overhaul-Model-Risk-Management-Guidance-for-Banks-Heres-What-Changed'))}'''),

W('16.1.2', 'Research Copilot', ['finance', 'research', 'rag', 'citations', 'grounding'], ['6.4', '16.1.1'],
  level='Advanced', minutes=12, hands=10,
  summary='A research copilot for analysts reads filings, transcripts and research, answers with citations, and checks every number against its source before an analyst sees it.',
  objectives=['Design retrieval over filings and transcripts', 'Require citations and check numbers against sources', 'Handle material non-public information and research rules', 'Measure copilot quality with analyst-graded evals'],
  minute=['A research copilot answers analyst questions from **filings, transcripts and internal research**, always with citations.',
          'The killer failure is a **wrong number that looks right**. Every figure must trace to the cited source, checked by code.',
          'Information barriers matter: the copilot must respect **MNPI walls** and entitlements, and outputs used externally follow research rules.'],
  why="Analysts spend much of their time finding and reconciling numbers. A copilot that gets them faster saves hours, but one wrong figure in a client note costs more than all the time saved.",
  idea='''### The pipeline

Retrieve from licensed sources with entitlement filters; generate an answer as **claims with citations**; verify each claim (numbers, dates, names) against the cited passage; send failures back to the model or flag them to the analyst.

### What makes finance different

| Issue | Response |
| --- | --- |
| Numbers dominate | Structured extraction plus number verification |
| MNPI and walls | Entitlements at retrieval, by user and deal team |
| Point in time | Answer as of a date; avoid look-ahead in backtests (16.1.6) |
| Licensing | Respect data vendor terms for storage and display |
| Research rules | Analyst remains author; supervisory review for published work |

Step through a question.''',
  flow=fd('A research copilot with verification',
          [('q', 'Question', 'analyst', 80, 130, 110, 'input'), ('e', 'Entitle', 'walls, licenses', 230, 130, 130, 'risk'), ('r', 'Retrieve', 'filings, calls', 390, 130, 130, 'data'),
           ('g', 'Draft', 'claims + citations', 550, 130, 150, 'model'), ('v', 'Verify', 'numbers vs source', 550, 220, 160, 'decision'), ('o', 'Answer', 'to analyst', 720, 130, 110, 'output')],
          [('q', 'e'), ('e', 'r'), ('r', 'g'), ('g', 'v'), ('v', 'g', ", dashed: true, label: 'fix'"), ('v', 'o')],
          [('Check entitlements', 'Retrieve only what this analyst may see.', ['q', 'e'], ['q>e']),
           ('Retrieve sources', 'Filings, transcripts, research, as of a date.', ['r'], ['e>r']),
           ('Draft with citations', 'Each claim names its source passage.', ['g'], ['r>g']),
           ('Verify, then answer', 'Unsupported figures go back or are flagged.', ['v', 'o'], ['g>v', 'v>g', 'v>o'])]),
  ex_title='catching a wrong figure',
  example='''Asked for ACME’s revenue, margin and net debt, the draft makes three claims. Revenue (12.4 billion) and margin (18.2%) match the 10-K passage. The draft says net debt **fell to 2.4 billion**; the cited page says **3.1 billion**. The number check fails that claim and shows the analyst the source sentence.''',
  nb=NB + '16-1-2-research-copilot-grounding.ipynb', nb_min=10, nb_title='A research copilot that checks its numbers',
  nb_text='You will retrieve passages from synthetic filings, draft claims with citations and check every number. Then add a guidance claim and check it.',
  mistakes=[('Trusting fluent answers.', 'a wrong figure reaches a client note.', 'verify numbers against cited passages in code.'),
            ('Ignoring walls.', 'MNPI leaks across teams.', 'entitlements at retrieval time.'),
            ('No as-of date.', 'answers mix old and new data.', 'stamp every answer with its data date.')],
  uc=dict(finance=[('Earnings-season prep', 'Analysts had hours to digest dozens of reports.', 'The copilot drafts variance tables with citations; analysts review flagged figures first.', 'Vendor data licenses may limit storage.'),
                   ('Credit research', 'Credit analysts compared covenants across indentures.', 'Retrieval over indentures extracts covenant terms with page citations.', 'Legal wording needs exact quotes, not paraphrase.')],
          healthcare=[('Literature copilot', 'Medical affairs teams answer clinician questions from studies.', 'The same claim-and-verify pattern checks dosages and outcomes against papers.', 'Off-label claims follow promotional rules.')]),
  comparison=ct(['Generic chat', 'Research copilot'], [
      ('Sources', ['Model memory', 'Licensed filings and research, entitled'], True),
      ('Numbers', ['Unchecked', 'Verified against citations'], True),
      ('Audit', ['None', 'Claims, sources and checks logged'], False)],
      'Citations plus verification turn a chatbot into a research tool.'),
  quiz=[('What is the most damaging copilot failure in research?', ['Slow answers', 'A wrong number that looks right', 'Short answers', 'Formatting'], 1, 'It reaches clients.'),
        ('How are figures checked?', ['By trust', 'Against the cited passage, in code', 'By another model only', 'Not at all'], 1, 'Deterministic check.'),
        ('What enforces MNPI walls?', ['Prompts', 'Entitlements at retrieval', 'Disclaimers', 'Nothing'], 1, 'Before the model sees data.'),
        ('In the notebook, which claim failed?', ['Revenue', 'Margin', 'Net debt', 'All'], 2, 'Source said 3.1 billion.'),
        ('Who authors published research?', ['The copilot', 'The analyst, with supervisory review', 'The vendor', 'Nobody'], 1, 'Rules apply to people.')],
  takeaways=['Cite every claim.', 'Verify numbers in code.', 'Entitle at retrieval.'],
  deeper='extraction, evaluation and research rules',
  deeper_md=f'''### Structured extraction

For financial statements, extract tables (XBRL where available) into structured data and answer numeric questions with code, not free text. Use retrieval for narrative context.

### Evaluation

Build a golden set of analyst questions with known answers and sources (18.1). Track citation precision, numeric accuracy and the rate of flagged claims; review a sample weekly.

### Rules

Published research is subject to conduct and supervisory rules (in the US, FINRA rules on research reports and communications). The analyst remains responsible; log the copilot’s contribution.

{NOTLEGAL}'''),

W('16.1.3', 'Underwriting', ['finance', 'underwriting', 'credit', 'fair-lending', 'explainability'], ['16.1.1', '15.9'],
  level='Advanced', minutes=14, hands=15,
  summary='An underwriting agent gathers documents, extracts facts and scores applications with transparent factors, produces adverse-action reasons, and sends borderline cases to underwriters, with fairness monitoring throughout.',
  objectives=['Split underwriting into gather, extract, score and decide', 'Generate specific reasons for declines', 'Design a human review band', 'Monitor outcomes by group'],
  minute=['Let agents do the **gathering and extraction** (bank statements, tax returns, financials); keep the **decision** on a validated, explainable model and people.',
          'Declines need **specific principal reasons** (fair lending rules in the US). Transparent factors make reasons accurate.',
          'Route the **borderline band** to underwriters and **monitor approval and error rates by group**.'],
  why="Underwriting is slow because of documents, not decisions. Agents can cut days to hours, but a credit decision affects someone’s business or home, and regulators expect explainable, fair and validated models.",
  idea='''### Where the agent helps

| Step | Agent role | Control |
| --- | --- | --- |
| Gather | Request and chase documents | Customer consent, secure upload |
| Extract | Read statements, compute ratios | Spot-check accuracy; flag low confidence |
| Score | Call the validated model | Model in inventory, validated (16.1.1) |
| Decide | Auto-approve clear cases; route the middle | Human review band |
| Explain | Principal reasons for declines | Reasons match the model’s drivers |

### Reasons

Reasons come from the model’s actual drivers (for example, the factors that pulled this score furthest below a reference), not a model’s guess about why.

### Fairness

Protected attributes are excluded from scoring but used for **monitoring** (where lawful) to catch proxies.

Step through an application.''',
  flow=fd('An underwriting flow',
          [('d', 'Documents', 'gather', 80, 130, 110, 'input'), ('x', 'Extract', 'ratios', 220, 130, 110, 'model'), ('s', 'Score', 'validated model', 370, 130, 140, 'process'),
           ('b', 'Band', 'approve, review, decline', 540, 130, 170, 'decision'), ('h', 'Underwriter', 'middle band', 720, 60, 130, 'risk'), ('r', 'Reasons', 'for declines', 720, 200, 120, 'output'), ('f', 'Fairness', 'monitor', 370, 220, 120, 'data')],
          [('d', 'x'), ('x', 's'), ('s', 'b'), ('b', 'h'), ('b', 'r'), ('s', 'f', ", dashed: true")],
          [('Gather and extract', 'The agent collects documents and computes ratios.', ['d', 'x'], ['d>x']),
           ('Score', 'A validated, explainable model scores the case.', ['s'], ['x>s']),
           ('Band the decision', 'Clear cases auto-process; the middle goes to people.', ['b', 'h'], ['s>b', 'b>h']),
           ('Explain and monitor', 'Declines get reasons; outcomes are monitored by group.', ['r', 'f'], ['b>r', 's>f'])]),
  ex_title='bands, reasons and group outcomes',
  example='''On 10,000 synthetic applications, the bands produce **6,644 approvals, 1,565 human reviews and 1,791 declines**. A typical decline’s principal reasons: **late payments** and **debt-to-income**.

Group is not an input, and outcomes match: group A 67% approved, group B 66%; both 16% review. Widening the review band sends more cases to people, a direct cost-versus-control trade.''',
  nb=NB + '16-1-3-underwriting-with-reasons.ipynb', nb_min=15, nb_title='Underwriting with reasons and a review band',
  nb_text='You will score synthetic applications with transparent factors, generate decline reasons and compare outcomes by group. Then widen the review band.',
  mistakes=[('Letting an LLM decide credit.', 'unexplainable, unvalidated decisions.', 'the agent prepares; a validated model and people decide.'),
            ('Reasons that do not match the model.', 'adverse-action notices are inaccurate.', 'derive reasons from model drivers.'),
            ('No group monitoring.', 'proxies create unnoticed disparities.', 'monitor approvals and errors by group.')],
  uc=dict(finance=[('Small-business lending', 'Applications took a week because of document review.', 'The agent extracts cash flow from bank statements in minutes; underwriters handle the middle band.', 'Extraction errors flow into scores; sample and audit.'),
                   ('Insurance underwriting', 'Commercial property submissions arrive as long PDFs.', 'The agent extracts exposures and flags missing data; underwriters price.', 'EU life and health pricing is high-risk under the AI Act.')],
          healthcare=[('Patient financing', 'A hospital offered payment plans.', 'Same pattern: transparent factors, reasons and review for declines.', 'Consumer credit rules apply.')]),
  comparison=ct(['Agent prepares', 'Agent decides'], [
      ('Explainability', ['Model reasons, validated', 'Hard to explain'], True),
      ('Regulatory fit', ['Matches model risk and fair lending', 'High scrutiny'], True),
      ('Speed', ['Most of the gain', 'Marginally more'], False)],
      'Most of the speed comes from documents, so let agents prepare and keep decisions explainable.'),
  quiz=[('Where do agents add most value in underwriting?', ['Final decisions', 'Gathering and extracting documents', 'Setting interest rates', 'Marketing'], 1, 'Documents cause delay.'),
        ('Where should decline reasons come from?', ['A model’s guess', 'The scoring model’s actual drivers', 'A template', 'The customer'], 1, 'Accuracy matters.'),
        ('What is the review band?', ['All cases', 'Borderline scores sent to underwriters', 'Approvals', 'Declines'], 1, 'People handle uncertainty.'),
        ('Why monitor by group if group is not an input?', ['No reason', 'Proxies can create disparities', 'Regulators forbid it', 'For marketing'], 1, 'Monitor outcomes.'),
        ('In the notebook, what were group approval rates?', ['67% and 66%', '90% and 10%', '50% and 20%', '0% and 100%'], 0, 'Group was not an input.')],
  takeaways=['Agents prepare; validated models and people decide.', 'Reasons from real drivers.', 'Monitor outcomes by group.'],
  deeper='adverse action, validation and fairness testing',
  deeper_md=f'''### Adverse action

US lenders must give specific principal reasons for adverse action under ECOA and Regulation B; the CFPB has said complex models do not excuse vague reasons. Store reasons with the decision.

### Validation

The scoring model belongs in the model inventory with independent validation (SR 26-2). The extraction agent needs its own testing: accuracy by document type, with confidence thresholds.

### Fairness

Test for disparate impact and proxies; compare error rates as well as approval rates (15.9). Document less discriminatory alternatives considered.

{NOTLEGAL}'''),

W('16.1.4', 'Fraud Investigation', ['finance', 'fraud', 'aml', 'graph', 'investigation'], ['6.6', '10.6'],
  level='Advanced', minutes=12, hands=15,
  summary='A fraud-investigation agent links accounts through shared devices, IPs and payees, gathers evidence across systems and drafts a case narrative that cites every fact, while investigators decide and file reports.',
  objectives=['Link entities into a network from shared attributes', 'Assemble evidence across systems', 'Draft case narratives where every sentence cites evidence', 'Keep decisions and filings with investigators'],
  minute=['Fraud and AML alerts pile up; most investigator time goes to **gathering evidence**, not judging it.',
          'An agent can **link accounts** (shared devices, IPs, payees), pull transactions and **draft the case narrative** with citations.',
          'Investigators **decide**, take account actions and file reports such as SARs; the agent never tips off or acts on accounts.'],
  why="Banks spend heavily on alert review, and most alerts are false positives. Cutting the evidence-gathering time per alert lets the same team clear backlogs and focus on real fraud rings.",
  idea='''### The investigation loop

Start from an alert; expand the **entity graph** (accounts, devices, IPs, payees, people); pull activity for the linked entities; summarize patterns; draft a narrative where each statement points to evidence; queue for the investigator.

### Guardrails

| Risk | Control |
| --- | --- |
| Tipping off | No customer contact; no account actions by the agent |
| Hallucinated facts | Every narrative sentence cites an evidence item |
| Over-linking | Show link types and strength; investigators prune |
| Privacy | Access limited to the case; logged |

Step through an alert.''',
  flow=fd('Fraud investigation',
          [('al', 'Alert', 'transaction', 80, 130, 100, 'input'), ('g', 'Link', 'entity graph', 220, 130, 120, 'data'), ('ev', 'Evidence', 'across systems', 380, 130, 140, 'process'),
           ('n', 'Narrative', 'cites evidence', 550, 130, 140, 'model'), ('i', 'Investigator', 'decides, files', 720, 130, 130, 'risk')],
          [('al', 'g'), ('g', 'ev'), ('ev', 'n'), ('n', 'i'), ('i', 'g', ", dashed: true, label: 'prune'")],
          [('Start from the alert', 'One suspicious transfer.', ['al'], []),
           ('Expand the graph', 'Shared devices, IPs and payees link accounts.', ['g'], ['al>g']),
           ('Gather evidence', 'Activity for linked entities, from each system.', ['ev'], ['g>ev']),
           ('Draft and hand over', 'A cited narrative; the investigator decides.', ['n', 'i'], ['ev>n', 'n>i', 'i>g'])]),
  ex_title='finding the ring',
  example='''Starting from acc1, shared device **D9** links acc2 and acc3, payee **P77** links acc3 and acc4, and IP **10.0.0.8** links acc1 and acc4: a four-account ring. The draft narrative lists three numbered evidence items and recommends escalation, with **no action taken by the agent**.''',
  nb=NB + '16-1-4-fraud-investigation-links.ipynb', nb_min=15, nb_title='Fraud investigation: links, evidence and a case narrative',
  nb_text='You will link accounts through shared attributes, list the evidence and draft a cited case narrative. Then add a link and watch the ring grow.',
  mistakes=[('Letting the agent freeze accounts.', 'errors hurt customers and may tip off.', 'actions stay with investigators.'),
            ('Narratives without citations.', 'reports contain unsupported claims.', 'every sentence cites evidence.'),
            ('Linking on weak attributes.', 'innocent customers swept in (shared Wi-Fi).', 'weight links and let investigators prune.')],
  uc=dict(finance=[('Authorized push-payment fraud', 'Victims were tricked into sending money to mule accounts.', 'The agent maps mule networks from payee and device links and drafts cases for the fraud team.', 'Speed matters: funds move within minutes.'),
                   ('AML alert triage', 'Thousands of monitoring alerts a month.', 'The agent assembles evidence and drafts dispositions; investigators approve or escalate.', 'BSA model validation expectations apply.')],
          telecom=[('SIM-swap fraud', 'Account takeovers followed SIM swaps.', 'Banks check CAMARA SIM-swap APIs (16.3.5) before high-risk payments; linked cases go to investigators.', 'Coverage varies by operator.')]),
  comparison=ct(['Manual investigation', 'Agent-assisted'], [
      ('Evidence gathering', ['Hours across systems', 'Minutes, automated'], True),
      ('Decision', ['Investigator', 'Investigator'], True),
      ('Narrative', ['Written from scratch', 'Drafted with citations, edited'], False)],
      'The agent speeds evidence work; judgment and filings stay human.'),
  quiz=[('Where does most investigator time go?', ['Deciding', 'Gathering evidence', 'Filing', 'Meetings'], 1, 'The agent targets this.'),
        ('What links accounts in the graph?', ['Names only', 'Shared devices, IPs, payees and similar attributes', 'Balances', 'Branches'], 1, 'Entity resolution.'),
        ('Who files suspicious activity reports?', ['The agent', 'Investigators', 'Customers', 'Vendors'], 1, 'Human responsibility.'),
        ('Why must narratives cite evidence?', ['Style', 'To prevent unsupported claims', 'Length', 'Speed'], 1, 'Reports must be accurate.'),
        ('In the notebook, how many accounts were in the ring?', ['2', '4', '6', '1'], 1, 'acc1 to acc4.')],
  takeaways=['Graph first, then evidence.', 'Cite every sentence.', 'Investigators decide and file.'],
  deeper='graphs, scoring and regulatory duties',
  deeper_md=f'''### Graphs

Entity resolution and graph analytics (6.6) find rings that row-by-row rules miss. Store link provenance so investigators see why two entities connect.

### Scoring and prioritization

Rank cases by risk and value at stake; measure the agent by time-to-disposition and the share of escalations that investigators confirm.

### Duties

Suspicious activity reporting, confidentiality (no tipping off) and record retention apply regardless of tooling. AML/BSA models fall under model risk management (SR 26-2 replaced SR 21-8 as well).

{NOTLEGAL}'''),

W('16.1.5', 'Compliance Monitoring', ['finance', 'surveillance', 'compliance', 'communications'], ['16.1.1', '18.1'],
  level='Advanced', minutes=12, hands=10,
  summary='A compliance-monitoring agent reviews communications and activity for conduct risks (off-channel moves, promissory language, concealment, pressure), measured by precision and recall, with reviewers deciding.',
  objectives=['Describe common communications-surveillance risks', 'Combine rules and models for detection', 'Measure precision and recall against labeled data', 'Design a prioritized reviewer queue'],
  minute=['Firms must supervise employee communications; regulators have fined firms heavily for **off-channel messaging** (WhatsApp, Signal).',
          'Rules catch exact phrases but miss paraphrases; models catch more but need **precision and recall** measured on labeled data.',
          'The agent **prioritizes** and explains; compliance reviewers decide and escalate.'],
  why="Surveillance teams drown in false positives from keyword lexicons. Better triage means real misconduct gets found sooner and reviewers spend time on what matters.",
  idea='''### Risk categories

| Category | Example |
| --- | --- |
| Off-channel | Moving a client conversation to personal messaging |
| Promissory | Guaranteeing returns |
| Concealment | Asking to delete messages |
| Pressure | Urging a customer not to think |
| Market abuse | Sharing inside information |

### Rules plus models

Start with precise rules; add a classifier for paraphrases; an LLM explains why a message was flagged and groups related messages into a case.

### Measure

Label a sample; report **precision** (flags that are real) and **recall** (real issues flagged). Track both by channel and language.

Step through a message.''',
  flow=fd('Communications surveillance',
          [('m', 'Messages', 'all channels', 80, 130, 120, 'input'), ('r', 'Rules', 'precise', 240, 60, 100, 'process'), ('c', 'Classifier', 'paraphrases', 240, 200, 120, 'model'),
           ('p', 'Prioritize', 'and explain', 420, 130, 130, 'decision'), ('q', 'Reviewer', 'decides', 600, 130, 110, 'risk'), ('l', 'Labels', 'improve', 740, 130, 100, 'data')],
          [('m', 'r'), ('m', 'c'), ('r', 'p'), ('c', 'p'), ('p', 'q'), ('q', 'l'), ('l', 'c', ", dashed: true")],
          [('Capture all channels', 'Including approved messaging apps.', ['m'], []),
           ('Detect', 'Rules for precision, a classifier for paraphrase.', ['r', 'c'], ['m>r', 'm>c']),
           ('Prioritize', 'Score, group and explain.', ['p'], ['r>p', 'c>p']),
           ('Review and learn', 'Decisions become labels.', ['q', 'l'], ['p>q', 'q>l', 'l>c'])]),
  ex_title='rules on nine messages',
  example='''Four rules flag five of nine messages: two off-channel requests, a guaranteed return, a request to delete a chat and a pressure tactic. All five are real issues (**precision 100%**), and no labeled issue is missed (**recall 100%**) on this tiny set. “Returns are not guaranteed” and “guaranteed parking” are correctly left alone by the narrow pattern, but “ping me on my other number” would slip past every rule.''',
  nb=NB + '16-1-5-communications-surveillance.ipynb', nb_min=10, nb_title='Communications surveillance with a review queue',
  nb_text='You will flag messages with rules and measure precision and recall. Then add a paraphrase and write a rule that catches it without false positives.',
  mistakes=[('Broad keyword lists.', 'reviewers drown in false positives.', 'precise rules plus a classifier, measured.'),
            ('Reporting only precision.', 'missed misconduct is invisible.', 'measure recall on labeled samples.'),
            ('Ignoring languages and slang.', 'gaps in multilingual teams.', 'evaluate by language and channel.')],
  uc=dict(finance=[('Off-channel monitoring', 'A broker-dealer needed to show supervision of messaging.', 'The agent flags requests to move off approved channels and groups them by employee.', 'Capture must include approved apps.'),
                   ('Marketing review', 'Advisers’ social posts needed review.', 'The agent checks posts against marketing rules and flags performance claims.', 'Final approval by a principal.')],
          healthcare=[('Promotional compliance', 'Pharma reps’ messages to clinicians needed review.', 'Same rules-plus-model triage for off-label claims.', 'Different rules, same pattern.')]),
  comparison=ct(['Lexicon only', 'Rules + model + reviewer'], [
      ('False positives', ['Very high', 'Lower, prioritized'], True),
      ('Paraphrases', ['Missed', 'Caught by classifier'], True),
      ('Measurement', ['Rare', 'Precision and recall tracked'], False)],
      'Layered detection with measured quality beats long keyword lists.'),
  quiz=[('What has drawn large fines in communications compliance?', ['Long emails', 'Off-channel messaging', 'Typos', 'Emoji'], 1, 'Unapproved apps.'),
        ('What does recall measure?', ['Share of flags that are real', 'Share of real issues that are flagged', 'Speed', 'Cost'], 1, 'Misses matter.'),
        ('Why add a classifier to rules?', ['Rules are illegal', 'To catch paraphrases', 'To remove reviewers', 'Cost'], 1, 'Rules miss variants.'),
        ('Who decides on flagged messages?', ['The agent', 'Compliance reviewers', 'The employee', 'Nobody'], 1, 'Human judgment.'),
        ('In the notebook, why was “returns are not guaranteed” not flagged?', ['Luck', 'The pattern required promissory wording', 'It was deleted', 'No rules ran'], 1, 'Narrow pattern.')],
  takeaways=['Layer rules, models and people.', 'Measure precision and recall.', 'Prioritize and explain.'],
  deeper='recordkeeping, evaluation and model risk',
  deeper_md=f'''### Recordkeeping

US broker-dealers must preserve business communications (SEC Rule 17a-4) and supervise them (FINRA Rule 3110). Surveillance starts with complete capture.

### Evaluation

Seed tests with synthetic misconduct, measure recall regularly and review a random sample of unflagged messages (18.1).

### Model risk

Surveillance models belong in the model inventory; changes to lexicons and classifiers go through change control and validation.

{NOTLEGAL}'''),

W('16.1.6', 'Quant & Execution', ['finance', 'quant', 'backtesting', 'execution', 'pre-trade-risk'], ['16.1.1', '10.7'],
  level='Advanced', minutes=14, hands=15,
  summary='Agents can speed up quant research and propose trades, but backtests are easy to fool and markets punish errors in milliseconds. This chapter covers honest backtesting and deterministic pre-trade controls around execution agents.',
  objectives=['Recognize look-ahead bias, overfitting and ignored costs', 'Design an agent-assisted research workflow', 'Place deterministic pre-trade risk checks around agents', 'Describe kill switches and market-access controls'],
  minute=['Agents can write research code fast, which makes **bad backtests** fast too: look-ahead bias, survivorship bias, overfitting and ignored costs.',
          'Any agent that proposes orders sits behind **deterministic pre-trade checks**: limits, restricted lists, volume caps and kill switches.',
          'Market-access rules require these controls to be under the firm’s direct control; the model is never the last line of defense.'],
  why="An overfit strategy loses money slowly; a broken execution loop can lose it in minutes. Quant teams that use agents need stronger research hygiene and harder controls, not weaker ones.",
  idea='''### Backtest hygiene

| Trap | What happens | Guard |
| --- | --- | --- |
| Look-ahead | Uses tomorrow’s data today | Point-in-time data; shift signals |
| Survivorship | Only today’s survivors tested | Full historical universe |
| Overfitting | Many tries, one lucky winner | Holdout periods; count trials |
| Costs ignored | Paper profits, real losses | Fees, spread, impact |

### Agents in research

Agents write and run research code, but every result passes a **review checklist** and an out-of-sample test before a human approves it.

### Execution

Agents may propose or schedule orders; **pre-trade checks** approve, resize or reject them; kill switches stop everything. Limits live outside the model.

Step through an order.''',
  flow=fd('Agent-proposed orders behind controls',
          [('i', 'Idea', 'research agent', 80, 130, 120, 'model'), ('b', 'Backtest', 'honest', 240, 130, 110, 'process'), ('h', 'Approve', 'person', 390, 130, 100, 'risk'),
           ('o', 'Order', 'proposed', 530, 130, 110, 'model'), ('c', 'Pre-trade', 'limits', 680, 130, 120, 'decision'), ('k', 'Kill switch', 'always on', 680, 220, 130, 'risk'), ('m', 'Market', '', 680, 45, 100, 'output')],
          [('i', 'b'), ('b', 'h'), ('h', 'o'), ('o', 'c'), ('c', 'm'), ('k', 'c', ", dashed: true")],
          [('Research', 'An agent drafts and tests an idea.', ['i', 'b'], ['i>b']),
           ('Approve', 'A person approves the strategy after out-of-sample tests.', ['h'], ['b>h']),
           ('Propose orders', 'The execution agent proposes orders.', ['o'], ['h>o']),
           ('Check, then trade', 'Deterministic checks decide; a kill switch stands by.', ['c', 'k', 'm'], ['o>c', 'c>m', 'k>c'])]),
  ex_title='a bug that looks like genius',
  example='''On 2,000 days of random-walk prices, a 20-day momentum strategy with 5 bps costs returns **−56%** (Sharpe −0.45). A look-ahead bug that uses tomorrow’s return returns **+1,588%** with a Sharpe of **21**. Suspiciously good results are bugs until proven otherwise.

Pre-trade checks: a 500k ACME order is **accepted**; 1.5m is **rejected** (position limit); 600k of BETA is **resized** (over 10% of daily volume); XYZ is **rejected** (restricted list).''',
  nb=NB + '16-1-6-backtest-and-pre-trade-checks.ipynb', nb_min=15, nb_title='Backtesting honestly, then pre-trade checks',
  nb_text='You will backtest momentum, see how look-ahead bias inflates results and run proposed orders through pre-trade checks. Then raise costs.',
  mistakes=[('Believing a high Sharpe.', 'a look-ahead bug goes live.', 'shift signals, use point-in-time data, test out of sample.'),
            ('Limits inside prompts.', 'the model can talk itself past them.', 'deterministic pre-trade checks outside the model.'),
            ('No kill switch.', 'a runaway loop trades until someone notices.', 'automatic and manual kill switches.')],
  uc=dict(finance=[('Research acceleration', 'Quants spent days on data plumbing.', 'An agent writes data pipelines and first-cut backtests; a checklist catches common traps before review.', 'Track how many variants were tried.'),
                   ('Execution scheduling', 'Traders split large orders manually.', 'An agent proposes child orders; pre-trade checks and volume caps decide what goes out.', 'Market-access controls must be firm-controlled.')],
          telecom=[('Capacity trading', 'An operator traded spare capacity with partners.', 'The same proposal-then-limits pattern governs automated deals.', 'Contract limits are the guardrail.')]),
  comparison=ct(['Agent in research', 'Agent in execution'], [
      ('Main risk', ['False discoveries', 'Fast financial loss'], True),
      ('Key control', ['Hygiene checklist, holdouts, human approval', 'Pre-trade checks, kill switch'], True),
      ('Speed of harm', ['Slow', 'Milliseconds to minutes'], False)],
      'Research needs rigor; execution needs hard limits outside the model.'),
  quiz=[('What is look-ahead bias?', ['Using future information in a backtest', 'Trading early', 'A fee', 'A chart'], 0, 'A bug.'),
        ('Where should trading limits live?', ['In the prompt', 'In deterministic pre-trade checks outside the model', 'In a spreadsheet', 'Nowhere'], 1, 'Model is not the last line.'),
        ('In the notebook, what Sharpe did the look-ahead bug show?', ['About 21', 'About 1', 'About −0.45', 'Zero'], 0, 'Too good to be true.'),
        ('What does a 10% of ADV rule do?', ['Raises fees', 'Limits orders relative to average daily volume', 'Picks stocks', 'Sets prices'], 1, 'Market impact.'),
        ('Why count backtest trials?', ['Billing', 'Many tries inflate the best result by chance', 'Speed', 'Compliance only'], 1, 'Overfitting.')],
  takeaways=['Suspicious backtests are bugs.', 'Limits outside the model.', 'Always a kill switch.'],
  deeper='market-access rules and research governance',
  deeper_md=f'''### Market access

In the US, SEC Rule 15c3-5 requires broker-dealers with market access to have pre-trade risk controls under their direct control; the EU’s MiFID II RTS 6 sets similar algorithmic trading controls, including kill functionality and testing.

### Research governance

Keep a research log of every variant tried; use walk-forward tests and deflated Sharpe ratios; require code review for agent-written research code.

### Models

Pricing and risk models remain within model risk management (SR 26-2); trading algorithms follow change control and testing before deployment.

{NOTLEGAL}'''),

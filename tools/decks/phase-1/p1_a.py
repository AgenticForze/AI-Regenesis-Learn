"""Phase 1 deck — M00 intro, M01 What is AI, M02 Taxonomy, M03 How machines learn."""
from p1_common import *


# ------------------------------------------------------------------ title + M00
def TITLE_VIZ():
    g = []
    nodes = [(420, 45, 'Data', 'what it learns from', 'blue'), (710, 150, 'Learn', 'find the pattern', 'teal'),
             (610, 325, 'Model', 'make predictions', 'amber'), (230, 325, 'Evaluate', 'is it any good?', 'purple'),
             (130, 150, 'Responsible use', 'fair, explained', 'purple')]
    for i, (x, y, t, s, c) in enumerate(nodes):
        nx, ny = nodes[(i + 1) % len(nodes)][:2]
        def edge(cx, cy, tx, ty, pad):
            dx, dy = tx - cx, ty - cy
            k = min((85 + pad) / abs(dx) if dx else 1e9, (32 + pad) / abs(dy) if dy else 1e9)
            return cx + dx * k, cy + dy * k
        x1, y1 = edge(x, y, nx, ny, 2)
        x2, y2 = edge(nx, ny, x, y, 6)
        g.append(arrow(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), c))
    for x, y, t, s, c in nodes:
        g.append(box(x - 85, y - 32, 170, 64, c, [(t, 'tb'), (s, 'ts')]))
    g.append(circ(420, 200, 62, 'gray', fill='#ffffff', dash=True))
    g.append(T(420, 196, 'PHASE 1', 'th', 'm', 'gray'))
    g.append(T(420, 218, '9 chapters', 'ts', 'm'))
    return svg(''.join(g), '0 0 840 380')


def m0_map():
    mods = [('M01', 'What Is AI?', 'history, winters, narrow vs general', 'gray'),
            ('M02', 'A Taxonomy of AI', 'rules → ML → DL → GenAI → agents', 'gray'),
            ('M03', 'How Machines Learn', 'supervised, unsupervised, RL', 'teal'),
            ('M04', 'Core ML Concepts', 'splits, overfitting, bias-variance', 'teal'),
            ('M05', 'Classical Algorithms', 'regression, trees, ensembles, k-NN', 'amber'),
            ('M06', 'Evaluation Metrics', 'precision, recall, AUC, RMSE', 'purple'),
            ('M07', 'Data Foundations', 'pipelines, features, quality', 'blue'),
            ('M08', 'Math Refresher', 'vectors, Bayes, gradients, stats', 'gray'),
            ('M09', 'Responsible AI', 'bias, fairness, explanations', 'purple'),
            ('M10', 'Wrap-up', 'recap and a mini project', 'amber'),
            ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=4, cls='ts')


def m0_legend():
    g = [T(10, 22, 'COLOUR = WHAT A BOX IS', 'th', 's', 'gray')]
    rows = [('blue', 'Data', 'tables, records, features'), ('teal', 'Learning', 'training, feedback, updates'),
            ('amber', 'Model', 'a trained model and its predictions'), ('purple', 'Evaluation / ethics', 'metrics, checks, fairness, people'),
            ('gray', 'Concepts', 'ideas, history, math')]
    for i, (c, a, b) in enumerate(rows):
        y = 36 + i * 64
        g.append(box(10, y, 150, 50, c, [(a.split(' / ')[0], 'tb')]))
        g.append(T(176, y + 22, a, 'tb'))
        g.append(T(176, y + 40, b, 'ts'))
    g.append(T(450, 22, 'SHAPES & LINES', 'th', 's', 'gray'))
    y = 36
    g.append(arrow(450, y + 25, 540, y + 25, 'teal'))
    g.append(T(560, y + 22, 'Flow', 'tb'))
    g.append(T(560, y + 40, 'solid: data moves this way', 'ts'))
    y += 64
    g.append(arrow(450, y + 25, 540, y + 25, 'purple', dash=True))
    g.append(T(560, y + 22, 'Feedback / loop', 'tb'))
    g.append(T(560, y + 40, 'dashed: corrections, retries', 'ts'))
    y += 64
    g.append(cyl(460, y, 70, 52, 'blue', [('DB', 'tmx')], ry=7))
    g.append(T(560, y + 22, 'Dataset / store', 'tb'))
    g.append(T(560, y + 40, 'where examples are kept', 'ts'))
    y += 64
    g.append(diamond(495, y + 25, 70, 50, 'purple', [('?', 'tb')]))
    g.append(T(560, y + 22, 'Decision', 'tb'))
    g.append(T(560, y + 40, 'a yes/no question or threshold', 'ts'))
    y += 64
    sv, _ = chip(452, y + 15, '70%', 'teal')
    g.append(sv)
    g.append(T(560, y + 22, 'Value / label', 'tb'))
    g.append(T(560, y + 40, 'a number, share or tag', 'ts'))
    g.append(rect(10, 372, 820, 150, 'gray', fill='#ffffff'))
    g.append(T(26, 398, 'STATUS MARKS', 'th', 's', 'gray'))
    for i, (m, c, t) in enumerate([('✓', 'green', 'works / recommended'), ('✗', 'red', 'fails / anti-pattern'),
                                   ('⚠', 'amber', 'caveat / watch out'), ('→', 'teal', 'action / next step')]):
        x = 26 + i * 200
        g.append(T(x, 446, m, 'tbig', 's', c))
        g.append(T(x + 26, 445, t, 't'))
    g.append(T(26, 494, 'Numbers come from the Phase 1 notebooks unless marked “illustrative”.', 'tr'))
    return svg(''.join(g))


def m0_lesson():
    return t_flow([
        ('1 · Goals', 'what you can do after', 'gray'), ('2 · Plain words', 'with an interactive diagram', 'teal'),
        ('3 · Worked example', 'real numbers, by hand', 'amber'), ('4 · Try it', 'a 10-minute Colab notebook', 'blue'),
        ('5 · Check', 'a scored 5-question quiz', 'purple')],
        details=[['$By the end you can…', 'Reading time and prerequisites up front'],
                 ['$In one minute', 'Three ideas to remember', 'Step-through flow diagram'],
                 ['$98% train, 71% val', 'Every number worked out step by step'],
                 ['$Open in Colab', 'Nothing to install', 'Expected output shown'],
                 ['$4 of 5 to pass', 'Marks the chapter complete in the LMS']],
        banner=('HOW TO USE THIS DECK', 'Each module mirrors one chapter on the site. Teach from the deck, then send learners to the chapter for the notebook and quiz. Press N for presenter notes.', 'gray'))


# ------------------------------------------------------------------ M01 What is AI
def m1_effect():
    g = [T(10, 24, 'ONCE CALLED “AI”', 'th', 's', 'purple'), T(450, 24, 'TODAY, MOSTLY “JUST SOFTWARE”', 'th', 's', 'gray')]
    rows = [('Reading printed text (OCR)', 'a research frontier for decades', 'A button in every scanner app'),
            ('Playing chess', 'Deep Blue beats Kasparov, 1997', 'A free app on every phone'),
            ('Filtering spam', 'early statistical learning', 'Built into every inbox'),
            ('Route planning', 'classic AI search', 'Maps on every phone')]
    for i, (a, s, b) in enumerate(rows):
        y = 40 + i * 92
        g.append(boxw(10, y, 330, 74, 'purple', a, s))
        g.append(arrow(350, y + 37, 440, y + 37, 'gray'))
        g.append(boxw(450, y, 380, 74, 'gray', b, 'nobody calls it AI any more'))
    g.append(banner('THE AI EFFECT', 'Once a task is reliably automated, it stops feeling intelligent. The label “AI” moves on to whatever is still unsolved, so expect today’s “AI” to become tomorrow’s ordinary software.', 'purple', y=420, h=100))
    return svg(''.join(g))


def m1_eras():
    g = []
    xl = [str(y) if y % 10 == 0 else '' for y in range(1950, 2030, 5)]
    vals = [0.3, 0.45, 0.55, 0.62, 0.55, 0.22, 0.45, 0.7, 0.28, 0.33, 0.42, 0.5, 0.62, 0.85, 0.95, 1.0]
    g.append(T(10, 22, 'INTEREST AND FUNDING IN AI (ILLUSTRATIVE)', 'th', 's', 'gray'))
    g.append(linechart(60, 40, 740, 230, xl, [('interest & funding', vals, 'teal', False)],
                       ymin=0, ymax=1.05, bands=[(4.8, 6.0, 'Winter 1', 'red'), (7.4, 8.6, 'Winter 2', 'red')], legend=False))
    eras = [('Rules', '1950s–70s', 'gray'), ('Expert systems', '1980s', 'gray'), ('Statistical ML', '1990s–2010s', 'teal'),
            ('Deep learning', '2012 →', 'amber'), ('Generative AI', '2017 / 2022 →', 'amber'), ('Agentic AI', '2023 →', 'purple')]
    w = (820 - 5 * 10) / 6
    for i, (t, s, c) in enumerate(eras):
        x = round(10 + i * (w + 10), 1)
        g.append(boxw(x, 320, round(w, 1), 64, c, t, s))
        if i:
            g.append(arrow(round(x - 10, 1), 352, x, 352, c))
    g.append(banner('A RELAY RACE, NOT ONE INVENTION', 'Each approach ran until it hit a wall, then handed over. Twice, promises outran results and funding collapsed: the AI winters of the 1970s and the late 1980s.', 'gray', y=410, h=110))
    return svg(''.join(g))


def m1_2012():
    return t_flow([
        ('Backpropagation', '1986 · the algorithm', 'gray'), ('ImageNet', '2009 · the data', 'blue'),
        ('GPUs', '2000s · the compute', 'amber'), ('AlexNet', '2012 · the proof', 'teal')],
        details=[['Rumelhart, Hinton & Williams make deep nets trainable', '✗ Sat mostly unused for 26 years'],
                 ['Millions of labeled images, later about 14 million', '✓ Enough examples to avoid overfitting'],
                 ['Graphics chips repurposed for parallel math', '✓ Training in days, not years'],
                 ['15.3% top-5 error', 'vs about 26% for the next-best entry', '→ The field shifts to deep learning']],
        banner=('IDEAS WAIT FOR DATA AND COMPUTE', 'The algorithm was not new in 2012. What changed was that the data and the hardware finally existed to make it work at scale.', 'teal'))


def m1_narrow():
    return t_compare([
        dict(t='Narrow AI (ANI)', s='exists today, everywhere', c='green', items=[
            '✓ Excellent at specific tasks', '✓ Every real product today', '✗ Skill does not carry over to unrelated tasks',
            ('h', 'EXAMPLES'), 'Spam filters, face unlock, chess engines, chatbots, agents'], foot=('STATUS', 'Real')),
        dict(t='General AI (AGI)', s='not achieved by any system', c='amber', items=[
            '→ Would handle almost any thinking task a person can', '→ Including ones it was never built for',
            '⚠ Fluency across topics is not the same thing'], foot=('STATUS', 'Not achieved')),
        dict(t='Superintelligence (ASI)', s='hypothetical', c='red', items=[
            '→ Would exceed people at nearly everything', '⚠ A subject of debate, not a product',
            '⚠ Treat confident timelines with care'], foot=('STATUS', 'Hypothetical'))],
        banner=('GENERALITY, NOT CLEVERNESS', 'The test is transfer: does competence at one task carry over to unrelated tasks without being rebuilt? Every system you can buy today fails that test.', 'purple'))


def m1_hype():
    return t_matrix([('Era', 'gray'), ('Narrow or general?', 'purple'), ('Why', 'gray')], [
        ('Email spam filter', ['Statistical ML', '✓ Narrow', 'Learned from labeled spam only']),
        ('“Decline over $5,000 abroad”', ['Rule-based', '✓ Narrow', 'A hand-written rule']),
        ('Phone face unlock', ['Deep learning', '✓ Narrow', 'Learned features for one task']),
        ('Chatbot drafting emails', ['Generative AI', '✓ Narrow', 'Fluent, but skill comes from text patterns']),
        ('Travel-booking assistant', ['Agentic AI', '✓ Narrow', 'Plans and acts within its tools']),
        ('Learns any job like a person', ['None yet', '⚠ General', 'That would be AGI'])], first_w=230)


# ------------------------------------------------------------------ M02 Taxonomy
def m2_layers():
    g = []
    layers = [('Agentic AI', 'chooses its own next actions', 'purple', 200), ('Generative AI', 'produces new content', 'amber', 310),
              ('Deep learning', 'learns its own features', 'amber', 420), ('Machine learning', 'logic learned from examples', 'teal', 530),
              ('Rule-based', 'logic written by a person', 'gray', 640)]
    for i, (t, s, c, w) in enumerate(layers):
        y = 20 + i * 84
        g.append(box(500 - w / 2, y, w, 70, c, [(t, 'tb'), (s, 'ts')]))
    g.append(T(14, 52, 'NARROWER', 'th', 's', 'purple'))
    g.append(T(14, 70, 'more powerful', 'ts', 's'))
    g.append(T(14, 88, 'harder to predict', 'ts', 's'))
    g.append(T(14, 384, 'WIDER', 'th', 's', 'gray'))
    g.append(T(14, 402, 'simpler', 'ts', 's'))
    g.append(T(14, 420, 'easier to audit', 'ts', 's'))
    g.append(arrow(60, 360, 60, 110, 'purple', dash=True))
    g.append(banner('NONE MAKES THE OTHERS OBSOLETE', 'Each layer narrows the one below it. Real systems use several at once: a cheap rule in front, a learned model in the middle, an agent deciding what happens next.', 'gray', y=446, h=80))
    return svg(''.join(g))


def m2_origin():
    return t_matrix([('Where the logic comes from', 'gray'), ('Strength', 'green'), ('Watch out', 'red')], [
        ('Rule-based', ['A person writes every rule', '✓ Predictable, cheap, auditable', '✗ Brittle; rules multiply']),
        ('Machine learning', ['Learned from labeled examples', '✓ Finds patterns people miss', '⚠ A person still picks the inputs']),
        ('Deep learning', ['Learned, including the features', '✓ Works on raw images, audio, text', '✗ Needs lots of data and compute']),
        ('Generative AI', ['A deep model sampling new content', '✓ Drafts, summaries, code', '✗ Can produce fluent errors']),
        ('Agentic AI', ['A model choosing actions in a loop', '✓ Multi-step work with tools', '✗ Errors compound; needs guardrails'])],
        first_w=180, banner=('CLASSIFY BY ORIGIN, NOT APPEARANCE', 'A learned decision tree prints as if/then rules, but it is machine learning: an algorithm, not a person, chose its splits.', 'purple'))


def m2_loan():
    g = []
    top = [('Application', 'form + pay stubs', 'blue'), ('Input check', 'rule-based', 'gray'), ('Read documents', 'deep learning', 'amber'),
           ('Risk score', 'machine learning', 'teal'), ('Draft summary', 'generative AI', 'amber')]
    for i, (t, s, c) in enumerate(top):
        x = 10 + i * 166
        g.append(boxw(x, 30, 150, 70, c, t, s))
        if i:
            g.append(arrow(x - 16, 65, x, 65, c))
    g.append(arrow(745, 100, 745, 180, 'amber'))
    g.append(boxw(670, 180, 150, 76, 'purple', 'Decide next step', 'agentic AI'))
    g.append(poly([(670, 218), (415, 218), (415, 102)], 'purple', dash=True))
    g.append(lab(540, 208, 'reread a page', 'purple'))
    g.append(arrow(760, 256, 760, 320, 'purple'))
    g.append(boxw(670, 320, 150, 70, 'teal', 'Ask for documents', 'automatic email'))
    g.append(poly([(700, 256), (700, 290), (525, 290), (525, 320)], 'purple'))
    g.append(boxw(450, 320, 150, 70, 'gray', 'Human reviewer', 'makes the final call'))
    g.append(lab(612, 290, 'route', 'purple'))
    g.append(T(10, 150, '1  A rule rejects malformed forms', 'tr'))
    g.append(T(10, 172, '2  A deep net reads the scans', 'tr'))
    g.append(T(10, 194, '3  An ML model scores the risk', 'tr'))
    g.append(T(10, 216, '4  A language model writes a summary', 'tr'))
    g.append(T(10, 238, '5  An agent chooses what happens next', 'tr'))
    g.append(T(10, 260, '6  A person decides', 'tr'))
    g.append(banner('ONE JOB PER KIND', 'The agent loops back when it needs more; it does not replace the reviewer. In regulated decisions like lending, a qualified person signs off.', 'purple', y=420, h=100))
    return svg(''.join(g))


def m2_start():
    g = []
    qs = [('Can you write the rule down, and does it rarely change?', 'Rules', 'gray'),
          ('Labeled examples, in a table?', 'Machine learning', 'teal'),
          ('Raw input: images, audio, free text?', 'Deep learning', 'amber'),
          ('Is the output new content?', 'Generative AI', 'amber'),
          ('Several steps, tools or decisions?', 'Agent + human check', 'purple')]
    for i, (q, a, c) in enumerate(qs):
        y = 14 + i * 84
        g.append(boxw(10, y, 470, 62, 'purple', q, fill='#ffffff'))
        g.append(arrow(480, y + 31, 590, y + 31, c))
        g.append(lab(535, y + 22, 'yes', c))
        g.append(boxw(590, y, 240, 62, c, a))
        if i < len(qs) - 1:
            g.append(arrow(120, y + 62, 120, y + 84, 'gray'))
            g.append(lab(146, y + 73, 'no', 'gray'))
    g.append(banner('START WITH THE SIMPLEST KIND THAT WORKS', 'Simple systems are cheaper, faster and easier to defend. Move down the ladder only when the problem demands it.', 'teal', y=440, h=80))
    return svg(''.join(g))


def m2_fraud():
    g = [T(10, 24, 'SAME 1,500 TEST TRANSACTIONS · 37 OF THEM FRAUD · FROM THE 1.2 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 58, 'Frauds caught', 'tb'))
    sv, y = bars(10, 70, 230, 420, [('Rule: over $200 and abroad', 2, 'gray', '2 of 37 (5%)'), ('Learned decision tree', 25, 'teal', '25 of 37 (68%)')], 37)
    g.append(sv)
    g.append(T(10, y + 22, 'Transactions flagged', 'tb'))
    sv, y = bars(10, y + 34, 230, 420, [('Rule: over $200 and abroad', 5, 'gray', '5'), ('Learned decision tree', 308, 'amber', '308')], 330)
    g.append(sv)
    g.append(card(10, 330, 400, 190, 'amber', 'Deep learning', ['Reads each card’s whole sequence of recent transactions', 'Spots patterns nobody thought to describe']))
    g.append(card(430, 330, 400, 190, 'purple', 'Generative or agentic AI', ['✗ Not for scoring each payment in milliseconds', '✓ Drafts case notes and gathers evidence for investigators']))
    return svg(''.join(g))


# ------------------------------------------------------------------ M03 How machines learn
def m3_supervised():
    g = []
    g.append(cyl(10, 30, 170, 100, 'blue', [('Examples', 'tb'), ('+ labels', 'ts')]))
    g.append(arrow(180, 80, 250, 80, 'blue'))
    g.append(boxw(250, 45, 140, 70, 'amber', 'Model', 'makes a guess'))
    g.append(arrow(390, 80, 460, 80, 'amber'))
    g.append(boxw(460, 45, 140, 70, 'amber', 'Prediction', '“will default”'))
    g.append(arrow(600, 80, 650, 80, 'amber'))
    g.append(diamond(740, 80, 170, 96, 'purple', [('Compare', 'tb'), ('with label', 'ts')]))
    g.append(poly([(740, 32), (740, 14), (320, 14), (320, 45)], 'purple', dash=True))
    g.append(lab(530, 14, 'adjust and repeat', 'purple'))
    heads = ['income', 'debt', 'years', 'label']
    rows = [('$64k', '$12k', '6', 'repaid'), ('$31k', '$22k', '1', 'defaulted'), ('$88k', '$5k', '11', 'repaid'), ('$45k', '$19k', '3', '?')]
    g.append(T(10, 178, 'TRAINING DATA: EVERY ROW HAS AN ANSWER', 'th', 's', 'blue'))
    for j, h in enumerate(heads):
        g.append(box(10 + j * 130, 190, 124, 34, 'blue' if j < 3 else 'purple', [(h, 'tb')]))
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = 'gray' if j < 3 else ('amber' if v == '?' else 'purple')
            g.append(box(10 + j * 130, 230 + i * 40, 124, 34, c, [(v, 'tm')], fill='#ffffff'))
    g.append(T(540, 368, '← the model must predict this', 'tr', 's', 'amber'))
    g.append(banner('LEARNING WITH AN ANSWER KEY', 'The model guesses, is checked against the label, and adjusts itself to be less wrong. Thousands of rounds of this loop are what “training” means. Someone had to produce those labels.', 'blue', y=410, h=110))
    return svg(''.join(g))


def m3_class_reg():
    return t_compare([
        dict(t='Classification', s='the answer is a category', c='teal', items=[
            '→ Fraud or not fraud', '→ Pneumonia or clear', '→ Which of 10 ticket types', ('h', 'OUTPUT'),
            ('code', ['P(fraud) = 0.83  →  "fraud"'])], foot=('MEASURED WITH', 'Precision, recall, F1, ROC-AUC (module 6)')),
        dict(t='Regression', s='the answer is a number', c='amber', items=[
            '→ A house’s sale price', '→ Next month’s network load', '→ A claim’s final cost', ('h', 'OUTPUT'),
            ('code', ['predicted price = $412,000'])], foot=('MEASURED WITH', 'MAE, RMSE, R² (module 6)'))],
        banner=('BOTH ARE SUPERVISED', 'The shape of the answer decides the type. Same idea underneath: learn from labeled examples, then predict for new ones.', 'teal'))


def m3_unsup():
    g = [T(10, 22, 'BEFORE: NO LABELS, JUST DATA', 'th', 's', 'gray'), T(440, 22, 'AFTER: GROUPS FOUND, THEN NAMED', 'th', 's', 'teal')]
    g.append(rect(10, 34, 390, 300, 'gray', fill='#ffffff'))
    g.append(rect(440, 34, 390, 300, 'teal', fill='#ffffff'))
    for (cx, cy, seed) in [(110, 120, 1), (300, 110, 2), (200, 260, 3)]:
        g.append(scatter(cx, cy, 22, 22, seed, 'gray'))
    for (cx, cy, seed, c, t) in [(540, 120, 1, 'blue', 'Bargain hunters'), (730, 110, 2, 'amber', 'Loyal premium'), (630, 260, 3, 'purple', 'Heavy streamers')]:
        g.append(scatter(cx, cy, 22, 22, seed, c))
        g.append(lab(cx, cy - 58 if cy < 200 else cy + 58, t, c, 'tmx'))
    g.append(arrow(402, 184, 438, 184, 'teal'))
    g.append(card(10, 352, 260, 168, 'teal', 'Clustering', 'Groups similar records, such as customers who behave alike'))
    g.append(card(290, 352, 260, 168, 'teal', 'Dimensionality reduction', 'Squeezes many measurements into a few informative ones'))
    g.append(card(570, 352, 260, 168, 'teal', 'Anomaly detection', 'Flags records unlike the rest, with no labeled example of “unusual”'))
    return svg(''.join(g))


def m3_rl():
    g = []
    g.append(boxw(40, 60, 200, 80, 'amber', 'Agent', 'a game player, a network controller'))
    g.append(boxw(560, 60, 220, 80, 'gray', 'Environment', 'the game, the network'))
    g.append(arrow(240, 85, 560, 85, 'amber'))
    g.append(lab(400, 72, 'action', 'amber'))
    g.append(poly([(670, 140), (670, 230), (140, 230), (140, 140)], 'purple'))
    g.append(lab(405, 230, 'reward  +  new state', 'purple'))
    g.append(chip(355, 250, '+1 win · −1 loss', 'purple')[0])
    g.append(card(10, 300, 400, 220, 'teal', 'AlphaGo Zero (2017)', ['Started from random moves', 'No human games at all', 'Learned only from winning or losing against itself', '✓ Became the strongest Go player in the world']))
    g.append(card(430, 300, 400, 220, 'red', 'Reward hacking', ['A call-center agent rewarded for short calls learns to hang up early', '✗ The reward went up; the goal did not', '→ Design rewards carefully, watch behavior, test in a simulator first']))
    return svg(''.join(g))


def m3_which():
    return t_matrix([('Supervised', 'teal'), ('Unsupervised', 'teal'), ('Reinforcement', 'teal')], [
        ('Past cases with known outcomes', ['✓ Predict the outcome', '⚠ Possible, but wastes the labels', '✗ No actions to try']),
        ('Lots of data, no outcomes', ['✗ Nothing to learn from yet', '✓ Find segments, anomalies', '✗ No reward signal']),
        ('Can try actions and measure results safely', ['⚠ Only if outcomes are logged', '✗ Not the question', '✓ Learn a policy']),
        ('Some labels, lots of unlabeled data', ['⚠ Label more, or …', '✓ … cluster first, then label groups', '✗ Not the question'])],
        first_w=230, banner=('THE DATA DECIDES', 'Check for labels before promising a classifier. No labels? Budget for labeling, or start unsupervised.', 'purple'))


def m3_three():
    return t_cards([
        ('SUPERVISED', '“Who will cancel next month?”', ['Last year’s table shows who did cancel', '→ Those outcomes are labels', '→ Classification'], 'teal'),
        ('UNSUPERVISED', '“What kinds of customers do we have?”', ['No label answers this', '→ Cluster: streamers, light users, complainers, business', '→ A marketer names the groups'], 'teal'),
        ('REINFORCEMENT', '“Which offer should each customer get?”', ['Each offer is an action', '→ Reward: stays, minus offer cost', '⚠ Test on a small group first'], 'teal')],
        cols=3, banner=('FROM THE 1.3 NOTEBOOK · 150 IRIS FLOWERS', 'With labels, a classifier gets 100% of 45 unseen flowers right. Without labels, k-means still sorts 89% into the right group: one species separates perfectly, two genuinely overlap.', 'blue'))


MODULES_A = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 1 is the foundation for everything that follows. By the end, learners can explain what AI is, how a model learns, how to tell whether it works, and how to use it responsibly. Ask the room: who has used an AI tool this week? Every hand should go up; that is the point."),
        S(title='Phase 1 Map: 10 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b> on the site', 'Each opens with an <b>overview</b>', 'Each closes with the <b>top 5 production anti-patterns</b>', 'Press <b>M</b> to jump to any module'],
          notes="This map mirrors the nine Phase 1 chapters, plus a wrap-up. The order goes from ideas, to learning, to measuring, to data, math and responsibility. You can teach the math module early if your group needs it; it is written as a toolkit."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Colour</b> says what a box is', '<b>Solid</b> arrows carry data; <b>dashed</b> arrows are feedback', '<b>✓ ✗ ⚠ →</b> mark works, fails, caveat, action', 'Numbers come from the <b>notebooks</b>'],
          notes="One minute here saves confusion later. Blue is always data, teal is learning, amber a model and its predictions, purple anything that judges, checks or protects, and gray ideas and history. Press A to turn the moving dots on or off."),
        S(title='How Every Chapter Is Built', svg=m0_lesson, acc='gray', bullets=['Goals and reading time <b>up front</b>', 'An <b>interactive diagram</b> per chapter', 'A <b>worked example</b> and a <b>notebook</b>', 'A <b>scored quiz</b> marks completion'],
          notes="The deck and the website tell the same story. Use the deck to teach live; the chapter page holds the same diagram in interactive form, plus the notebook and the quiz. A learner who misses a session can catch up from the chapter alone."),
    ]),
    dict(id=1, name='What Is AI?', c='gray', slides=[
        S(kind='overview', svg=ov(['What is AI'], 'What is AI, how did we get here, and what can today’s systems really do?', [
            ('01.1', 'A moving label', 'the AI effect', 'gray'), ('01.2', 'Six eras, two winters', 'a relay race', 'gray'),
            ('01.3', 'Why 2012?', 'data and compute arrive', 'teal'), ('01.4', 'Narrow, general, super', 'what exists today', 'purple'),
            ('01.5', 'Spot the hype', 'sort real products', 'purple'), ('01.6', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Define AI in <b>one sentence</b>', 'Describe the <b>six eras</b> and the <b>two winters</b>', 'Tell <b>narrow</b> from <b>general</b> AI', 'Spot a <b>hype claim</b>'],
          notes="This module is the 'why should I care' and the 'what is it really' for everything else. Learners leave able to place any AI product in its era and ask what it is good at and where it breaks."),
        S(title='A Moving Label: The AI Effect', svg=m1_effect, acc='purple', bullets=['AI = tasks we thought needed <b>human intelligence</b>', 'Once automated, a task feels like <b>ordinary software</b>', 'The label moves to what is <b>still unsolved</b>', 'Today’s AI is tomorrow’s <b>feature</b>'],
          notes="Ask: is a spell-checker AI? Most people say no. In the 1960s it was a research problem. That shift is the AI effect, and it is why definitions of AI keep changing."),
        S(title='Six Eras and Two Winters', svg=m1_eras, acc='gray', bullets=['<b>Rules</b> → <b>expert systems</b> → <b>statistical ML</b>', '→ <b>deep learning</b> → <b>generative</b> → <b>agentic</b>', 'Two <b>winters</b>: hype outran results', 'Each era hit a <b>ceiling</b>, then handed over'],
          notes="Tell it as a relay race. Rules worked for toy problems but exploded in size. Expert systems made money but were brittle. Learning from data broke the logjam. The two winters are the field's memory of overpromising: useful when someone today promises everything."),
        S(title='Why Deep Learning Arrived in 2012', svg=m1_2012, acc='teal', bullets=['The algorithm dates from <b>1986</b>', '<b>ImageNet</b> supplied the labeled data', '<b>GPUs</b> supplied the compute', '<b>AlexNet</b> proved it: 15.3% vs ~26% error'],
          notes="Good ideas can wait decades for their moment. Backpropagation was ready in 1986; it needed millions of labeled examples and fast parallel hardware. When both arrived, results jumped so far that the whole field switched within a couple of years."),
        S(title='Narrow, General and Super AI', svg=m1_narrow, acc='purple', bullets=['<b>Every</b> real system today is narrow', '<b>AGI</b> would transfer to unrelated tasks', '<b>Fluency</b> is not generality', 'Treat confident timelines with <b>care</b>'],
          notes="The trap is mistaking fluency for understanding. A chatbot can talk about law, medicine and cooking in the same minute; that is breadth in one narrow skill, language. Ask whether it can do a genuinely different task without being rebuilt."),
        S(title='Spot the Hype: Sort the Products', svg=m1_hype, acc='purple', bullets=['Name the <b>era</b> of each product', 'Every real one is <b>narrow</b>', 'Ask what it is <b>good at</b>', 'Ask where it <b>breaks</b>'],
          notes="Run this as a quick group exercise before revealing the table. Then pose the vendor question from the chapter: a bot that 'has achieved AGI because it can answer questions on any topic'. What would you ask them?"),
        S(kind='anti', title='Module 1 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Treating fluency as understanding', 'Confident, wrong answers trusted in areas where the system has no grounding', 'Verify claims against sources; keep a person accountable for decisions'),
            ('“AI” as one technology', 'A rule engine and a language model compared as if they were alternatives', 'Name the era and judge each by its own strengths and limits'),
            ('Planning on hype timelines', 'Roadmaps assume tools will soon do everything; budgets and trust collapse', 'Plan for what systems reliably do today; pilot before scaling'),
            ('Buying “AGI” claims', 'Contracts priced for general intelligence, delivering a narrow tool', 'Test transfer: ask for a task it was never built for'),
            ('Ignoring the AI effect', 'Teams chase the newest label instead of the simplest working tool', 'Start from the problem; old “AI” is often the cheapest fix')]),
          bullets=['AI is a <b>moving target</b>', 'Six eras, <b>two winters</b>', 'Everything real is <b>narrow</b>', 'Ask what it does <b>reliably</b>'],
          notes="Each anti-pattern here is a buying or planning mistake rather than an engineering one. They matter because they decide which projects get funded and how much trust users place in the result."),
    ]),
    dict(id=2, name='A Taxonomy of AI', c='gray', slides=[
        S(kind='overview', svg=ov(['Taxonomy'], 'What are the different kinds of AI, and how do real systems combine them?', [
            ('02.1', 'Five kinds, each narrower', 'from rules to agents', 'gray'), ('02.2', 'Where the logic comes from', 'the real distinction', 'teal'),
            ('02.3', 'One loan, five kinds', 'how they work together', 'amber'), ('02.4', 'Where to start', 'the simplest kind that works', 'purple'),
            ('02.5', 'Fraud: rule vs learned', 'notebook results', 'teal'), ('02.6', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Name the <b>five kinds</b> of AI', 'Classify by <b>where the logic comes from</b>', 'Explain why systems <b>stack</b> kinds', 'Pick a sensible <b>starting point</b>'],
          notes="People argue about AI versus ML versus GenAI as if they were rival products. This module dissolves that argument: they are layers, and real systems use several at once."),
        S(title='Five Kinds, Each Narrower', svg=m2_layers, acc='gray', bullets=['<b>Rules</b>: a person writes the logic', '<b>ML</b>: logic learned from examples', '<b>Deep learning</b>: learns its own features', '<b>GenAI</b> creates; <b>agents</b> act'],
          notes="Medicine is a good analogy: a general practitioner, a specialist, a subspecialist. Each narrows the one before and goes deeper. The narrower layers are more powerful in their scope, and also more expensive and harder to predict."),
        S(title='Where the Logic Comes From', svg=m2_origin, acc='teal', bullets=['The taxonomy is about <b>origin</b>', 'Not about how clever it <b>looks</b>', 'Each kind has a <b>strength</b> and a <b>risk</b>', 'A learned tree is still <b>ML</b>'],
          notes="The decision tree edge case is worth a minute. Print a trained tree and it looks like a rule book. But nobody wrote those rules; an algorithm found them in data. That is why it counts as machine learning."),
        S(title='One Loan Application, Five Kinds of AI', svg=m2_loan, acc='amber', bullets=['A <b>rule</b> checks the basics', '<b>Deep learning</b> reads; <b>ML</b> scores', '<b>GenAI</b> summarizes; an <b>agent</b> routes', 'A <b>person</b> decides'],
          notes="Walk the moving dots left to right, then follow the dashed loop: the agent can go back and ask for a page to be reread. That loop is what makes it agentic. In lending, the final decision stays with a qualified person."),
        S(title='Choosing Where to Start', svg=m2_start, acc='purple', bullets=['Start with the <b>simplest</b> kind', 'Rules first if the rule is <b>stable</b>', 'Tables → <b>ML</b>; raw input → <b>DL</b>', 'Agents for <b>multi-step</b> work'],
          notes="This ladder saves real money. The most common waste in AI projects is using a large language model for something a one-line rule or a small classifier does better, faster and more auditably."),
        S(title='Card Fraud: Rule vs. Learned Model', svg=m2_fraud, acc='teal', bullets=['The rule catches <b>2 of 37</b> frauds', 'The tree catches <b>25 of 37</b>', 'But flags <b>308</b> transactions', 'Trade-offs come in <b>module 6</b>'],
          notes="These numbers come from the chapter 1.2 notebook. The rule is easy to explain but misses almost everything, because fraud rarely looks like one clean pattern. The tree catches far more, at the cost of many more false alarms: a trade-off we measure properly in module 6."),
        S(kind='anti', title='Module 2 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Using the biggest model by default', 'Slow, costly, hard-to-audit answers to questions a rule could settle', 'Climb the ladder: rules, then ML, then deep and generative models'),
            ('Calling every deep model “GenAI”', 'Wrong risk reviews; a ticket classifier gets a generative-AI policy', 'Ask what it outputs: a label from a list is not generative'),
            ('Judging by appearance', 'A learned tree is governed like hand-written rules and never retrained', 'Classify by where the logic came from'),
            ('No rule layer in front of models', 'Malformed inputs reach the model and produce confident nonsense', 'Cheap deterministic checks before any model runs'),
            ('Agents without a human checkpoint', 'Multi-step errors compound into real actions on customers', 'Agents recommend; accountable people approve high-impact actions')]),
          bullets=['Five kinds, <b>each narrower</b>', 'Classify by <b>origin</b>', 'Real systems <b>stack</b> kinds', 'Start <b>simple</b>'],
          notes="The first anti-pattern is the one to stress. A surprising amount of enterprise AI spend goes on large models doing jobs that simple rules or classic ML would do better."),
    ]),
    dict(id=3, name='How Machines Learn', c='teal', slides=[
        S(kind='overview', svg=ov(['Learning'], 'How does a machine learn — and what feedback tells it whether it is right?', [
            ('03.1', 'Supervised learning', 'learning from answers', 'teal'), ('03.2', 'Classification vs regression', 'the shape of the answer', 'teal'),
            ('03.3', 'Unsupervised learning', 'finding structure', 'teal'), ('03.4', 'Reinforcement learning', 'learning from reward', 'amber'),
            ('03.5', 'Which kind fits your data', 'the data decides', 'purple'), ('03.6', 'One dataset, three questions', 'plus notebook results', 'blue'),
            ('03.7', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Describe the <b>three ways</b> machines learn', 'Say what <b>feedback</b> each one gets', 'Tell <b>classification</b> from <b>regression</b>', 'Pick the right kind for a <b>problem</b>'],
          notes="The single idea to land: the difference between the three kinds of learning is the feedback. Labels, nothing, or rewards."),
        S(title='Supervised: Learning with an Answer Key', svg=m3_supervised, acc='teal', bullets=['Examples come <b>with labels</b>', 'The model <b>guesses</b>, then is <b>checked</b>', 'It <b>adjusts</b> to be less wrong', 'Labels often <b>cost money</b> to produce'],
          notes="Follow the dashed loop: guess, compare, adjust, repeat. Point at the question mark in the last row: that is the job the model is being trained for. Mention that someone, often an expert, had to produce every label."),
        S(title='Classification vs. Regression', svg=m3_class_reg, acc='teal', bullets=['<b>Classification</b>: a category', '<b>Regression</b>: a number', 'Both are <b>supervised</b>', 'Each has its own <b>metrics</b>'],
          notes="A quick check: predicting whether a customer will cancel is classification; predicting how much they will spend next month is regression. Same customer, same data, different shape of answer."),
        S(title='Unsupervised: Finding Structure', svg=m3_unsup, acc='teal', bullets=['No labels, <b>no answer key</b>', 'The model finds <b>groups</b> or <b>outliers</b>', 'A <b>person</b> gives groups meaning', 'Results depend on <b>features and settings</b>'],
          notes="The left panel is what the model sees: dots, no colours. The right panel is what it finds. Stress that the names on the right were added by a person; the algorithm has no idea what a 'bargain hunter' is."),
        S(title='Reinforcement: Learning from Reward', svg=m3_rl, acc='amber', bullets=['An <b>agent</b> acts in an <b>environment</b>', 'It receives a <b>reward</b>', 'It learns what earns <b>more reward</b>', 'Beware <b>reward hacking</b>'],
          notes="AlphaGo Zero is the cleanest example: no human games, just wins and losses against itself. The cautionary tale is reward hacking: the agent optimizes exactly what you measured, not what you meant."),
        S(title='Which Kind Fits Your Data?', svg=m3_which, acc='purple', bullets=['Known outcomes → <b>supervised</b>', 'No outcomes → <b>unsupervised</b>', 'Safe experiments → <b>reinforcement</b>', 'Real systems <b>mix</b> them'],
          notes="The last row is the most common real situation: a little labeled data and a lot of unlabeled data. A practical approach is to cluster first, have analysts label a sample of each group, then train a supervised model."),
        S(title='One Dataset, Three Questions', svg=m3_three, acc='blue', bullets=['Same <b>customer table</b>', 'Three different <b>questions</b>', 'Three kinds of <b>learning</b>', 'Notebook: <b>100%</b> vs <b>89%</b>'],
          notes="This is the worked example from chapter 1.3. The banner numbers come from the notebook: labels make the classifier near-perfect on this easy dataset, and k-means still recovers most of the structure without them."),
        S(kind='anti', title='Module 3 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Promising a classifier with no labels', 'Projects stall for months while someone discovers nobody recorded outcomes', 'Audit labels first; budget for labeling or start unsupervised'),
            ('Treating clusters as facts', 'Strategy built on “five customer types” that change with every run', 'Check stability across settings and with business owners'),
            ('Rewarding the wrong thing', 'An agent maximizes the metric and harms the real goal', 'Design rewards with care; monitor behavior, not just reward'),
            ('Learning live from real customers', 'An RL experiment makes costly or unfair offers at scale', 'Simulate first; then test on a small, monitored group'),
            ('Cheap, noisy labels', 'The model faithfully learns annotators’ mistakes', 'Label guidelines, spot checks and agreement measures')]),
          bullets=['Feedback decides the <b>kind</b>', 'Labels are <b>expensive</b>', 'Clusters need <b>interpretation</b>', 'Rewards get <b>gamed</b>'],
          notes="Most of these are about the feedback signal. Wrong, missing or gameable feedback is behind a large share of failed ML projects."),
    ]),
]

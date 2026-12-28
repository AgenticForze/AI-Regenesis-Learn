"""Phase 1 deck — M07 Data, M08 Math, M09 Responsible AI, M10 Wrap-up."""
import math
from p1_common import *


# ------------------------------------------------------------------ M07 Data foundations
def m7_pipe():
    return t_flow([
        ('Sources', 'CRM, billing, apps', 'gray'), ('Clean', 'dupes, typos, outliers', 'blue'), ('Features', 'encode, scale, fill', 'blue'),
        ('Validate', 'types, ranges, nulls', 'purple'), ('Train', 'offline, on history', 'teal')],
        details=[['Each system has its own formats and gaps'], ['“silver”, “Silver”, “SILVER”', 'A $4,200 phone bill?'],
                 ['Models need numbers', 'Learned from training data only'], ['Catch a broken feed before training', '⚠ Share of nulls jumped?'],
                 ['The model expects inputs exactly as built here']],
        banner=('DATA FAILS SILENTLY', 'A pipeline that runs without crashing tells you nothing about whether its output is right. Nothing errors; the predictions just get worse.', 'red'))


def m7_messy():
    g = [T(10, 22, 'STRAIGHT FROM THE SOURCE SYSTEM', 'th', 's', 'gray')]
    heads = [('id', 50), ('plan', 80), ('spend', 90), ('tenure', 70), ('churn', 60)]
    rows = [('101', 'Gold', '82.50', '24', '0'), ('102', 'silver', '41.00', '6', '1'), ('103', 'Silver', '39.90', '13', '0'),
            ('103', 'Silver', '39.90', '13', '0'), ('104', 'GOLD', '—', '40', '0'), ('105', '—', '25.00', '2', '1'),
            ('106', 'Bronze', '12.00', '30', '0'), ('107', 'bronze', '15.50', '18', '1'), ('108', 'Silver', '4,200.00', '9', '0'),
            ('109', 'Gold', '76.00', '—', '0')]
    bad = {(1, 1): 'amber', (3, 0): 'red', (3, 1): 'red', (3, 2): 'red', (3, 3): 'red', (3, 4): 'red', (4, 1): 'amber', (4, 2): 'purple',
           (5, 1): 'purple', (7, 1): 'amber', (8, 2): 'red', (9, 3): 'purple'}
    x = 10
    xs = []
    for h, w in heads:
        xs.append((x, w))
        g.append(box(x, 34, w, 30, 'blue', [(h, 'tb')]))
        x += w + 4
    for i, r in enumerate(rows):
        y = 70 + i * 34
        for j, v in enumerate(r):
            c = bad.get((i, j))
            xx, w = xs[j]
            g.append(box(xx, y, w, 30, c or 'gray', [(v, 'tmx')], fill=None if c else '#ffffff'))
    cards = [('red', 'Duplicate row', 'Customer 103 twice: it would count double', 'DROP IT'), ('amber', 'Six spellings, three plans', 'Gold, GOLD, silver, Silver, Bronze, bronze', 'STANDARDIZE'),
             ('purple', 'Three missing values', 'plan, spend, tenure', 'FILL + FLAG'), ('red', 'Impossible value', 'A $4,200 monthly phone bill', 'INVESTIGATE')]
    for k, (c, t, b, bd) in enumerate(cards):
        g.append(card(400, 34 + k * 104, 430, 94, c, t, b, badge=bd, cls='ts'))
    g.append(T(10, 452, '3 of 10 rows hide a problem, and none of them raises an error.', 'tb', 's', 'red'))
    g.append(T(10, 476, 'After cleaning: 9 rows, 3 plans, 1 value sent back to the billing team.', 'tr'))
    g.append(T(10, 500, 'The 1.7 notebook does every step in pandas.', 'tr', 's', 'gray'))
    return svg(''.join(g))


def m7_jobs():
    return t_compare([
        dict(t='Encode categories', s='models need numbers', c='blue', items=['→ One-hot: a 0/1 column per category', '→ Ordered categories: 1, 2, 3',
                                                                             ('code', ['Gold   → [1, 0, 0]', 'Silver → [0, 1, 0]'])]),
        dict(t='Scale numbers', s='comparable ranges', c='blue', items=['→ Dollars must not drown out years', '✓ Matters for k-NN, SVM, gradient training', '✗ Not needed for trees',
                                                                      ('code', ['spend 82.5 → 1.32', 'tenure 24 → 0.41'])]),
        dict(t='Handle missing values', s='drop, fill or flag', c='purple', items=['→ Fill with the median', '→ Add a “was missing” column', '⚠ Ask why it is missing first',
                                                                                  ('code', ['spend  NaN → 39.9', 'spend_missing = 1'])])],
        banner=('LEARN EVERY STEP FROM TRAINING DATA ONLY', 'Fill values, category lists and scaling are fitted on the training set, then reused unchanged on validation, test and live data.', 'purple'))


def m7_missing():
    return t_cards([
        ('MCAR', 'Missing completely at random', ['A sensor drops a reading at random', '✓ Dropping rows loses data but adds no bias'], 'gray'),
        ('MAR', 'Missing at random (given other data)', ['Income is missing more often for one sales channel', '→ Model-based filling can account for it'], 'amber'),
        ('MNAR', 'Missing not at random', ['Sicker patients are more likely to have a lab test at all', '✗ No fill fully fixes it', '→ “Was missing” is itself information'], 'red')],
        cols=3, banner=('ASK WHY BEFORE YOU FILL', 'Deleting every row with a gap can remove exactly the customers or patients who matter most. A “was missing” flag is cheap and often predictive.', 'red'))


def m7_quality():
    return t_cards([
        ('1', 'Completeness', 'How much is missing?', 'blue'), ('2', 'Accuracy', 'Does the value match reality?', 'blue'),
        ('3', 'Consistency', 'Does the same customer look the same in every system?', 'blue'), ('4', 'Timeliness', 'Is it recent enough to be useful?', 'blue')],
        cols=4, banner=('NECESSARY, NOT SUFFICIENT', 'Data can pass all four checks and still break a model through training-serving skew, which is why the pipeline itself needs tests.', 'purple'))


def m7_skew():
    g = [T(10, 22, 'SAME CUSTOMER, SAME MODEL, TWO PATHS', 'th', 's', 'gray')]
    g.append(box(10, 50, 160, 70, 'blue', [('History', 'tb'), ('income missing', 'ts')]))
    g.append(arrow(170, 85, 230, 85, 'blue'))
    g.append(box(230, 50, 220, 70, 'blue', [('Training feature code', 'tb'), ('fill gaps with the median', 'ts')]))
    g.append(arrow(450, 85, 510, 85, 'blue'))
    g.append(box(510, 50, 120, 70, 'green', [('income = 52', 'tm')]))
    g.append(arrow(630, 85, 690, 140, 'teal'))
    g.append(box(10, 210, 160, 70, 'blue', [('Live request', 'tb'), ('income missing', 'ts')]))
    g.append(arrow(170, 245, 230, 245, 'blue'))
    g.append(box(230, 210, 220, 70, 'red', [('Serving feature code', 'tb'), ('rewritten: fill with 0', 'ts')]))
    g.append(arrow(450, 245, 510, 245, 'red'))
    g.append(box(510, 210, 120, 70, 'red', [('income = 0', 'tm')]))
    g.append(arrow(630, 245, 690, 190, 'red'))
    g.append(box(690, 125, 140, 80, 'amber', [('Model', 'tb'), ('never saw 0', 'ts')]))
    g.append(line(340, 120, 340, 210, 'red', dash=True))
    g.append(lab(340, 165, 'should be identical', 'red'))
    g.append(banner('TRAINING-SERVING SKEW', 'Accurate offline, worse in production, and no error anywhere. It happens when two teams write the same feature twice, often in different languages for speed.', 'red', y=310, h=100))
    g.append(T(10, 450, '→ Fix: one shared pipeline or a feature store, plus a test that both paths produce identical features.', 'tr', 's', 'teal'))
    return svg(''.join(g))


def m7_shared():
    g = [T(10, 22, 'ONE PIPELINE OBJECT, SAVED WITH THE MODEL', 'th', 's', 'teal')]
    steps = [('Fill gaps', 'median + flag', 'purple'), ('One-hot plans', 'unknown → ignored', 'blue'), ('Scale', 'fitted on train', 'blue'), ('Model', 'logistic regression', 'amber')]
    g.append(rect(170, 40, 500, 110, 'teal', fill='#ffffff', dash=True))
    for i, (t, s, c) in enumerate(steps):
        x = 186 + i * 120
        g.append(box(x, 60, 108, 70, c, [(t, 'tb'), (s, 'ts')]))
        if i:
            g.append(arrow(x - 12, 95, x, 95, c))
    g.append(box(10, 60, 140, 70, 'blue', [('Training data', 'tb'), ('9 clean rows', 'ts')]))
    g.append(arrow(150, 95, 170, 95, 'blue'))
    g.append(box(10, 210, 300, 96, 'blue', [('Live request', 'tb'), ('plan “Platinum” (never seen)', 'ts'), ('spend missing, tenure 5', 'ts')]))
    g.append(poly([(310, 258), (420, 258), (420, 150)], 'blue'))
    g.append(arrow(670, 95, 700, 95, 'amber'))
    g.append(box(700, 60, 130, 70, 'green', [('churn', 'tb'), ('0.29', 'tbig')]))
    g.append(card(450, 200, 380, 140, 'green', 'Why it works', ['✓ Same steps, same fitted values, both paths', '✓ Unseen category and missing value handled', '✓ No special code at serving time'], cls='ts'))
    g.append(banner('FROM THE 1.7 NOTEBOOK', 'The model ends up seeing eight columns: two scaled numbers, two missing-value flags and four plan columns. The live request returns a churn probability of 0.29 with no crash.', 'teal', y=380, h=110))
    return svg(''.join(g))


# ------------------------------------------------------------------ M08 Math
def m8_dot():
    g = [T(10, 22, 'A LINEAR PREDICTION IS A DOT PRODUCT', 'th', 's', 'gray')]
    xs = [2, 1, 3]
    ws = [0.5, 2, 1]
    names = ['products', 'support calls', 'years']
    for i in range(3):
        x = 60 + i * 150
        g.append(T(x + 55, 56, names[i], 'ts', 'm', 'gray'))
        g.append(box(x, 64, 110, 50, 'blue', [(str(xs[i]), 'tbig')]))
        g.append(T(x + 55, 134, '×', 'tbig', 'm', 'gray'))
        g.append(box(x, 144, 110, 50, 'amber', [(str(ws[i]), 'tbig')]))
        g.append(arrow(x + 55, 194, x + 55, 232, 'gray'))
        g.append(box(x, 232, 110, 50, 'gray', [(f'{xs[i] * ws[i]:g}', 'tbig')], fill='#ffffff'))
    g.append(T(30, 94, 'x', 'tbig', 'm', 'blue'))
    g.append(T(30, 174, 'w', 'tbig', 'm', 'amber'))
    g.append(poly([(115, 282), (115, 310), (565, 310)], 'gray', head=False))
    g.append(poly([(265, 282), (265, 310)], 'gray', head=False))
    g.append(poly([(415, 282), (415, 330)], 'gray'))
    g.append(box(330, 330, 170, 60, 'purple', [('sum = 6', 'tbig')]))
    g.append(card(560, 56, 270, 334, 'gray', 'Read it as', ['Each feature is multiplied by its weight', 'Then everything is added up', '→ That is how linear and logistic regression predict', '→ And one layer of a neural network', '$ŷ = x · w = Σ xᵢ wᵢ'], cls='ts'))
    g.append(banner('MATRICES DO THIS FOR EVERY ROW AT ONCE', 'A dataset is a matrix X; multiplying it by the weights w gives every prediction in one step: ŷ = Xw.', 'gray', y=420, h=90))
    return svg(''.join(g))


def m8_cos():
    g = [T(10, 22, 'COSINE SIMILARITY = HOW ALIGNED TWO VECTORS ARE', 'th', 's', 'gray')]
    ox, oy = 80, 380
    g.append(line(ox, oy, ox + 380, oy, 'gray', sw=1.2))
    g.append(line(ox, oy, ox, oy - 330, 'gray', sw=1.2))
    vecs = [('a  “refund policy”', 150, 150, 'blue'), ('b  same topic, longer doc', 300, 300, 'teal'), ('c  “network outage”', 300, -10, 'red')]
    for t, dx, dy, c in vecs:
        g.append(arrow(ox, oy, ox + dx, oy - dy - 10 if dy > 0 else oy - 20, c, sw=2.4))
    g.append(T(ox + 160, oy - 175, 'a', 'tbig', 's', 'blue'))
    g.append(T(ox + 308, oy - 318, 'b', 'tbig', 's', 'teal'))
    g.append(T(ox + 308, oy - 26, 'c', 'tbig', 's', 'red'))
    g.append(card(500, 40, 330, 110, 'teal', 'a and b: cosine ≈ 1.0', 'Same direction, different length: same topic', cls='ts'))
    g.append(card(500, 166, 330, 110, 'red', 'a and c: cosine ≈ 0.75', 'Pointing different ways: less related', cls='ts'))
    g.append(card(500, 292, 330, 110, 'gray', 'Why direction, not length', 'A long document is not more relevant just because it is long', cls='ts'))
    g.append(banner('WHERE YOU WILL SEE IT', 'Search, recommendations and RAG retrieval compare embedding vectors with cosine similarity (Phase 6).', 'gray', y=430, h=80))
    return svg(''.join(g))


def m8_gd():
    g = [T(10, 22, 'MODEL: prediction = w × 2 · TRUE ANSWER 8 · LEARNING RATE 0.1', 'th', 's', 'gray')]
    x0, y0, W, H = 60, 40, 420, 330
    X = lambda w: x0 + (w - 0) / 6 * W
    Y = lambda L: y0 + H - L / 70 * H
    pts = ' '.join(f'{X(w / 20):.1f},{Y((2 * w / 20 - 8) ** 2):.1f}' for w in range(0, 121) if (2 * w / 20 - 8) ** 2 <= 70)
    g.append(line(x0, y0 + H, x0 + W, y0 + H, 'gray', sw=1.2))
    g.append(line(x0, y0, x0, y0 + H, 'gray', sw=1.2))
    g.append(f'<polyline points="{pts}" fill="none" stroke="{col("gray")}" stroke-width="2"/>')
    g.append(T(x0 + W, y0 + H + 34, 'weight w →', 'tmx', 'e', 'gray'))
    g.append(T(x0, y0 - 6, 'loss', 'tmx', 's', 'gray'))
    for v in (0, 2, 4, 6):
        g.append(T(X(v), y0 + H + 16, str(v), 'tmx', 'm', 'gray'))
    steps = [(1.0, 36), (3.4, 1.44), (3.88, 0.058), (3.976, 0.002)]
    for i, (w, L) in enumerate(steps):
        g.append(circ(round(X(w), 1), round(Y(L), 1), 6, 'red' if i == 0 else 'teal', fill=col('red' if i == 0 else 'teal')))
        if i < 3:
            nw, nL = steps[i + 1]
            g.append(arrow(round(X(w), 1), round(Y(L), 1), round(X(nw) - 6, 1), round(Y(nL) - 4, 1), 'teal', sw=1.6))
    g.append(lab(X(1.0) + 40, Y(36) - 6, 'start: loss 36', 'red'))
    g.append(lab(X(4) + 10, Y(0) - 22, 'w → 4', 'teal'))
    rows = [('step', 'w', 'pred', 'loss', 'gradient'), ('0', '1.00', '2.0', '36.0', '−24.0'), ('1', '3.40', '6.8', '1.44', '−4.8'),
            ('2', '3.88', '7.76', '0.058', '−0.96'), ('3', '3.98', '7.95', '0.002', '−0.19')]
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            g.append(box(500 + j * 66, 40 + i * 38, 62, 34, 'teal' if i == 0 else 'gray', [(v, 'tb' if i == 0 else 'tmx')], fill=None if i == 0 else '#ffffff'))
    g.append(card(500, 240, 330, 130, 'teal', 'One step', ['gradient = 2 × (pred − 8) × 2', 'new w = w − 0.1 × gradient', '$1 − 0.1 × (−24) = 3.4'], cls='ts'))
    g.append(banner('WALK DOWNHILL IN FOG', 'Feel which way the ground slopes, take a small step down, repeat. That is gradient descent, and it is how almost every model in this course learns.', 'teal', y=410, h=100))
    return svg(''.join(g))


def _lr_panel(x, title, c, path_pts, verdict):
    g = [rect(x, 20, 260, 300, c, fill='#ffffff'), T(x + 130, 44, title, 'tb', 'm', c)]
    X = lambda t: x + 20 + (t + 1) / 2 * 220
    Y = lambda t: 290 - (t * t) * 200
    pts = ' '.join(f'{X(t / 20):.1f},{Y(t / 20):.1f}' for t in range(-20, 21))
    g.append(f'<polyline points="{pts}" fill="none" stroke="{col("gray")}" stroke-width="1.8"/>')
    prev = None
    for t in path_pts:
        p = (round(X(t), 1), round(Y(t), 1))
        if prev:
            g.append(arrow(prev[0], prev[1], p[0], p[1], c, sw=1.4))
        g.append(circ(p[0], p[1], 4, c, fill=col(c)))
        prev = p
    g.append(T(x + 130, 312, verdict, 'ts', 'm', c))
    return ''.join(g)


def m8_lr():
    g = [_lr_panel(10, 'Too small', 'amber', [-0.95, -0.88, -0.82, -0.76, -0.71], 'crawls: many steps'),
         _lr_panel(290, 'About right', 'green', [-0.95, -0.45, -0.18, -0.06], 'settles quickly'),
         _lr_panel(570, 'Too big', 'red', [-0.4, 0.55, -0.7, 0.85, -0.98], 'overshoots, diverges')]
    g.append(banner('THE MOST COMMON TRAINING BUG', 'If the loss bounces around or grows to infinity, lower the learning rate by a factor of 10 and try again. In the 1.8 notebook, try 0.3 and watch w explode.', 'red', y=350, h=110))
    return svg(''.join(g))


def m8_bayes():
    g = [T(10, 22, 'DISEASE IN 1 OF 1,000 · TEST 99% ACCURATE BOTH WAYS · IMAGINE 100,000 PEOPLE', 'th', 's', 'gray')]
    g.append(box(320, 40, 200, 56, 'gray', [('100,000 people', 'tb')]))
    g.append(poly([(370, 96), (370, 120), (160, 120), (160, 140)], 'red'))
    g.append(poly([(470, 96), (470, 120), (680, 120), (680, 140)], 'green'))
    g.append(box(60, 140, 200, 56, 'red', [('100 sick', 'tb')]))
    g.append(box(580, 140, 200, 56, 'green', [('99,900 healthy', 'tb')]))
    g.append(poly([(120, 196), (120, 230), (70, 230), (70, 250)], 'red'))
    g.append(poly([(200, 196), (200, 230), (250, 230), (250, 250)], 'red'))
    g.append(poly([(640, 196), (640, 230), (590, 230), (590, 250)], 'green'))
    g.append(poly([(720, 196), (720, 230), (770, 230), (770, 250)], 'green'))
    g.append(box(10, 250, 120, 60, 'red', [('99', 'tbig'), ('test positive', 'ts')]))
    g.append(box(190, 250, 120, 60, 'gray', [('1', 'tbig'), ('missed', 'ts')], fill='#ffffff'))
    g.append(box(530, 250, 120, 60, 'amber', [('999', 'tbig'), ('false alarms', 'ts')]))
    g.append(box(710, 250, 120, 60, 'gray', [('98,901', 'tbig'), ('correctly clear', 'ts')], fill='#ffffff'))
    g.append(box(220, 350, 400, 70, 'purple', [('P(sick | positive) = 99 ÷ (99 + 999) ≈ 9%', 'tb'), ('most positive results are false alarms', 'ts')]))
    g.append(line(70, 310, 70, 385, 'red', dash=True))
    g.append(line(70, 385, 220, 385, 'red', dash=True))
    g.append(line(590, 310, 590, 335, 'amber', dash=True))
    g.append(line(590, 335, 520, 350, 'amber', dash=True))
    g.append(banner('THE BASE-RATE TRAP', 'When something is rare, even an excellent test produces mostly false alarms. The same logic explains why accuracy misleads on rare fraud (module 6).', 'purple', y=440, h=80))
    return svg(''.join(g))


def m8_luck():
    g = [T(10, 22, 'MODEL A: 900/1,000 RIGHT · MODEL B: 912/1,000 · SHUFFLED 10,000 TIMES (1.8 NOTEBOOK)', 'th', 's', 'gray')]
    x0, y0, W, H = 40, 50, 520, 250
    sd = 1.4
    for k in range(-24, 25):
        v = k * 0.2
        h = math.exp(-v * v / (2 * sd * sd)) * H
        x = x0 + (k + 24) / 49 * W
        c = 'red' if v >= 1.2 else 'gray'
        g.append(rect(round(x, 1), round(y0 + H - h, 1), round(W / 49 - 1.5, 1), round(h, 1), c, rx=0, sw=0, fill=col(c) if c == 'red' else C['gray'][1]))
    g.append(line(x0, y0 + H, x0 + W, y0 + H, 'gray', sw=1.2))
    xo = x0 + (6 + 24) / 49 * W
    g.append(line(round(xo, 1), y0, round(xo, 1), y0 + H, 'red', dash=True, sw=1.8))
    g.append(lab(xo + 92, y0 + 20, 'observed gap +1.2 points', 'red'))
    g.append(T(x0 + W / 2, y0 + H + 22, 'gap produced by pure luck (shuffled labels) →', 'tmx', 'm', 'gray'))
    g.append(box(590, 50, 240, 110, 'red', [('≈ 20%', 'tbig'), ('of shuffles beat the', 'ts'), ('observed gap by luck', 'ts')]))
    g.append(card(590, 176, 240, 124, 'gray', 'So…', ['✗ Not convincing evidence', '→ More test data, or a paired test'], cls='ts'))
    g.append(banner('BEFORE YOU SHIP A SMALL WIN', 'Ask how often luck alone would produce it. For two models scored on the same cases, McNemar’s test looks only at the cases where they disagree. Shape of the histogram is illustrative.', 'gray', y=350, h=110))
    return svg(''.join(g))


# ------------------------------------------------------------------ M09 Responsible AI
def m9_sources():
    return t_cards([
        ('HISTORICAL', 'The past was unfair', ['Data faithfully records biased decisions, such as old lending', '→ The model learns the bias as a pattern'], 'red'),
        ('REPRESENTATION', 'A group is missing', ['Few examples of some patients or customers', '→ More mistakes for exactly those people'], 'amber'),
        ('MEASUREMENT', 'A feature means different things', ['Past healthcare spending used as a stand-in for need', '→ Groups with less access look healthier'], 'purple'),
        ('LABEL', 'The answers are skewed', ['A condition historically underdiagnosed in some patients', '→ The “truth” the model learns is wrong'], 'purple')],
        cols=2, banner=('BIAS STARTS BEFORE TRAINING', 'The algorithm does exactly what it is told. If the data or the labels carry bias, a perfectly accurate model reproduces it.', 'red'))


def m9_proxy():
    g = [T(10, 22, 'REMOVING THE SENSITIVE COLUMN IS NOT ENOUGH', 'th', 's', 'red')]
    g.append(box(30, 60, 200, 70, 'gray', [('Group membership', 'tb'), ('column removed', 'ts')], dash=True))
    g.append(line(40, 70, 220, 120, 'red', sw=2))
    g.append(line(40, 120, 220, 70, 'red', sw=2))
    g.append(box(30, 200, 200, 70, 'amber', [('Zip code', 'tb'), ('strongly tracks group', 'ts')]))
    g.append(arrow(130, 130, 130, 200, 'red', dash=True))
    g.append(lab(180, 165, 'correlated', 'red'))
    g.append(box(30, 300, 200, 60, 'blue', [('Income, debt', 'tb')]))
    g.append(box(330, 220, 180, 80, 'amber', [('Loan model', 'tb'), ('never saw the group', 'ts')]))
    g.append(arrow(230, 235, 330, 250, 'amber'))
    g.append(arrow(230, 330, 330, 275, 'blue'))
    g.append(arrow(510, 260, 590, 260, 'amber'))
    g.append(box(590, 210, 240, 100, 'red', [('Group B refused', 'tb'), ('about twice as often', 'ts'), ('when they would repay', 'ts')]))
    g.append(card(330, 40, 500, 140, 'purple', 'Other common proxies', ['School, first name, shopping patterns, device type, spending history', '→ Anything correlated with the protected attribute can carry it'], cls='ts'))
    g.append(banner('TEST OUTCOMES, NOT INPUTS', 'The only reliable check is to measure results for each group. The 1.9 notebook shows a model learning bias through a zip-code proxy it was never told about.', 'red', y=390, h=110))
    return svg(''.join(g))


def m9_fair():
    return t_compare([
        dict(t='Demographic parity', s='same approval rate per group', c='purple', items=['→ Simple to measure', '⚠ Ignores whether people actually qualify',
                                                                                         ('h', 'ASKS'), '“Are groups approved equally often?”']),
        dict(t='Equal opportunity', s='qualified people approved equally', c='teal', items=['→ True positive rate per group', '→ Part of “equalized odds”',
                                                                                            ('h', 'ASKS'), '“Do good borrowers get the same chance?”']),
        dict(t='Calibration', s='a score means the same everywhere', c='amber', items=['→ 0.3 risk = 30% default, in every group', '⚠ Can hold while approval rates differ',
                                                                                       ('h', 'ASKS'), '“Can each group trust its score?”'])],
        banner=('THEY CONFLICT', 'When groups differ in their underlying rates, these definitions generally cannot all hold at once. Choosing one is a policy decision about which harm matters most.', 'red'))


def m9_loans():
    g = [T(10, 22, '100 APPLICANTS · TWO GROUPS · WHO WOULD HAVE REPAID IS KNOWN', 'th', 's', 'gray')]
    g.append(T(10, 58, 'Approval rate', 'tb'))
    sv, y = bars(10, 70, 170, 380, [('Group A (60 people)', 60, 'blue', '60%  (36)'), ('Group B (40 people)', 40, 'amber', '40%  (16)')], 100)
    g.append(sv)
    g.append(T(10, y + 20, 'Qualified applicants approved', 'tb'))
    sv, y = bars(10, y + 32, 170, 380, [('Group A (40 qualified)', 85, 'blue', '85%  (34)'), ('Group B (25 qualified)', 60, 'amber', '60%  (15)')], 100)
    g.append(sv)
    g.append(card(630, 50, 200, 120, 'red', 'Ratio 0.67', ['0.40 ÷ 0.60', '✗ Below 0.80: flag for review'], cls='ts'))
    g.append(card(630, 186, 200, 120, 'red', 'Gap 25 points', ['85% vs 60% of good borrowers', '✗ Unequal opportunity'], cls='ts'))
    g.append(banner('BOTH CHECKS AGREE HERE', 'Investigate before use: look for a proxy, biased historical labels or too little group B data. The four-fifths rule is a rule of thumb from US employment guidelines, not a legal verdict.', 'red', y=340, h=110))
    return svg(''.join(g))


def m9_notebook():
    g = [T(10, 22, 'GOOD BORROWERS REFUSED · SYNTHETIC LENDING DATA · 1.9 NOTEBOOK (FAIRLEARN)', 'th', 's', 'gray')]
    g.append(T(10, 58, 'Trained on biased history, with a zip-code proxy', 'tb', 's', 'red'))
    sv, y = bars(10, 70, 120, 420, [('Group A', 16.3, 'blue', '16%'), ('Group B', 33.3, 'amber', '33%')], 40)
    g.append(sv)
    g.append(T(10, y + 20, 'Proxy removed, trained on true outcomes', 'tb', 's', 'green'))
    sv, y = bars(10, y + 32, 120, 420, [('Group A', 12.6, 'blue', '13%'), ('Group B', 14.1, 'amber', '14%')], 40)
    g.append(sv)
    g.append(card(620, 50, 210, 260, 'purple', 'What to notice', ['The model never saw the group column', '✗ Bias arrived through the proxy and the labels', '→ Fix both; overall accuracy hid it'], cls='ts'))
    g.append(banner('A CAVEAT FOR REAL LIFE', 'Lenders rarely know the true outcome for people they refused, so “train on true outcomes” is a teaching shortcut. Real fixes combine data work, constraints and monitoring.', 'purple', y=350, h=110))
    return svg(''.join(g))


def m9_explain():
    return t_compare([
        dict(t='Read the model directly', s='interpretable by design', c='teal', items=['✓ Logistic regression weights', '✓ A shallow tree’s rules',
                                                                                        '⚠ Less flexible', ('h', 'GOOD FOR'), 'Regulated decisions with reason codes']),
        dict(t='Explain a complex model', s='post-hoc tools: SHAP, LIME', c='purple', items=['→ Estimate which features drove a decision', '⚠ An approximation of the model, not the model',
                                                                                              ('h', 'LOCAL'), '“Why was this loan declined?”', ('h', 'GLOBAL'), '“What matters most overall?”'])],
        banner=('EXPLANATIONS EXPOSE PROXIES', 'A zip code quietly pushing one group’s scores down is often visible in feature attributions, long before a complaint arrives.', 'purple'))


def m9_cycle():
    g = []
    nodes = [(90, 70, 'Past decisions', 'blue'), (290, 70, 'Training data', 'red'), (490, 70, 'Data audit', 'purple'), (700, 70, 'Train model', 'amber'),
             (700, 230, 'Per-group metrics', 'purple'), (490, 230, 'Explanations', 'purple'), (290, 230, 'Human review', 'gray'), (90, 230, 'Live decisions', 'teal')]
    for i, (x, y, t, c) in enumerate(nodes):
        g.append(box(x - 80, y - 32, 160, 64, c, [(t, 'tb')]))
        if i < len(nodes) - 1:
            nx, ny = nodes[i + 1][:2]
            if ny == y:
                g.append(arrow(x + (80 if nx > x else -80), y, nx - (80 if nx > x else -80), ny, c))
            else:
                g.append(arrow(x, y + 32, nx, ny - 32, c))
    g.append(arrow(90, 198, 90, 102, 'red', dash=True))
    g.append(lab(150, 150, 'becomes new history', 'red'))
    g.append(card(10, 300, 400, 210, 'red', 'The feedback loop', ['People the model refuses never get the chance to repay', '→ Their good outcomes are never recorded', '→ The next model learns an even stronger bias'], cls='ts'))
    g.append(card(430, 300, 400, 210, 'green', 'So the checks repeat', ['✓ Audit data before every retraining', '✓ Per-group metrics and explanations every release', '✓ An accountable person signs off'], cls='ts'))
    return svg(''.join(g))


# ------------------------------------------------------------------ M10 Wrap-up
def m10_recap():
    return t_cards([
        ('1.1', 'AI is a moving label', 'Six eras, two winters; everything real is narrow', 'gray'),
        ('1.2', 'Five kinds of AI', 'Classify by where the logic comes from', 'gray'),
        ('1.3', 'Three ways to learn', 'Labels, structure or rewards', 'teal'),
        ('1.4', 'Judge on unseen data', 'Train, validate, test once; read the gap', 'teal'),
        ('1.5', 'Algorithms assume shapes', 'Baseline first, then make them compete', 'amber'),
        ('1.6', 'Pick the right metric', 'Precision, recall and the threshold are business choices', 'purple'),
        ('1.7', 'Data fails silently', 'One shared pipeline prevents skew', 'blue'),
        ('1.8', 'Four kinds of math', 'Dot products, Bayes, gradients, luck checks', 'gray'),
        ('1.9', 'Bias starts in the data', 'Measure per group; audit every retraining', 'purple')], cols=3, cls='ts')


def m10_project():
    return t_flow([
        ('1 · Frame', 'module 3', 'teal'), ('2 · Clean', 'module 7', 'blue'), ('3 · Split', 'module 4', 'teal'),
        ('4 · Compare', 'module 5', 'amber'), ('5 · Evaluate', 'modules 6 + 9', 'purple')],
        details=[['Churn next month: supervised classification', 'Agree the lead metric'], ['Dedupe, standardize, fill + flag', 'One pipeline object'],
                 ['70 / 15 / 15, split by customer', 'Lock the test set'], ['Logistic baseline vs gradient boosting', 'Same folds'],
                 ['Precision, recall, threshold from costs', 'Per-group check']],
        banner=('MINI PROJECT · ABOUT 2 HOURS', 'Use any public churn dataset and the Phase 1 notebooks as templates. Deliver a one-page model card: data, metric, threshold, results, fairness check and known limits.', 'amber'))


def m10_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the eight Colab notebooks', 'Score 4 of 5 on each quiz to mark it complete in the LMS'], 'teal'),
        ('NEXT', 'Phase 2: Deep Learning Foundations', ['Neural networks, backpropagation, CNNs and more', 'Builds directly on modules 4, 5 and 8'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter’s folded “Go deeper” section has the formal definitions and sources'], 'gray')],
        cols=3, banner=('YOU CAN NOW', 'Explain what AI is, choose how a model should learn, tell whether it works, keep its data honest, and check it is fair.', 'green'))


MODULES_C = [
    dict(id=7, name='Data Foundations', c='blue', slides=[
        S(kind='overview', svg=ov(['Data'], 'Why are most ML problems really data problems, and how do you keep data honest?', [
            ('07.1', 'The pipeline', 'from source to model', 'blue'), ('07.2', 'Ten messy rows', 'a worked example', 'red'),
            ('07.3', 'Feature engineering', 'three jobs', 'blue'), ('07.4', 'Why is it missing?', 'MCAR, MAR, MNAR', 'amber'),
            ('07.5', 'Four quality questions', 'completeness to timeliness', 'blue'), ('07.6', 'Training-serving skew', 'two paths, one model', 'red'),
            ('07.7', 'One shared pipeline', 'the fix, in code', 'teal'), ('07.8', 'Top 5 anti-patterns', 'what breaks in practice', 'red')], compact=True),
          bullets=['Describe a <b>data pipeline</b> end to end', 'Find and fix <b>messy data</b>', 'Build <b>features</b> safely', 'Prevent <b>training-serving skew</b>'],
          notes="Models get the attention; data decides the outcome. This module is unglamorous and it is where most real-world model quality is won or lost."),
        S(title='The Data Pipeline', svg=m7_pipe, acc='blue', bullets=['Data passes through <b>five stages</b>', 'Each can <b>corrupt</b> it', 'Failures are <b>silent</b>', '<b>Validate</b> before training'],
          notes="Stress the banner: data problems do not crash anything. A pipeline that runs green every night can be feeding a model garbage. Automated validation is how you hear about it."),
        S(title='Ten Messy Rows', svg=m7_messy, acc='red', bullets=['A <b>duplicate</b> counts twice', '<b>Spellings</b> split one category', '<b>Gaps</b> need a decision', '<b>Impossible</b> values need a person'],
          notes="This is the chapter's worked example. Ask the room to spot the problems before you reveal the cards. Point out that the $4,200 bill goes back to the billing team; data cleaning is partly a conversation, not just code."),
        S(title='Feature Engineering: Three Jobs', svg=m7_jobs, acc='blue', bullets=['<b>Encode</b> categories', '<b>Scale</b> numbers', '<b>Fill or flag</b> gaps', 'Learn each step from <b>training data</b>'],
          notes="The banner connects back to module 4: if you compute the median from all the data before splitting, test information leaks into training. Fit preparation steps on training data only."),
        S(title='Why Is It Missing?', svg=m7_missing, acc='amber', bullets=['<b>MCAR</b>: random, safe to drop', '<b>MAR</b>: depends on other data', '<b>MNAR</b>: depends on itself', 'Missing can be <b>information</b>'],
          notes="MNAR is the one to dwell on. If sicker patients get more lab tests, a missing test result means 'probably healthier'. Delete those rows and the model learns from a skewed population."),
        S(title='Four Data-Quality Questions', svg=m7_quality, acc='blue', bullets=['<b>Completeness</b>', '<b>Accuracy</b>', '<b>Consistency</b>', '<b>Timeliness</b>'],
          notes="These four make a good checklist for any dataset review. The banner sets up the next slide: you can pass all four and still fail."),
        S(title='Training-Serving Skew', svg=m7_skew, acc='red', bullets=['Same feature, <b>two implementations</b>', 'Model sees inputs it <b>never learned</b>', '<b>No error</b>, worse predictions', 'Test that paths <b>match</b>'],
          notes="This is one of the most common production failures in ML. A data scientist fills gaps with the median in Python; an engineer rewrites the feature in Java for speed and fills with zero. Accuracy drops and nobody gets an alert."),
        S(title='One Shared Pipeline', svg=m7_shared, acc='teal', bullets=['Steps saved <b>with the model</b>', 'Same fitted values <b>everywhere</b>', 'Handles <b>unseen</b> categories', 'Notebook: churn <b>0.29</b>, no crash'],
          notes="The fix is structural: package the preparation with the model so training and serving cannot drift apart. The 1.7 notebook builds exactly this with scikit-learn, and a feature store does the same at larger scale."),
        S(kind='anti', title='Module 7 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Writing feature code twice', 'Offline accuracy, production drift, no error', 'One shared pipeline or feature store; parity tests'),
            ('Filling gaps from all the data', 'Leaked statistics inflate validation scores', 'Split first; fit preparation on training only'),
            ('Dropping every row with a gap', 'The model ignores exactly the people who matter', 'Ask why it is missing; add a “was missing” flag'),
            ('No automated validation', 'A broken source feed silently retrains a worse model', 'Schema, range and null-rate checks that block the run'),
            ('Cleaning by hand, once', 'Next month’s data has the same problems', 'Put every cleaning rule in versioned code')]),
          bullets=['Data fails <b>silently</b>', 'Prepare from <b>training data</b>', 'Missing can be <b>signal</b>', 'One pipeline, <b>two paths</b>'],
          notes="If teams fix only one thing from this list, make it the first. Training-serving skew is expensive precisely because it is invisible."),
    ]),
    dict(id=8, name='Math Refresher', c='gray', slides=[
        S(kind='overview', svg=ov(['Math'], 'Which math do you actually need to understand how a model learns, and when to trust its results?', [
            ('08.1', 'Vectors and dot products', 'how predictions are computed', 'blue'), ('08.2', 'Cosine similarity', 'direction, not length', 'teal'),
            ('08.3', 'Gradient descent by hand', 'how learning happens', 'teal'), ('08.4', 'The learning rate', 'too small, right, too big', 'amber'),
            ('08.5', 'Bayes and the base rate', 'why most alarms are false', 'purple'), ('08.6', 'Is a small win real?', 'luck versus skill', 'gray'),
            ('08.7', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Compute a <b>dot product</b>', 'Take a <b>gradient step</b> by hand', 'Use <b>Bayes</b> on a rare event', 'Judge whether a win is <b>luck</b>'],
          notes="This module is a toolkit. You can teach it first, last, or slide by slide when an idea comes up elsewhere. Every slide has a small calculation learners can check on paper."),
        S(title='Vectors and the Dot Product', svg=m8_dot, acc='blue', bullets=['A <b>vector</b> is a list of numbers', 'Multiply <b>matching</b> entries', 'Then <b>add</b> them up', 'That is a linear <b>prediction</b>'],
          notes="Do the arithmetic aloud: 2 times 0.5 is 1, 1 times 2 is 2, 3 times 1 is 3; total 6. Then point out that this single operation is the core of linear models and of every layer in a neural network."),
        S(title='Cosine Similarity: Direction, Not Length', svg=m8_cos, acc='teal', bullets=['Measures <b>alignment</b>', '1 = same direction', '0 = unrelated', 'Powers <b>search and retrieval</b>'],
          notes="The arrows are illustrative. Vectors a and b point the same way, so they are about the same thing even though b is a longer document. That length-independence is why search and RAG use cosine similarity."),
        S(title='Gradient Descent by Hand', svg=m8_gd, acc='teal', bullets=['Loss starts at <b>36</b>', 'One step: w from <b>1 to 3.4</b>', 'Loss drops to <b>1.44</b>', 'Three steps: <b>0.002</b>'],
          notes="Work the first row of the table on the board. Gradient is 2 times (2 minus 8) times 2, which is minus 24. New w is 1 minus 0.1 times minus 24, which is 3.4. The curve shows each step landing closer to the bottom at w equals 4."),
        S(title='The Learning Rate', svg=m8_lr, acc='amber', bullets=['Too small: <b>crawls</b>', 'Right: <b>settles</b>', 'Too big: <b>diverges</b>', 'First fix: <b>divide by 10</b>'],
          notes="Every practitioner has watched a loss curve shoot to infinity. Nine times out of ten the learning rate is too high. The notebook invites learners to set it to 0.3 and see it happen."),
        S(title='Bayes and the Base-Rate Trap', svg=m8_bayes, acc='purple', bullets=['Rare condition: <b>1 in 1,000</b>', 'Test: <b>99%</b> accurate', 'Positive means sick only <b>9%</b> of the time', 'Think in <b>counts</b>, not percentages'],
          notes="This one surprises almost everyone, including doctors in published studies. The trick is to stop thinking in percentages and imagine 100,000 people. False alarms from the huge healthy group swamp the few real cases."),
        S(title='Is a Small Win Real?', svg=m8_luck, acc='gray', bullets=['B beats A by <b>1.2 points</b>', 'Luck does that <b>~20%</b> of the time', 'Not <b>convincing</b>', 'Use <b>more data</b> or a paired test'],
          notes="Leaderboards are full of wins smaller than this. The shuffle test asks a simple question: if the models were identical, how often would we see a gap this big? About one time in five here, so we should not ship on this evidence alone."),
        S(kind='anti', title='Module 8 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Learning rate too high', 'Loss oscillates or explodes; training “doesn’t work”', 'Lower it by 10×; use a learning-rate schedule'),
            ('Ignoring the base rate', 'Every alert treated as probably real; trust collapses', 'Work through counts; report precision at the real prevalence'),
            ('Shipping on a small win', 'The new model is no better in production', 'Enough test data; paired tests; confidence intervals'),
            ('Correlation read as causation', 'Interventions that change nothing', 'Experiments or causal methods before acting'),
            ('Raw distances on unscaled data', 'Similarity driven by units, not meaning', 'Normalize; use cosine for embeddings')]),
          bullets=['Predictions are <b>dot products</b>', 'Learning is <b>gradient descent</b>', 'Rare events need <b>Bayes</b>', 'Small wins need <b>statistics</b>'],
          notes="Each anti-pattern here maps to one slide. They are math mistakes that show up as business mistakes."),
    ]),
    dict(id=9, name='Responsible AI', c='purple', slides=[
        S(kind='overview', svg=ov(['Ethics'], 'Where does bias come from, what does “fair” mean, and how do you check a model before it harms someone?', [
            ('09.1', 'Where bias comes from', 'four sources', 'red'), ('09.2', 'Proxies', 'removing a column is not enough', 'red'),
            ('09.3', 'Three definitions of fair', 'and why they conflict', 'purple'), ('09.4', '100 loan applicants', 'a worked example', 'purple'),
            ('09.5', 'Biased history, in code', 'notebook results', 'amber'), ('09.6', 'Explaining decisions', 'read it or explain it', 'teal'),
            ('09.7', 'Checks across the lifecycle', 'and the feedback loop', 'purple'), ('09.8', 'Top 5 anti-patterns', 'what breaks in practice', 'red')], compact=True),
          bullets=['Name four <b>sources of bias</b>', 'Compute two <b>fairness</b> measures', 'Explain how <b>proxies</b> work', 'Place checks across the <b>lifecycle</b>'],
          notes="In finance, healthcare and telecom, this is not optional. Regulators increasingly expect evidence of how bias was tested and why a model decided what it did. Most of the tools are ones learners already have from module 6."),
        S(title='Where Bias Comes From', svg=m9_sources, acc='red', bullets=['<b>Historical</b>: the past was unfair', '<b>Representation</b>: groups missing', '<b>Measurement</b>: misleading stand-ins', '<b>Label</b>: skewed answers'],
          notes="The measurement example is drawn from a well-known healthcare case: using past spending as a proxy for medical need understated the needs of patients who had less access to care. The data was accurate; the stand-in was wrong."),
        S(title='Proxies: Removing the Column Is Not Enough', svg=m9_proxy, acc='red', bullets=['Correlated features <b>carry</b> the signal', 'The model never sees the <b>group</b>', 'Outcomes still <b>differ</b>', 'Check <b>results</b>, not inputs'],
          notes="'We don't use race or gender, so the model is fair' is the most common misconception in this area. Correlated features rebuild the information. The only reliable test is outcomes per group."),
        S(title='Three Definitions of Fair', svg=m9_fair, acc='purple', bullets=['<b>Parity</b>: equal approval rates', '<b>Opportunity</b>: equal for the qualified', '<b>Calibration</b>: scores mean the same', 'They usually <b>conflict</b>'],
          notes="Do not let anyone leave thinking there is one correct fairness metric. Each protects against a different harm. Choosing among them is a policy decision that the business, legal and affected groups should be part of."),
        S(title='100 Loan Applicants', svg=m9_loans, acc='purple', bullets=['Approval: <b>60% vs 40%</b>', 'Ratio <b>0.67</b>: below 0.80', 'Qualified approved: <b>85% vs 60%</b>', 'Investigate <b>before use</b>'],
          notes="The chapter's worked example. Work the ratio on the board. Then ask: if group B genuinely had fewer qualified applicants, which check would still matter? That is equal opportunity, the bottom pair of bars."),
        S(title='A Model Trained on Biased History', svg=m9_notebook, acc='amber', bullets=['Group B good borrowers refused <b>33%</b>', 'Group A: <b>16%</b>', 'Without proxy and bias: <b>14% vs 13%</b>', 'Overall accuracy <b>hid it</b>'],
          notes="Real numbers from the 1.9 notebook, on synthetic data built to contain a past bias and a zip-code proxy. The model was never given the group column and still doubled the refusal rate for good group B borrowers."),
        S(title='Explaining Decisions', svg=m9_explain, acc='teal', bullets=['Some models are <b>readable</b>', 'Others need <b>SHAP or LIME</b>', '<b>Local</b>: one decision', '<b>Global</b>: the whole model'],
          notes="Explanations serve two audiences: the customer who was declined and the team auditing the model. Post-hoc tools are approximations, so treat them as evidence, not proof."),
        S(title='Checks Across the Lifecycle', svg=m9_cycle, acc='purple', bullets=['Audit <b>data</b> before training', 'Measure <b>per group</b> after', 'A <b>person</b> signs off', 'Repeat at <b>every retraining</b>'],
          notes="Follow the dashed red arrow: decisions become the next training set. Refused applicants never get to show they would have repaid, so the bias can grow with each cycle unless someone checks."),
        S(kind='anti', title='Module 9 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('“We removed the protected column”', 'Bias persists through zip code, school or spending', 'Measure outcomes per group; hunt for proxies'),
            ('Overall accuracy only', 'A model that fails one group badly ships', 'Report confusion-matrix metrics for every group'),
            ('Auditing once at launch', 'Bias grows over retraining cycles', 'Re-audit on every model or data change'),
            ('Picking a fairness metric by default', 'The wrong harm gets optimized', 'Decide with business, legal and affected groups'),
            ('Explanations nobody reads', 'Proxies and odd drivers go unnoticed', 'Review attributions as part of release sign-off')]),
          bullets=['Bias starts in the <b>data</b>', 'Proxies carry it <b>silently</b>', '“Fair” is a <b>choice</b>', 'Audit <b>continuously</b>'],
          notes="These are the failures that end up in the news. Every one of them is preventable with checks learners can run with the tools from this phase."),
    ]),
    dict(id=10, name='Wrap-up', c='amber', slides=[
        S(title='Phase 1 in One Slide', svg=m10_recap, acc='amber', bullets=['Nine chapters, <b>nine ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Together: a <b>working mental model</b>'],
          notes="Ask learners to cover the cards and recall one idea per chapter. If they can, Phase 1 has done its job."),
        S(title='Mini Project: A Churn Model, End to End', svg=m10_project, acc='amber', bullets=['Frame, clean, split', 'Compare against a <b>baseline</b>', 'Choose a <b>threshold</b> from costs', 'Check <b>fairness</b>, write a model card'],
          notes="This ties every module together in one small project. The deliverable is deliberately a one-page model card, not a notebook: it forces learners to explain their choices in plain words."),
        S(title='What’s Next', svg=m10_next, acc='green', bullets=['Finish the <b>notebooks and quizzes</b>', 'Start <b>Phase 2</b>: deep learning', 'Use <b>Go deeper</b> for reference', 'Press <b>M</b> to revisit any module'],
          notes="Close by pointing learners at the site: every chapter has the interactive diagram, the notebook and the quiz. Passing a quiz marks the chapter complete in their Regenesis Learn progress."),
    ]),
]

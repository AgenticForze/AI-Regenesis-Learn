"""Phase 1 deck — M04 Core ML concepts, M05 Classical algorithms, M06 Evaluation metrics."""
import math
import random
from p1_common import *


# ------------------------------------------------------------------ M04 Core ML concepts
def m4_features():
    g = [T(10, 24, 'A HOUSE IS NOT FED TO A MODEL AS A HOUSE', 'th', 's', 'gray')]
    g.append(boxw(10, 40, 200, 110, 'gray', 'One house', '3-bed brick house, built 1998, near the river, 9 miles out'))
    g.append(arrow(210, 95, 300, 95, 'blue'))
    feats = [('1,850', 'sq ft'), ('3', 'bedrooms'), ('1998', 'year built'), ('9.0', 'miles out')]
    for i, (v, n) in enumerate(feats):
        x = 300 + i * 132
        g.append(box(x, 52, 120, 56, 'blue', [(v, 'tbig'), (n, 'ts')]))
    g.append(T(300, 132, 'feature vector  x = [1850, 3, 1998, 9.0]', 'tm', 's', 'blue'))
    g.append(card(10, 180, 265, 230, 'blue', 'Numeric', ['Age, amount, distance', '→ Often scaled so one unit-heavy feature does not dominate', '$income 64,000 → 0.41'], badge='SCALE'))
    g.append(card(288, 180, 265, 230, 'blue', 'Categorical', ['Plan tier, diagnosis code', '→ One-hot: a 0/1 column per category, no invented order', '$Gold → [1, 0, 0]'], badge='ONE-HOT'))
    g.append(card(566, 180, 264, 230, 'blue', 'Ordinal', ['Low / Medium / High risk', '→ Keep the order as integers', '$Medium → 2'], badge='ORDER'))
    g.append(banner('FEATURES = WHAT THE MODEL SEES', 'Choosing and building features is feature engineering (module 7). Here we assume they exist and ask: how do we know the model will work on new houses?', 'blue', y=428, h=92))
    return svg(''.join(g))


def m4_split():
    g = []
    g.append(cyl(10, 150, 150, 120, 'blue', [('Labeled data', 'tb'), ('10,000 loans', 'ts')]))
    g.append(arrow(160, 210, 220, 210, 'blue'))
    g.append(diamond(275, 210, 110, 90, 'gray', [('Split', 'tb'), ('once', 'ts')]))
    sets = [(30, 'Training set', '70% · 7,000', 'Learn from it', 'teal', 'Practice problems'),
            (180, 'Validation set', '15% · 1,500', 'Choose and tune with it', 'purple', 'Mock exams'),
            (330, 'Test set', '15% · 1,500', 'Score once, at the end', 'amber', 'The final exam')]
    for y, t, s, job, c, an in sets:
        g.append(poly([(330, 210), (360, 210), (360, y + 40), (390, y + 40)], c))
        g.append(boxw(390, y, 170, 80, c, t, s))
        g.append(arrow(560, y + 40, 600, y + 40, c))
        g.append(box(600, y, 230, 80, c, [(job, 'tb'), (an, 'ts')], fill='#ffffff'))
    g.append(T(600, 445, 'STUDENT ANALOGY', 'th', 's', 'gray'))
    p, _ = para(600, 452, 'Practice teaches, mock exams check the studying, and the final exam is taken once.', 230, 'ts')
    g.append(p)
    g.append(T(10, 330, 'WHY NOT GRADE ON TRAINING DATA?', 'th', 's', 'red'))
    p, _ = para(10, 338, 'A flexible model can memorize the answers. It looks perfect and then fails on new data.', 330, 'tr')
    g.append(p)
    g.append(T(10, 430, 'TOO LITTLE DATA?', 'th', 's', 'gray'))
    p, _ = para(10, 438, 'Use k-fold cross-validation instead of one fixed validation set (slide 04.6).', 330, 'tr')
    g.append(p)
    return svg(''.join(g))


def _fitpanel(x, title, kind, c, trn, val):
    g = [rect(x, 30, 260, 260, c, fill='#ffffff'), T(x + 130, 54, title, 'tb', 'm', c)]
    rnd = random.Random(4)
    pts = []
    for i in range(14):
        t = i / 13
        y = math.sin(t * 3.1) * 0.8 + rnd.gauss(0, 0.17)
        pts.append((t, y))
    X = lambda t: x + 20 + t * 220
    Y = lambda v: 200 - v * 100
    for t, v in pts:
        g.append(circ(round(X(t), 1), round(Y(v), 1), 4, 'gray', fill=col('gray')))
    if kind == 'under':
        line_pts = [(X(0), Y(0.15)), (X(1), Y(0.15))]
    elif kind == 'good':
        line_pts = [(X(i / 40), Y(math.sin(i / 40 * 3.1) * 0.8)) for i in range(41)]
    else:
        line_pts = [(X(t), Y(v)) for t, v in pts]
    d = ' '.join(f'{a:.1f},{b:.1f}' for a, b in line_pts)
    g.append(f'<polyline points="{d}" fill="none" stroke="{col(c)}" stroke-width="2.6"/>')
    g.append(T(x + 16, 316, f'train {trn}', 'tm', 's', 'teal'))
    g.append(T(x + 140, 316, f'validation {val}', 'tm', 's', 'purple'))
    return ''.join(g)


def m4_fits():
    g = [_fitpanel(10, 'Underfitting', 'under', 'amber', '70%', '68%'), _fitpanel(290, 'Good fit', 'good', 'green', '88%', '85%'),
         _fitpanel(570, 'Overfitting', 'over', 'red', '99%', '71%')]
    g.append(card(10, 340, 260, 180, 'amber', 'Too simple', ['A straight line through a curve', '→ Bad even on training data', '→ Fix: more flexible model, better features']))
    g.append(card(290, 340, 260, 180, 'green', 'Just right', ['Follows the real pattern, ignores noise', '→ Small gap, both scores high']))
    g.append(card(570, 340, 260, 180, 'red', 'Memorized noise', ['Passes through every training point', '→ Big gap to validation', '→ Fix: simpler model, regularization, more data']))
    return svg(''.join(g))


def m4_curve():
    g = [T(10, 22, 'DECISION TREE ON 569 TUMOR BIOPSIES · FROM THE 1.4 NOTEBOOK', 'th', 's', 'gray')]
    xl = [str(i) for i in range(1, 11)]
    tr = [0.922, 0.962, 0.970, 0.980, 0.992, 1.0, 1.0, 1.0, 1.0, 1.0]
    va = [0.906, 0.941, 0.941, 0.953, 0.941, 0.941, 0.941, 0.941, 0.941, 0.941]
    g.append(linechart(70, 50, 600, 300, xl, [('training accuracy', tr, 'teal', False), ('validation accuracy', va, 'purple', False)],
                       ymin=0.88, ymax=1.02, yticks=[0.9, 0.95, 1.0], ylabel='accuracy', xlabel='max tree depth →',
                       bands=[(2.6, 3.4, 'best', 'green'), (4.6, 9, 'overfitting zone', 'red')], legend=False))
    for k, (nm, c) in enumerate([('training accuracy', 'teal'), ('validation accuracy', 'purple')]):
        y = 318 + k * 18
        g.append(line(420, y, 440, y, c, sw=2.4))
        g.append(T(446, y + 4, nm, 'ts', 's', c))
    g.append(card(690, 50, 140, 300, 'purple', 'Read it', ['Training climbs to 100%', 'Validation peaks at depth 4: 95.3%', 'Then the gap widens', '→ Test once: 94.2%'], cls='ts'))
    g.append(banner('THE BIAS–VARIANCE TRADE-OFF, IN REAL NUMBERS', 'More flexibility lowers bias (underfitting) but raises variance (overfitting). The goal is the depth where validation is best, not where training is perfect.', 'teal', y=400, h=120))
    return svg(''.join(g))


def m4_gap():
    return t_flow([
        ('1 · Training score', '98%', 'teal'), ('2 · The gap', '98 − 71 = 27 points', 'red'),
        ('3 · First fix', 'simpler or more data', 'amber'), ('4 · Check again', 'validation is what counts', 'green')],
        details=[['High: the model can learn the training data', '✓ Not underfitting'],
                 ['Far worse on customers it has not seen', '✗ Overfitting: memorized details'],
                 ['Limit tree depth', 'Add regularization', 'Collect more examples'],
                 ['After: 88% train, 85% val', '✓ Lower train score, much better validation']],
        banner=('THE OPPOSITE CASE', '72% training and 70% validation: a small gap but two low scores. That is underfitting, and more data will not help much. Use a more flexible model or better features.', 'amber'))


def m4_cv():
    g = [T(10, 24, 'K-FOLD CROSS-VALIDATION (K = 5)', 'th', 's', 'teal')]
    for r in range(5):
        y = 44 + r * 56
        g.append(T(10, y + 30, f'Run {r + 1}', 'tb'))
        for k in range(5):
            x = 90 + k * 104
            on = k == r
            g.append(box(x, y, 96, 44, 'purple' if on else 'teal', [('validate' if on else 'train', 'ts')], fill=None if on else '#ffffff'))
        g.append(arrow(610, y + 22, 640, y + 22, 'purple'))
        g.append(T(650, y + 27, f'score {["94.7", "95.6", "93.8", "96.0", "94.9"][r]}%', 'tm', 's', 'purple'))
    g.append(rect(90, 330, 512, 50, 'purple', fill='#ffffff', dash=True))
    g.append(T(346, 360, 'average = 95.0% ± 0.8  (illustrative)', 'tm', 'm', 'purple'))
    g.append(box(650, 330, 180, 50, 'amber', [('Test set', 'tb'), ('never in any fold', 'ts')]))
    g.append(banner('WHY BOTHER', 'One split gives one noisy estimate; another split could rank two models differently. Five folds give five scores and a spread, at the cost of five training runs. Stratify folds when one class is rare.', 'teal', y=410, h=110))
    return svg(''.join(g))


def m4_leak():
    return t_compare([
        dict(t='Overfitting', s='learned real patterns too specifically', c='amber', items=[
            '→ Training high, validation lower', '→ The gap tells you', ('h', 'FIX'), '✓ Simpler model, regularization, more data'],
             foot=('SIGNAL', 'A visible gap between training and validation')),
        dict(t='Data leakage', s='saw information it will not have later', c='red', items=[
            '✗ A feature computed from the label', '✗ Data from after the event', '✗ Same customer on both sides of the split',
            ('h', 'FIX'), '✓ Split by customer or by time; audit features'], foot=('SIGNAL', 'Validation looks suspiciously good, and there is no gap'))],
        banner=('THE DANGEROUS ONE IS QUIET', 'Overfitting shows up as a gap. Leakage corrupts the validation score itself, so everything looks right until production. Be suspicious of numbers that are too good.', 'red'))


# ------------------------------------------------------------------ M05 Classical algorithms
def _boundary_panel(x, y, w, h, title, kind, c):
    g = [rect(x, y, w, h, c, fill='#ffffff'), T(x + w / 2, y + 22, title, 'tb', 'm', c)]
    rnd = random.Random(11)
    X0, Y0, W, H = x + 14, y + 34, w - 28, h - 48
    P = lambda a, b: (X0 + a * W, Y0 + b * H)
    pts = []
    while len(pts) < 46:
        a, b = rnd.random(), rnd.random()
        r2 = ((a - 0.5) / 1.1) ** 2 + (b - 0.5) ** 2
        if 0.045 < r2 < 0.075:
            continue  # leave a clear margin around the true boundary
        pts.append((a, b, 1 if r2 < 0.05 else 0))
    if kind == 'line':
        (x1, y1), (x2, y2) = P(0.02, 0.15), P(0.98, 0.85)
        g.append(line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), c, sw=2.4))
    elif kind == 'tree':
        sq = [(0.27, 0.32), (0.4, 0.32), (0.4, 0.26), (0.62, 0.26), (0.62, 0.32), (0.74, 0.32), (0.74, 0.68), (0.6, 0.68),
              (0.6, 0.74), (0.4, 0.74), (0.4, 0.68), (0.27, 0.68)]
        d = 'M' + ' '.join(f'{P(a, b)[0]:.1f},{P(a, b)[1]:.1f}' for a, b in sq) + ' Z'
        g.append(f'<path d="{d}" fill="none" stroke="{col(c)}" stroke-width="2.4"/>')
    else:
        n = 48 if kind == 'knn' else 16
        pr = []
        for i in range(n):
            t = i / n * 2 * math.pi
            r = 0.255 + (0.025 * math.sin(5 * t) + 0.015 * math.cos(9 * t) if kind == 'knn' else 0.012 * (i % 2))
            pr.append(P(0.5 + 1.1 * r * math.cos(t), 0.5 + r * math.sin(t)))
        d = 'M' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pr) + ' Z'
        g.append(f'<path d="{d}" fill="none" stroke="{col(c)}" stroke-width="2.4" stroke-linejoin="round"/>')
    for a, b, k in pts:
        px, py = P(a, b)
        g.append(circ(round(px, 1), round(py, 1), 3.6, 'blue' if k else 'amber', fill=col('blue' if k else 'amber'), sw=0.8))
    return ''.join(g)


def m5_bias():
    g = [_boundary_panel(10, 10, 400, 245, 'Linear: a straight line cannot wrap a blob', 'line', 'teal'),
         _boundary_panel(430, 10, 400, 245, 'Decision tree: boxes made of steps', 'tree', 'amber'),
         _boundary_panel(10, 268, 400, 245, 'k-NN: follows the neighbors', 'knn', 'purple'),
         _boundary_panel(430, 268, 400, 245, 'Ensemble: a fine-grained shape', 'ens', 'green')]
    return svg(''.join(g))


def m5_linear():
    g = [T(10, 24, 'LOGISTIC REGRESSION: WEIGHTS × FEATURES, ADDED UP, SQUASHED TO A PROBABILITY', 'th', 's', 'amber')]
    feats = [('income ($k)', '64', '−0.03'), ('debt ratio', '0.42', '+3.1'), ('missed payments', '2', '+0.9')]
    for i, (n, v, w) in enumerate(feats):
        y = 50 + i * 80
        g.append(box(10, y, 170, 60, 'blue', [(n, 'tb'), (f'x = {v}', 'tm')]))
        g.append(arrow(180, y + 30, 360, 160, 'amber'))
        g.append(lab(260, y + 22 + (160 - y - 30) * 0.45, f'w = {w}', 'amber'))
    g.append(circ(400, 160, 40, 'amber'))
    g.append(T(400, 168, 'Σ', 'tbig', 'm', 'amber'))
    g.append(arrow(440, 160, 520, 160, 'amber'))
    g.append(box(520, 120, 140, 80, 'amber', [('squash', 'tb'), ('to 0 … 1', 'ts')]))
    g.append(arrow(660, 160, 700, 160, 'amber'))
    g.append(box(700, 120, 130, 80, 'purple', [('P(default)', 'tb'), ('= 0.27', 'tm')]))
    g.append(card(10, 300, 400, 220, 'green', 'Why lenders like it', ['✓ Every weight is readable: “more debt raised the risk”', '✓ Fast, stable, works with little data', '✓ Easy to explain to a regulator or customer']))
    g.append(card(430, 300, 400, 220, 'red', 'Where it struggles', ['✗ Assumes effects simply add up', '✗ Misses curves and interactions unless you build them in', '⚠ Needs scaled features if trained by gradient descent']))
    return svg(''.join(g))


def m5_trees():
    g = [T(10, 22, 'ONE TREE: A FLOWCHART OF QUESTIONS', 'th', 's', 'amber')]
    g.append(diamond(200, 70, 200, 70, 'amber', [('income > $50k?', 'tb')]))
    g.append(poly([(100, 70), (60, 70), (60, 140)], 'amber'))
    g.append(poly([(300, 70), (340, 70), (340, 140)], 'amber'))
    g.append(lab(80, 58, 'no', 'amber'))
    g.append(lab(320, 58, 'yes', 'amber'))
    g.append(diamond(60, 175, 110, 70, 'amber', [('debt > 40%?', 'ts')]))
    g.append(box(285, 145, 110, 56, 'green', [('approve', 'tb')]))
    g.append(arrow(60, 210, 60, 250, 'amber'))
    g.append(box(5, 250, 110, 50, 'red', [('decline', 'tb')]))
    g.append(poly([(115, 175), (160, 175), (160, 250)], 'amber'))
    g.append(box(120, 250, 110, 50, 'gray', [('review', 'tb')]))
    g.append(T(440, 22, 'MANY TREES', 'th', 's', 'green'))
    for i in range(3):
        x = 440 + i * 70
        g.append(f'<polygon points="{x + 30},40 {x + 58},100 {x + 2},100" fill="{C["green"][1]}" stroke="{col("green")}" stroke-width="1.6"/>')
        g.append(arrow(x + 30, 100, 545, 150, 'green'))
    g.append(box(495, 150, 100, 44, 'green', [('vote / average', 'ts')]))
    g.append(T(640, 70, 'Random forest', 'tb', 's', 'green'))
    p, _ = para(640, 78, 'Hundreds of trees on random slices; averaging cancels each one’s quirks.', 190, 'ts')
    g.append(p)
    g.append(T(440, 236, 'Gradient boosting', 'tb', 's', 'teal'))
    for i in range(4):
        x = 440 + i * 100
        g.append(box(x, 250, 80, 40, 'teal', [(f'tree {i + 1}', 'ts')]))
        if i:
            g.append(arrow(x - 20, 270, x, 270, 'teal'))
    g.append(T(440, 314, 'each new tree fixes the errors of the ones before', 'ts', 's'))
    g.append(card(10, 340, 400, 180, 'amber', 'A single tree', ['✓ Readable rules, mixed data, no scaling', '✗ Grown deep, it memorizes: high variance']))
    g.append(card(430, 340, 400, 180, 'green', 'Ensembles', ['✓ Usually the most accurate on big, messy tables', '✗ Harder to explain one decision', '→ Gradient boosting: the industry default for tabular data']))
    return svg(''.join(g))


def m5_others():
    return t_cards([
        ('K-NN', 'k-nearest neighbors', ['Keeps every example', 'Finds the k most similar past cases and copies their answer', '✓ Intuitive: shows the look-alikes', '✗ Slow on big data; struggles with many features', '⚠ Scale features first'], 'purple'),
        ('SVM', 'Support vector machine', ['Finds the boundary with the widest gap between classes', '✓ Strong on medium-sized data', '→ Kernels allow curved boundaries', '⚠ Needs scaling and tuning'], 'teal'),
        ('NAIVE BAYES', 'Naive Bayes', ['Applies probability rules, assuming features are independent', '✓ Fast; needs little data', '✓ Classic for spam and short text', '✗ The independence assumption is rarely true'], 'amber')], cols=3)


def m5_pick():
    g = []
    g.append(box(10, 30, 180, 64, 'blue', [('Labeled table', 'tb'), ('cases × features', 'ts')]))
    qs = [('Must you explain', 'every decision?', 'Logistic regression', 'or a shallow tree', 'green'),
          ('Large, messy table?', 'many rows, mixed types', 'Gradient boosting', 'or random forest', 'green'),
          ('Is similarity the point?', '“cases like this one”', 'k-nearest neighbors', 'scale features first', 'purple')]
    for i, (q1, q2, a1, a2, c) in enumerate(qs):
        y = 30 + i * 112
        g.append(diamond(350, y + 32, 230, 84, 'purple', [(q1, 'tb'), (q2, 'ts')]))
        g.append(arrow(465, y + 32, 600, y + 32, c))
        g.append(lab(532, y + 22, 'yes', c))
        g.append(box(600, y, 230, 64, c, [(a1, 'tb'), (a2, 'ts')]))
        if i < 2:
            g.append(arrow(350, y + 74, 350, y + 112 - 10, 'gray'))
            g.append(lab(376, y + 94, 'no', 'gray'))
    g.append(arrow(190, 62, 235, 62, 'blue'))
    g.append(arrow(350, 340, 350, 372, 'gray'))
    g.append(lab(376, 356, 'no', 'gray'))
    g.append(box(240, 372, 220, 60, 'amber', [('Logistic baseline', 'tb'), ('then try an ensemble', 'ts')]))
    g.append(banner('ALWAYS MAKE THEM COMPETE', 'Whatever you pick, compare it with a simple baseline on the same cross-validation folds. Short text with few examples? Also try Naive Bayes.', 'amber', y=448, h=72))
    return svg(''.join(g))


def m5_results():
    g = [T(10, 22, '569 BREAST TUMOR BIOPSIES · 30 MEASUREMENTS · 5-FOLD CROSS-VALIDATION · FROM THE 1.5 NOTEBOOK', 'th', 's', 'gray')]
    items = [('Logistic regression', 98.1, 'amber', '98.1% ± 0.7', 'explainable'), ('k-nearest neighbors (k=5)', 96.5, 'purple', '96.5% ± 1.0', 'shows look-alikes'),
             ('Random forest', 96.3, 'green', '96.3% ± 2.2', 'hard to explain'), ('Gradient boosting', 96.3, 'green', '96.3% ± 2.1', 'hard to explain'),
             ('Decision tree (depth 4)', 91.6, 'amber', '91.6% ± 1.9', 'readable rules')]
    y = 50
    for lbl, v, c, vt, note in items:
        g.append(T(240, y + 20, lbl, 'tr', 'e'))
        w = (v - 85) / 15 * 330
        g.append(rect(250, y, round(w, 1), 30, c, rx=2, fill=col(c)))
        g.append(T(256 + w, y + 20, vt, 'tm', 's', c))
        g.append(T(700, y + 20, note, 'ts', 's'))
        y += 50
    g.append(line(250, 44, 250, 300, 'gray', sw=1))
    g.append(T(250, 316, 'axis starts at 85%', 'ts', 's', 'gray'))
    g.append(banner('THE SIMPLE MODEL WON', 'On this clean, well-measured table, logistic regression is the most accurate and the easiest to explain. Ensembles usually pull ahead on bigger, messier data; you only find out by comparing.', 'amber', y=340, h=100))
    g.append(T(10, 470, 'Strongest logistic-regression signals: worst texture, radius error, worst radius', 'tr', 's', 'gray'))
    g.append(T(10, 494, '→ A clinician can check that these make medical sense, which builds trust.', 'tr', 's', 'teal'))
    return svg(''.join(g))


# ------------------------------------------------------------------ M06 Evaluation metrics
def _matrix(x, y, cw, ch, hl=None, small=False):
    g = []
    cls_v = 'tb' if small else 'tbig'
    g.append(T(x + cw * 1.5, y - 10, 'ACTUALLY FRAUD', 'th', 'm', 'gray'))
    g.append(T(x + cw * 2.5, y - 10, 'ACTUALLY FINE', 'th', 'm', 'gray'))
    cells = [('TP', '15', 'caught', 'green', 1, 0), ('FP', '15', 'false alarm', 'red', 2, 0), ('FN', '5', 'missed', 'red', 1, 1), ('TN', '965', 'left alone', 'green', 2, 1)]
    g.append(box(x, y, cw - 6, ch - 6, 'gray', [('Flagged', 'tb')], fill='#ffffff'))
    g.append(box(x, y + ch, cw - 6, ch - 6, 'gray', [('Not flagged', 'tb')], fill='#ffffff'))
    for k, v, s, c, cx, cy in cells:
        on = hl is None or k in hl
        g.append(box(x + cx * cw, y + cy * ch, cw - 6, ch - 6, c if on else 'gray', [(k, 'th'), (v, cls_v), (s, 'ts')], op=None if on else 0.35))
    return ''.join(g)


def m6_matrix():
    g = [_matrix(10, 40, 160, 110)]
    g.append(T(10, 290, '1,000 TRANSACTIONS · 20 OF THEM FRAUD · THRESHOLD 0.5', 'th', 's', 'purple'))
    g.append(card(500, 30, 330, 240, 'purple', 'Every metric starts here', ['Each prediction lands in exactly one cell', '→ Flagged and fraud: true positive', '→ Flagged but fine: false positive', '→ Missed fraud: false negative', '→ Correctly ignored: true negative']))
    g.append(banner('THE MODEL DOES NOT CHOOSE THE THRESHOLD', 'It outputs a score from 0 to 1. You choose the cut-off that turns scores into flags, and every count in this table moves when you change it.', 'purple', y=320, h=96))
    g.append(T(10, 460, 'Rows = what the model did.  Columns = what was true.', 'tr', 's', 'gray'))
    return svg(''.join(g))


def m6_pr():
    g = [T(10, 22, 'PRECISION: LOOK ALONG THE FLAGGED ROW', 'th', 's', 'teal'), T(430, 22, 'RECALL: LOOK DOWN THE FRAUD COLUMN', 'th', 's', 'amber')]
    g.append(_matrix(10, 56, 130, 84, hl={'TP', 'FP'}, small=True))
    g.append(_matrix(430, 56, 130, 84, hl={'TP', 'FN'}, small=True))
    g.append(box(10, 250, 400, 70, 'teal', [('15 ÷ (15 + 15) = 50%', 'tbig'), ('of flags are real fraud', 'ts')]))
    g.append(box(430, 250, 400, 70, 'amber', [('15 ÷ (15 + 5) = 75%', 'tbig'), ('of fraud was caught', 'ts')]))
    g.append(card(10, 340, 400, 180, 'teal', 'Favor precision when false alarms cost', ['Nurse alerts, frozen accounts, paid offers', '→ “Can I trust a flag?”']))
    g.append(card(430, 340, 400, 180, 'amber', 'Favor recall when misses cost', ['Fraud, cancer screening, outages', '→ “How much did we catch?”']))
    return svg(''.join(g))


def m6_trap():
    g = [T(10, 22, 'TWO MODELS ON THE SAME 1,000 TRANSACTIONS', 'th', 's', 'gray')]
    rows = [('Our fraud model', 98, 75, 'teal'), ('“Never flag anything”', 98, 0, 'red')]
    for i, (n, acc, rec, c) in enumerate(rows):
        y = 50 + i * 150
        g.append(T(10, y + 20, n, 'tb', 's', c))
        g.append(T(220, y + 20, 'accuracy', 'ts', 'e'))
        g.append(rect(230, y + 4, round(acc / 100 * 500, 1), 26, c, rx=2, fill=col(c)))
        g.append(T(240 + acc / 100 * 500, y + 22, f'{acc}%', 'tm', 's', c))
        g.append(T(220, y + 70, 'recall', 'ts', 'e'))
        g.append(rect(230, y + 54, max(2, round(rec / 100 * 500, 1)), 26, c, rx=2, fill=col(c)))
        g.append(T(240 + rec / 100 * 500, y + 72, f'{rec}%', 'tm', 's', c))
    g.append(banner('ACCURACY CANNOT TELL THEM APART', '98% of transactions are fine, so doing nothing scores 98%. On rare events, report precision and recall next to the base rate, and never accuracy alone.', 'red', y=360, h=110))
    return svg(''.join(g))


def m6_threshold():
    g = [T(10, 22, '10,000 TEST TRANSACTIONS · 248 FRAUDS · ROC-AUC 0.84 · FROM THE 1.6 NOTEBOOK', 'th', 's', 'gray')]
    xl = ['0.50', '0.30', '0.20', '0.10', '0.05']
    g.append(linechart(70, 50, 560, 300, xl, [('precision', [0.848, 0.696, 0.588, 0.354, 0.187], 'teal', False),
                                              ('recall', [0.226, 0.351, 0.46, 0.589, 0.677], 'amber', False),
                                              ('accuracy', [0.98, 0.98, 0.979, 0.963, 0.919], 'gray', True)],
                       ymin=0, ymax=1.0, yticks=[0, 0.25, 0.5, 0.75, 1.0], xlabel='threshold, lowered →', legend=False))
    for k, (nm, c, dsh) in enumerate([('precision', 'teal', False), ('recall', 'amber', False), ('accuracy', 'gray', True)]):
        y = 300 + k * 16
        g.append(line(90, y, 110, y, c, sw=2.4, dash=dsh))
        g.append(T(116, y + 4, nm, 'ts', 's', c))
    g.append(card(650, 50, 180, 300, 'purple', 'Same model', ['Lower threshold: more flags', '→ recall up', '→ precision down', 'Accuracy barely moves', 'Flags: 66 → 900'], cls='ts'))
    g.append(banner('PICK THE ROW FROM THE COST OF EACH MISTAKE', 'If a missed fraud costs $500 and a false alarm $5 of analyst time, a low threshold pays. If a false alarm freezes a customer’s card, it may not.', 'purple', y=400, h=120))
    return svg(''.join(g))


def m6_roc():
    return t_compare([
        dict(t='ROC-AUC', s='ranking quality, before any threshold', c='purple', items=[
            '→ Chance a random fraud scores above a random genuine transaction', '→ 0.5 = coin flip, 1.0 = perfect ranking',
            '✓ Compare models without picking a threshold', '⚠ Can look high on very rare events'], foot=('NOTEBOOK', 'Fraud model: 0.84')),
        dict(t='Precision-recall curve', s='focus on the rare class', c='teal', items=[
            '→ Precision against recall at every threshold', '✓ Honest when positives are rare', '✓ Shows the trade-off you will actually live with',
            '→ Summarize as PR-AUC'], foot=('USE WHEN', 'Fraud, rare disease, network anomalies'))],
        banner=('F1: ONE NUMBER FOR BOTH', 'F1 is the harmonic mean of precision and recall; it collapses if either one is low. Here: 2 × 0.50 × 0.75 ÷ 1.25 = 0.60.', 'gray'))


def m6_reg():
    g = [T(10, 22, 'FOUR PREDICTIONS · ERRORS (PREDICTED − ACTUAL)', 'th', 's', 'gray')]
    errs = [2, -1, 3, -10]
    g.append(line(330, 40, 330, 250, 'gray', sw=1.2))
    for i, e_ in enumerate(errs):
        y = 50 + i * 50
        g.append(T(10, y + 20, f'prediction {i + 1}', 'tr', 's'))
        w = abs(e_) * 21
        x = 330 if e_ > 0 else 330 - w
        c = 'red' if abs(e_) > 5 else 'amber'
        g.append(rect(x, y, w, 28, c, rx=2, fill=col(c)))
        g.append(T(x + w + 8 if e_ > 0 else x - 8, y + 19, f'{e_:+d}', 'tm', 's' if e_ > 0 else 'e', c))
    g.append(box(500, 40, 330, 96, 'teal', [('MAE = 4', 'tbig'), ('(2 + 1 + 3 + 10) ÷ 4', 'tm'), ('the average size of a miss', 'ts')]))
    g.append(box(500, 154, 330, 96, 'red', [('RMSE ≈ 5.3', 'tbig'), ('√((4 + 1 + 9 + 100) ÷ 4)', 'tm'), ('big misses count much more', 'ts')]))
    g.append(card(10, 280, 400, 240, 'teal', 'Use MAE when', ['All errors cost about the same per unit', 'You want a number people understand: “off by 4 on average”']))
    g.append(card(430, 280, 400, 240, 'red', 'Use RMSE when', ['One big miss is much worse than several small ones', 'Example: capacity planning, where a large under-forecast causes an outage', '→ R²: share of variance explained']))
    return svg(''.join(g))


def m6_choose():
    return t_matrix([('Costlier mistake', 'red'), ('Lead metric', 'purple'), ('Also watch', 'gray')], [
        ('Card fraud', ['Missed fraud', 'Recall at a fixed precision', 'False-alarm rate, analyst load']),
        ('Cancer screening', ['Missed cancer', 'Recall (sensitivity)', 'Follow-up test volume']),
        ('Sepsis alerts', ['Alert fatigue', 'Precision', 'Recall must stay above a floor']),
        ('Paid retention offers', ['Wasted offers', 'Precision on the top list', 'Uplift, not just churn']),
        ('Network load forecast', ['Large under-forecast', 'RMSE', 'MAE, worst-case error'])],
        first_w=190, banner=('A BUSINESS DECISION', 'Choosing the metric is choosing which mistake you can live with. Agree it with the business before training, and write it down.', 'purple'))


MODULES_B = [
    dict(id=4, name='Core ML Concepts', c='teal', slides=[
        S(kind='overview', svg=ov(['Splits'], 'How do you know a model will work on data it has never seen?', [
            ('04.1', 'Features', 'what the model sees', 'blue'), ('04.2', 'Three sets, three jobs', 'train, validate, test', 'teal'),
            ('04.3', 'Under, good, over', 'two ways to fail', 'amber'), ('04.4', 'Watching it overfit', 'real notebook numbers', 'teal'),
            ('04.5', 'Read the gap', '98% vs 71%', 'red'), ('04.6', 'Cross-validation', 'five folds, one estimate', 'purple'),
            ('04.7', 'Leakage', 'when validation lies', 'red'), ('04.8', 'Top 5 anti-patterns', 'what breaks in practice', 'red')], compact=True),
          bullets=['Explain why models are judged on <b>unseen data</b>', 'Use <b>training, validation and test</b> sets correctly', 'Tell <b>overfitting</b> from <b>underfitting</b>', 'Spot <b>leakage</b> before it ships'],
          notes="If learners remember one module from Phase 1, make it this one. Almost every 'worked in testing, failed in production' story is a split, an overfit or a leak."),
        S(title='Features: What the Model Actually Sees', svg=m4_features, acc='blue', bullets=['Every example becomes a <b>list of numbers</b>', '<b>Numbers</b> are scaled', '<b>Categories</b> are one-hot encoded', '<b>Ordered</b> categories keep their order'],
          notes="A model never sees a house. It sees four numbers. Everything it can learn has to be in those numbers, which is why feature choices matter so much. We return to building features in module 7."),
        S(title='Three Sets, Three Jobs', svg=m4_split, acc='teal', bullets=['<b>Train</b> to learn (70%)', '<b>Validate</b> to choose (15%)', '<b>Test</b> once to report (15%)', 'Split <b>once, before training</b>'],
          notes="Use the exam analogy and stick with it. Practice problems, mock exams, the final exam. If you keep retaking the final and adjusting your studying to it, the final score stops meaning anything."),
        S(title='Underfitting, Good Fit, Overfitting', svg=m4_fits, acc='amber', bullets=['<b>Underfit</b>: too simple, bad everywhere', '<b>Overfit</b>: memorizes noise', 'The <b>gap</b> tells them apart', 'Each has a <b>different fix</b>'],
          notes="Point at the right panel: the line goes through every training point, including the noise. It will do badly on the next point. The middle panel misses some points on purpose; that is what generalizing looks like."),
        S(title='Watching a Model Overfit', svg=m4_curve, acc='teal', bullets=['Training accuracy hits <b>100%</b>', 'Validation peaks at depth <b>4</b>', 'Past that: <b>memorizing</b>', 'Test once: <b>94.2%</b>'],
          notes="These are real numbers from the chapter 1.4 notebook. The tree reaches perfect training accuracy by depth 6 but validation never improves past depth 4. That flat-then-stuck validation line is the bias-variance trade-off made visible."),
        S(title='Read the Gap: 98% vs 71%', svg=m4_gap, acc='red', bullets=['High training score: <b>not underfitting</b>', '27-point gap: <b>overfitting</b>', 'Fix: <b>simpler model or more data</b>', 'Judge by <b>validation</b>, not training'],
          notes="This is the chapter's worked example. Walk the four steps, then flip to the opposite case in the banner. Learners should be able to diagnose any pair of training and validation numbers in ten seconds."),
        S(title='Cross-Validation: Five Folds, One Estimate', svg=m4_cv, acc='purple', bullets=['Rotate which slice <b>validates</b>', 'Get a score <b>and a spread</b>', 'Costs <b>k training runs</b>', 'Test set stays <b>outside</b>'],
          notes="With small datasets, one validation split is a coin toss. Five folds give five opinions. The fold scores on this slide are illustrative; the notebook for module 5 uses real five-fold scores."),
        S(title='Leakage: When Validation Lies', svg=m4_leak, acc='red', bullets=['Overfitting shows a <b>gap</b>', 'Leakage shows <b>no warning</b>', 'Split by <b>customer or time</b>', 'Distrust <b>too-good</b> numbers'],
          notes="A classic leak: a churn model that uses 'number of cancellation calls', recorded after the customer already decided to leave. Validation looks brilliant; production is useless. The model saw the answer."),
        S(kind='anti', title='Module 4 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Tuning on the test set', 'The test score is optimistic; production disappoints', 'Lock the test set; make every decision on validation or cross-validation'),
            ('Preparing data before splitting', 'Scaling and fill values leak test information; scores inflate', 'Split first; learn preparation steps from training data only'),
            ('Random splits on related records', 'The same customer or patient on both sides; validation too good', 'Split by entity, and by time for time-based data'),
            ('Celebrating training accuracy', 'A 99% model that memorized noise gets deployed', 'Report training and validation together; read the gap'),
            ('One lucky split on a small dataset', 'Model rankings flip with a different random seed', 'Use stratified k-fold and report the spread')]),
          bullets=['Judge on <b>unseen data</b>', 'Train, validate, <b>test once</b>', 'Read the <b>gap</b>', 'Hunt for <b>leaks</b>'],
          notes="The first three are about keeping evaluation honest. They are easy to get wrong and very expensive to discover late."),
    ]),
    dict(id=5, name='Classical ML Algorithms', c='amber', slides=[
        S(kind='overview', svg=ov(['Algorithms'], 'How do the classic algorithms think, and which one should you try first?', [
            ('05.1', 'Inductive bias', 'four shapes of boundary', 'amber'), ('05.2', 'Linear and logistic', 'a weighted sum', 'amber'),
            ('05.3', 'Trees and ensembles', 'questions, votes, boosting', 'green'), ('05.4', 'k-NN, SVM, Naive Bayes', 'the rest of the toolbox', 'purple'),
            ('05.5', 'Pick a first algorithm', 'a decision path', 'purple'), ('05.6', 'Five algorithms, one dataset', 'notebook results', 'amber'),
            ('05.7', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain how each algorithm <b>predicts</b>', 'Say which ones can <b>explain</b> themselves', 'Pick a sensible <b>first algorithm</b>', 'Compare algorithms <b>fairly</b>'],
          notes="Most business data lives in tables, and on tables these classic algorithms often beat deep learning. They are also cheaper and easier to defend. This module gives learners a mental model of each and a way to choose."),
        S(title='Inductive Bias: Four Shapes of Boundary', svg=m5_bias, acc='amber', bullets=['Every algorithm <b>assumes a shape</b>', 'Linear: a <b>straight line</b>', 'Trees: a <b>staircase</b>', 'k-NN and ensembles: <b>flexible</b>'],
          notes="Same blue and amber dots in every panel. What changes is the kind of boundary each algorithm is willing to draw. That built-in assumption is its inductive bias, and it explains most of each algorithm's strengths and weaknesses."),
        S(title='Linear and Logistic Regression', svg=m5_linear, acc='amber', bullets=['Weights × features, <b>added up</b>', 'Logistic squashes to a <b>probability</b>', 'Every weight is <b>readable</b>', 'Misses <b>curves and interactions</b>'],
          notes="The weights on this slide are illustrative. The point is that you can read them: more debt pushes risk up, more income pushes it down. That readability is why logistic regression is still the default for regulated credit decisions."),
        S(title='Trees and Ensembles', svg=m5_trees, acc='green', bullets=['A tree asks <b>yes/no questions</b>', 'A <b>forest</b> averages many trees', '<b>Boosting</b> fixes errors in sequence', 'Ensembles trade <b>accuracy</b> for <b>readability</b>'],
          notes="A single deep tree is the overfitting poster child from module 4. Random forests fix that by averaging; boosting by building trees that correct each other. Gradient boosting libraries are what most industry teams reach for first on tabular data."),
        S(title='k-NN, SVM and Naive Bayes', svg=m5_others, acc='purple', bullets=['<b>k-NN</b>: copy similar cases', '<b>SVM</b>: widest gap', '<b>Naive Bayes</b>: fast on text', 'Scale features for <b>distance</b> methods'],
          notes="These three round out the toolbox. k-NN is great for explaining by example. Naive Bayes remains a strong, cheap baseline for short text. SVMs shine on medium-sized problems."),
        S(title='Picking a First Algorithm', svg=m5_pick, acc='purple', bullets=['Explainability needed → <b>logistic</b>', 'Big, messy table → <b>boosting</b>', 'Look-alikes → <b>k-NN</b>', 'Otherwise → <b>baseline first</b>'],
          notes="This is a starting point, not a law. The last box is the most important habit: always train the simple baseline, and make every complex model beat it on the same folds."),
        S(title='Five Algorithms, One Dataset', svg=m5_results, acc='amber', bullets=['Logistic regression: <b>98.1%</b>', 'Ensembles: <b>96.3%</b>', 'Single tree: <b>91.6%</b>', 'Simple won <b>here</b>'],
          notes="Real numbers from the 1.5 notebook. Note the axis starts at 85% so the differences are visible; all five are good. The lesson is not 'logistic regression always wins', it is 'you only know after comparing'."),
        S(kind='anti', title='Module 5 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('No baseline', 'Weeks tuning a complex model that is no better than logistic regression', 'Train the simple model first and keep its score as the bar'),
            ('Unscaled features for distance models', 'k-NN and SVM quietly perform badly', 'Standardize inside a pipeline; trees do not need it'),
            ('Unlimited tree depth', '100% training accuracy, disappointing validation', 'Cap depth or use an ensemble'),
            ('Black box where reasons are required', 'Declined customers cannot be told why; regulators object', 'Interpretable models, or explanation tools with reviewed reason codes'),
            ('Comparing on different splits', 'The “winner” just got easier test data', 'Same folds, same metric, report the spread')]),
          bullets=['Each algorithm assumes a <b>shape</b>', 'Explainability → <b>simple models</b>', 'Big messy tables → <b>ensembles</b>', 'Always <b>compare</b>'],
          notes="The fourth anti-pattern matters most in regulated industries: an accurate model you cannot explain may simply not be usable."),
    ]),
    dict(id=6, name='Evaluation Metrics', c='purple', slides=[
        S(kind='overview', svg=ov(['Metrics'], 'How do you measure whether a model is any good — and which number should you trust?', [
            ('06.1', 'The confusion matrix', 'four kinds of outcome', 'purple'), ('06.2', 'Precision vs recall', 'two different questions', 'teal'),
            ('06.3', 'The accuracy trap', 'rare events', 'red'), ('06.4', 'The threshold is a dial', 'notebook numbers', 'purple'),
            ('06.5', 'ROC-AUC and PR curves', 'ranking quality', 'teal'), ('06.6', 'Metrics for numbers', 'MAE and RMSE', 'amber'),
            ('06.7', 'Choose your metric', 'a business decision', 'purple'), ('06.8', 'Top 5 anti-patterns', 'what breaks in practice', 'red')], compact=True),
          bullets=['Build a <b>confusion matrix</b> by hand', 'Explain the <b>accuracy trap</b>', 'Choose <b>precision or recall</b>', 'Set a <b>threshold</b> from costs'],
          notes="The metric you report decides which model ships. This module gives learners the vocabulary to argue about that decision with the business, not just with other data scientists."),
        S(title='The Confusion Matrix', svg=m6_matrix, acc='purple', bullets=['Four outcomes: <b>TP, FP, FN, TN</b>', 'Rows: what the <b>model</b> did', 'Columns: what was <b>true</b>', 'The <b>threshold</b> moves every count'],
          notes="Build this table on a whiteboard with the class before showing it. 1,000 transactions, 20 frauds, 30 flags, 15 of them real. Everything else in this module is a ratio of these four numbers."),
        S(title='Precision vs. Recall', svg=m6_pr, acc='teal', bullets=['<b>Precision</b>: can I trust a flag?', '<b>Recall</b>: how much did I catch?', 'Different <b>denominators</b>', 'Choose by the <b>costlier mistake</b>'],
          notes="The trick to remembering them: precision looks along the row of things you flagged, recall looks down the column of things that were really positive. Same top-left cell, different denominators."),
        S(title='The Accuracy Trap', svg=m6_trap, acc='red', bullets=['Both models: <b>98% accuracy</b>', 'Recall: <b>75%</b> vs <b>0%</b>', 'Rare events break <b>accuracy</b>', 'Always state the <b>base rate</b>'],
          notes="This slide wins arguments. A model that does nothing at all is 98% accurate on this data. If someone reports accuracy on a rare-event problem, ask for recall and the base rate."),
        S(title='The Threshold Is a Dial', svg=m6_threshold, acc='purple', bullets=['Lower threshold: <b>recall up</b>', '…and <b>precision down</b>', 'Accuracy hides the swing', 'Choose by <b>cost</b>'],
          notes="Real numbers from the 1.6 notebook. Turn the dial left to right: flags grow from 66 to 900, recall triples, precision collapses, accuracy barely changes until the end. Ask the room which threshold they would ship at $500 per missed fraud and $5 per alarm."),
        S(title='ROC-AUC and the Precision-Recall Curve', svg=m6_roc, acc='teal', bullets=['<b>ROC-AUC</b>: ranking quality', '<b>PR curve</b>: honest on rare classes', '<b>F1</b>: one number for both', 'Here: AUC <b>0.84</b>, F1 <b>0.60</b>'],
          notes="ROC-AUC is useful for comparing models before you choose a threshold. On very rare events it can look flattering, which is why the precision-recall curve is the better companion for fraud and rare disease."),
        S(title='Metrics for Numbers: MAE and RMSE', svg=m6_reg, acc='amber', bullets=['<b>MAE</b>: average miss = 4', '<b>RMSE</b> squares first ≈ 5.3', 'One big miss <b>pulls RMSE up</b>', 'Pick by the cost of <b>big errors</b>'],
          notes="Four predictions, one of them badly wrong. MAE says 'off by 4 on average'. RMSE says 5.3 because squaring makes the big miss dominate. Use RMSE when big misses are disproportionately expensive."),
        S(title='Choose Your Metric', svg=m6_choose, acc='purple', bullets=['Start from the <b>costlier mistake</b>', 'Name a <b>lead metric</b>', 'Guard with a <b>second metric</b>', 'Agree it <b>before training</b>'],
          notes="Run this as a discussion. For each row, ask what goes wrong in the real world if the model errs each way. The lead metric falls out of that conversation."),
        S(kind='anti', title='Module 6 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Accuracy on imbalanced data', '“98% accurate” models that miss most fraud', 'Report precision, recall and the base rate together'),
            ('Default 0.5 threshold', 'A fraud model that catches a fifth of fraud', 'Set the threshold from mistake costs on validation data'),
            ('Different test sets per model', 'The winner simply had easier data', 'Same held-out set or folds for every candidate'),
            ('One metric for every stakeholder', 'Ops drowns in alerts while the dashboard looks green', 'A lead metric plus guardrail metrics, agreed upfront'),
            ('Offline metrics only', 'Great test scores, no business impact', 'Track the business outcome after launch, too')]),
          bullets=['Start from the <b>confusion matrix</b>', 'Accuracy <b>misleads</b> on rare events', 'The threshold is a <b>business choice</b>', 'Agree metrics <b>upfront</b>'],
          notes="The last one connects to later phases: the real test of a model is the business outcome after it ships, not the number in the notebook."),
    ]),
]

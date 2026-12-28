"""Phase 2 deck — M00 intro, M01 neurons, M02 backprop, M03 CNNs, M04 sequence models."""
import math
from p_common import *


def TITLE_VIZ():
    g = []
    layers = [(140, [90, 190, 290], 'blue', 'inputs'), (380, [60, 140, 220, 300], 'amber', 'hidden'), (620, [120, 240], 'amber', 'hidden'), (790, [180], 'purple', 'output')]
    for (x1, ys1, c1, _), (x2, ys2, c2, _) in zip(layers, layers[1:]):
        for y1 in ys1:
            for y2 in ys2:
                g.append(line(x1 + 26, y1, x2 - 26, y2, 'gray', sw=1, op=0.45))
    g.append(arrow(166, 90, 354, 60, 'teal'))
    g.append(arrow(406, 140, 594, 120, 'teal'))
    g.append(arrow(646, 240, 764, 180, 'teal'))
    for x, ys, c, t in layers:
        for y in ys:
            g.append(circ(x, y, 24, c))
        g.append(T(x, 352, t, 'th', 'm', c))
    return svg(''.join(g), '0 0 840 380')


def m0_map():
    mods = [('M01', 'Neural Networks 101', 'one neuron to a hidden layer', 'amber'), ('M02', 'Backpropagation', 'how networks learn', 'teal'),
            ('M03', 'CNNs', 'filters, pooling, residuals', 'amber'), ('M04', 'Sequence Models', 'RNN, LSTM, GRU', 'teal'),
            ('M05', 'The Transformer', 'attention, heads, blocks', 'purple'), ('M06', 'Transfer Learning', 'pretrain, then adapt', 'teal'),
            ('M07', 'Frameworks', 'PyTorch, TensorFlow, JAX', 'gray'), ('M08', 'Hardware & Cost', 'GPUs, TPUs, economics', 'gray'),
            ('M09', 'Wrap-up', 'recap and a mini project', 'amber'), ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=4, cls='ts')


def m0_legend():
    g = [T(10, 22, 'COLOR = WHAT A BOX IS', 'th', 's', 'gray')]
    rows = [('blue', 'Data', 'inputs, images, tokens'), ('teal', 'Training', 'gradients, optimizers, adaptation'),
            ('amber', 'Layers / model', 'neurons, filters, blocks'), ('purple', 'Attention / risk', 'attention, losses, failure modes'),
            ('gray', 'Tools / hardware', 'frameworks, chips, cost')]
    for i, (c, a, b) in enumerate(rows):
        y = 36 + i * 64
        g.append(box(10, y, 150, 50, c, [(a.split(' / ')[0], 'tb')]))
        g.append(T(176, y + 22, a, 'tb'))
        g.append(T(176, y + 40, b, 'ts'))
    g.append(T(450, 22, 'SHAPES & LINES', 'th', 's', 'gray'))
    g.append(arrow(450, 61, 540, 61, 'teal'))
    g.append(T(560, 58, 'Forward flow', 'tb'))
    g.append(T(560, 76, 'data moves this way', 'ts'))
    g.append(arrow(450, 125, 540, 125, 'purple', dash=True))
    g.append(T(560, 122, 'Backward / feedback', 'tb'))
    g.append(T(560, 140, 'gradients, skips, loops', 'ts'))
    g.append(circ(495, 189, 20, 'amber'))
    g.append(T(560, 186, 'Neuron', 'tb'))
    g.append(T(560, 204, 'one weighted sum + activation', 'ts'))
    g.append(rect(10, 372, 820, 150, 'gray', fill='#ffffff'))
    g.append(T(26, 398, 'STATUS MARKS', 'th', 's', 'gray'))
    for i, (m, c, t) in enumerate([('✓', 'green', 'works / recommended'), ('✗', 'red', 'fails / anti-pattern'), ('⚠', 'amber', 'caveat'), ('→', 'teal', 'action')]):
        g.append(T(26 + i * 200, 446, m, 'tbig', 's', c))
        g.append(T(52 + i * 200, 445, t, 't'))
    g.append(T(26, 494, 'Numbers come from the Phase 2 notebooks unless marked “illustrative”.', 'tr'))
    return svg(''.join(g))


# ------------------------------------------------------------------ M01 neurons
def m1_neuron():
    g = [T(10, 22, 'ONE NEURON = WEIGHTED SUM + BIAS → ACTIVATION', 'th', 's', 'amber')]
    ins = [('income', '0.6', '0.8'), ('debt ratio', '0.3', '−1.0'), ('years', '0.5', '0.4')]
    for i, (n, v, w) in enumerate(ins):
        y = 60 + i * 100
        g.append(box(10, y, 150, 60, 'blue', [(n, 'tb'), (f'x = {v}', 'tm')]))
        g.append(arrow(160, y + 30, 330, 190, 'amber'))
        g.append(lab(245, y + 30 + (190 - y - 30) * 0.5 - 10, f'w = {w}', 'amber'))
    g.append(circ(380, 190, 50, 'amber'))
    g.append(T(380, 186, 'Σ + b', 'tb', 'm', 'amber'))
    g.append(T(380, 206, 'b = 0.1', 'tmx', 'm', 'amber'))
    g.append(arrow(430, 190, 500, 190, 'amber'))
    g.append(box(500, 155, 140, 70, 'purple', [('ReLU', 'tb'), ('max(0, z)', 'tm')]))
    g.append(arrow(640, 190, 700, 190, 'purple'))
    g.append(box(700, 155, 130, 70, 'green', [('0.48', 'tbig'), ('output', 'ts')]))
    g.append(banner('THE WHOLE IDEA IN ONE LINE', '0.8 × 0.6 − 1.0 × 0.3 + 0.4 × 0.5 + 0.1 = 0.48, and ReLU keeps it because it is positive. Every network is millions of these, with weights learned from data.', 'amber', y=380, h=120))
    return svg(''.join(g))


def m1_xor():
    g = [T(10, 22, 'XOR: OUTPUT 1 WHEN INPUTS DIFFER', 'th', 's', 'gray')]
    def panel(x, title, c, lines_):
        out = [rect(x, 40, 380, 330, c, fill='#ffffff'), T(x + 190, 64, title, 'tb', 'm', c)]
        X = lambda v: x + 80 + v * 220
        Y = lambda v: 330 - v * 220
        for (a, b, k) in [(0, 0, 0), (1, 1, 0), (0, 1, 1), (1, 0, 1)]:
            cc = 'blue' if k else 'amber'
            out.append(circ(X(a), Y(b), 14, cc, fill=col(cc)))
            out.append(T(X(a), Y(b) + 5, str(k), 'tb', 'm', '#ffffff'))
        for (a1, b1, a2, b2, cc, dash) in lines_:
            out.append(line(round(X(a1), 1), round(Y(b1), 1), round(X(a2), 1), round(Y(b2), 1), cc, sw=2.4, dash=dash))
        return ''.join(out)
    g.append(panel(10, 'One perceptron: one straight line', 'red', [(-0.25, 0.6, 1.25, 0.2, 'red', False), (-0.2, 0.25, 1.2, 1.05, 'red', True)]))
    g.append(panel(450, 'One hidden layer: two lines combined', 'green', [(-0.1, 0.6, 0.6, -0.1, 'green', False), (0.4, 1.1, 1.1, 0.4, 'green', False)]))
    g.append(T(200, 396, '✗ any line leaves a point on the wrong side', 'tr', 'm', 'red'))
    g.append(T(640, 396, '✓ the band between two lines holds the 1s', 'tr', 'm', 'green'))
    g.append(banner('FROM THE 2.1 NOTEBOOK', 'Perceptron on XOR: 50%. One hidden layer of 8 ReLU neurons: 100%. The same network with the ReLU removed: 50% again.', 'amber', y=420, h=90))
    return svg(''.join(g))


def m1_acts():
    g = []
    def plot(x, title, fn, c, note, base=220):
        out = [rect(x, 20, 260, 250, c, fill='#ffffff'), T(x + 130, 44, title, 'tb', 'm', c)]
        X = lambda t: x + 20 + (t + 4) / 8 * 220
        Y = lambda v: base - v * 80
        out.append(line(x + 20, Y(0), x + 240, Y(0), 'gray', sw=1))
        out.append(line(X(0), 60, X(0), 255, 'gray', sw=1))
        pts = ' '.join(f'{X(t / 10):.1f},{Y(fn(t / 10)):.1f}' for t in range(-40, 41))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col(c)}" stroke-width="2.6"/>')
        p, _ = para(x + 14, 280, note, 232, 'ts')
        out.append(p)
        return ''.join(out)
    g.append(plot(10, 'Sigmoid', lambda z: 1 / (1 + math.exp(-z)), 'purple', 'Squashes to 0…1. Flat at both ends, so gradients vanish in deep stacks.'))
    g.append(plot(290, 'Tanh', math.tanh, 'teal', 'Squashes to −1…1, centered on zero. Still flat at the ends.', base=165))
    g.append(plot(570, 'ReLU', lambda z: max(0, z) / 2, 'amber', 'Zero for negatives, straight line for positives. The default for hidden layers.'))
    g.append(banner('NO BEND, NO POWER', 'Without a nonlinear activation, any stack of layers collapses into one straight-line model. The bend is what lets depth build curved boundaries.', 'amber', y=380, h=110))
    return svg(''.join(g))


def m1_forward():
    return t_matrix([('Calculation', 'gray'), ('Result', 'amber')], [
        ('Hidden 1 sum', ['0.8×0.6 − 1.0×0.3 + 0.4×0.5 + 0.1', '0.48']),
        ('Hidden 1 → ReLU', ['max(0, 0.48)', '✓ 0.48']),
        ('Hidden 2 sum', ['−0.5×0.6 + 1.2×0.3 − 0.3×0.5', '−0.09']),
        ('Hidden 2 → ReLU', ['max(0, −0.09)', '0: this neuron stays silent']),
        ('Output sum', ['1.5×0.48 − 2.0×0 − 0.2', '0.52']),
        ('Probability', ['sigmoid(0.52)', '✓ 0.63 chance of repaying'])], first_w=200,
        banner=('WEIGHTS ARE LEARNED, NOT CHOSEN', 'These weights are made up for the example. Training adjusts every one of them so predictions match reality: that is module 2.', 'teal'))


def m1_results():
    g = [T(10, 22, 'FROM THE 2.1 NOTEBOOK', 'th', 's', 'gray'), T(10, 58, 'XOR (4 points)', 'tb')]
    sv, y = bars(10, 70, 260, 400, [('single perceptron', 50, 'red', '50%'), ('MLP, 8 hidden ReLU', 100, 'green', '100%'), ('same MLP, no ReLU', 50, 'red', '50%')], 100)
    g.append(sv)
    g.append(T(10, y + 22, 'Two moons, unseen points', 'tb'))
    sv, y = bars(10, y + 34, 260, 400, [('logistic regression', 84.0, 'gray', '84.0%'), ('MLP 2 → 16 → 16 → 1', 96.3, 'amber', '96.3%')], 100)
    g.append(sv)
    g.append(banner('WHAT IT SHOWS', 'Depth only helps with a nonlinearity. On curved data, even a tiny network clearly beats a straight-line model.', 'amber', y=400, h=100))
    return svg(''.join(g))


# ------------------------------------------------------------------ M02 backprop
def m2_loop():
    return t_flow([
        ('1 · Forward', 'predictions', 'amber'), ('2 · Loss', 'how wrong?', 'purple'), ('3 · Backward', 'gradient per weight', 'teal'),
        ('4 · Update', 'optimizer step', 'teal')],
        details=[['A batch flows through every layer', 'Same as module 1'], ['Cross-entropy for classes', 'Squared error for numbers'],
                 ['Chain rule, last layer first', 'Each layer reuses the next one’s work'], ['w ← w − learning rate × gradient', 'Momentum or Adam make it smarter']],
        banner=('REPEAT MILLIONS OF TIMES', 'One pass over all the training data is an epoch. Watch both training and validation loss as you go (Phase 1, module 4).', 'teal'))


def m2_chain():
    return t_code([
        'x = 2, y = 1, w = 0.5, b = 0',
        '',
        'z    = w*x + b            = 1.0',
        'p    = sigmoid(z)         = 0.7311',
        'loss = (p - y)^2          = 0.0723',
        '',
        'dL/dp = 2*(p - y)         = -0.5378',
        'dp/dz = p*(1 - p)         = 0.1966',
        'dz/dw = x                 = 2',
        '',
        ('dL/dw = -0.5378*0.1966*2 = -0.2115', 'teal'),
        '',
        'w_new = 0.5 - 0.5*(-0.2115) = 0.6058',
        ('new loss                  = 0.0526', 'green')],
        [(1, 1, 'One example', 'A single neuron, one input, label 1.', 'blue'),
         (3, 5, 'Forward pass', 'Predict, then score the error.', 'amber'),
         (7, 9, 'Three local slopes', 'Each step of the chain, measured on its own.', 'teal'),
         (11, 11, 'Chain rule', 'Multiply them: that is backpropagation. PyTorch gets −0.2115 too.', 'teal'),
         (13, 14, 'One update', 'Learning rate 0.5. The loss falls by about a quarter.', 'green')], fname='one_gradient_step.txt', code_w=470)


def m2_opts():
    g = [T(10, 22, 'SAME NETWORK, SAME DATA · TRAINING LOSS · FROM THE 2.2 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 58, 'after 50 steps', 'tb'))
    sv, y = bars(10, 70, 200, 440, [('SGD', 0.617, 'gray', '0.617'), ('SGD + momentum', 0.306, 'teal', '0.306'), ('Adam', 0.178, 'amber', '0.178')], 0.7)
    g.append(sv)
    g.append(T(10, y + 20, 'after 300 steps', 'tb'))
    sv, y = bars(10, y + 32, 200, 440, [('SGD', 0.306, 'gray', '0.306'), ('SGD + momentum', 0.153, 'teal', '0.153'), ('Adam', 0.146, 'amber', '0.146')], 0.7)
    g.append(sv)
    g.append(card(10, 400, 260, 120, 'gray', 'SGD', 'Straight downhill. Simple, slow in flat regions.', cls='ts'))
    g.append(card(290, 400, 260, 120, 'teal', 'Momentum', 'A rolling ball: speeds up on consistent slopes.', cls='ts'))
    g.append(card(570, 400, 260, 120, 'amber', 'Adam', 'A step size per weight. The usual default.', cls='ts'))
    return svg(''.join(g))


def m2_vanish():
    g = [T(10, 22, '10-LAYER NETWORK · SIZE OF THE GRADIENT REACHING EACH END · 2.2 NOTEBOOK', 'th', 's', 'gray')]
    rows = [('Sigmoid', '9.6 × 10⁻¹⁰', '0.24', 'red', '≈ 250 million× smaller at the first layer'), ('ReLU', '2.2 × 10⁻⁵', '0.072', 'green', '≈ 3,000× smaller: far healthier')]
    for i, (n, first, last, c, note) in enumerate(rows):
        y = 50 + i * 130
        g.append(box(10, y, 140, 100, c, [(n, 'tb')]))
        g.append(box(170, y, 220, 100, 'gray', [('first layer', 'ts'), (first, 'tbig')], fill='#ffffff'))
        g.append(arrow(390, y + 50, 450, y + 50, 'purple', dash=True))
        g.append(box(450, y, 220, 100, 'gray', [('last layer', 'ts'), (last, 'tbig')], fill='#ffffff'))
        p, _ = para(686, y + 30, note, 144, 'ts', c)
        g.append(p)
    g.append(T(420, 40, '← gradient travels backwards', 'tmx', 'm', 'purple'))
    g.append(card(10, 330, 400, 190, 'red', 'Vanishing / exploding', ['Many factors multiplied: below 1 they shrink, above 1 they explode', '✗ Early layers stop learning, or training diverges']))
    g.append(card(430, 330, 400, 190, 'green', 'Fixes', ['✓ ReLU-family activations', '✓ Good initialization, normalization', '✓ Residual connections; gradient clipping']))
    return svg(''.join(g))


def m2_curves():
    g = []
    def panel(x, title, c, vals, verdict):
        out = [rect(x, 20, 260, 280, c, fill='#ffffff'), T(x + 130, 44, title, 'tb', 'm', c)]
        X = lambda i: x + 24 + i * 212 / (len(vals) - 1)
        Y = lambda v: 270 - v * 190
        out.append(line(x + 24, 270, x + 240, 270, 'gray', sw=1))
        out.append(line(x + 24, 70, x + 24, 270, 'gray', sw=1))
        pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vals))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col(c)}" stroke-width="2.4"/>')
        out.append(T(x + 130, 322, verdict, 'ts', 'm', c))
        return ''.join(out)
    g.append(panel(10, 'Too high', 'red', [0.8, 0.5, 0.9, 0.4, 1.0, 0.6, 0.95, 0.7, 1.0, 0.85], 'jumpy, or NaN → divide by 10'))
    g.append(panel(290, 'Too low', 'amber', [0.8, 0.78, 0.76, 0.74, 0.72, 0.7, 0.68, 0.66, 0.64, 0.62], 'crawls → raise it'))
    g.append(panel(570, 'About right', 'green', [0.8, 0.5, 0.33, 0.24, 0.19, 0.16, 0.14, 0.13, 0.12, 0.12], 'falls fast, then settles'))
    g.append(banner('READ THE LOSS CURVE FIRST', 'Most training problems show up in the shape of the loss curve before anywhere else. Curves on this slide are illustrative.', 'teal', y=360, h=100))
    return svg(''.join(g))


# ------------------------------------------------------------------ M03 CNNs
def m3_why():
    return t_compare([
        dict(t='Fully connected (MLP)', s='every pixel, its own weight', c='red', items=['→ 224×224 color image ≈ 150,000 numbers', '→ 1,000 hidden neurons', '✗ ≈ 150 million weights in layer 1', '✗ A shifted cat looks like a different image'],
             foot=('FIRST LAYER', '≈ 150,000,000 weights')),
        dict(t='Convolutional (CNN)', s='small filters, reused everywhere', c='green', items=['→ 64 filters of 3×3×3', '✓ The same filter scans every position', '✓ Learns a pattern once, finds it anywhere', '✓ Size does not depend on the image'],
             foot=('FIRST LAYER', '1,792 weights and biases'))],
        banner=('PARAMETER SHARING', 'Images have local structure: neighboring pixels belong together, and a pattern means the same thing wherever it appears. CNNs build that assumption in.', 'amber'))


def m3_filter():
    g = [T(10, 22, 'A VERTICAL-EDGE FILTER ON A 5 × 5 IMAGE', 'th', 's', 'gray')]
    img = [[0, 0, 1, 1, 1]] * 5
    for r in range(5):
        for c in range(5):
            on = 1 <= c <= 3 and r <= 2
            g.append(box(20 + c * 52, 50 + r * 52, 48, 48, 'amber' if on else 'gray', [(str(img[r][c]), 'tb')], fill=None if on else ('#ffffff' if img[r][c] == 0 else '#e2e8f0')))
    g.append(T(150, 330, 'image patch (highlighted)', 'ts', 'm'))
    filt = [[-1, 0, 1]] * 3
    for r in range(3):
        for c in range(3):
            g.append(box(330 + c * 52, 102 + r * 52, 48, 48, 'purple', [(f'{filt[r][c]:+d}' if filt[r][c] else '0', 'tb')]))
    g.append(T(408, 280, 'filter (learned)', 'ts', 'm'))
    g.append(arrow(500, 180, 570, 180, 'amber'))
    g.append(box(570, 130, 120, 100, 'green', [('3', 'tbig'), ('strong edge', 'ts')]))
    p, _ = para(570, 250, 'Each row: −1×0 + 0×1 + 1×1 = 1. Three rows: 3. On a flat patch the same filter gives 0.', 260, 'ts')
    g.append(p)
    g.append(banner('ONE NUMBER = ONE PIXEL OF THE FEATURE MAP', 'Slide the filter one step and repeat across the whole image. Each layer learns dozens of filters: edges at every angle, corners, textures.', 'amber', y=380, h=110))
    return svg(''.join(g))


def m3_hier():
    return t_flow([
        ('Pixels', 'raw grid', 'blue'), ('Edges', 'layer 1 filters', 'amber'), ('Textures', 'layer 2', 'amber'), ('Parts', 'layer 3', 'amber'), ('Objects', 'final layers', 'purple')],
        details=[['Brightness values', '3 grids for color'], ['Lines at every angle', 'Corners'], ['Combinations of edges', 'Stripes, dots'], ['Eyes, wheels, letters', 'Loops and strokes'], ['“cat”, “tumor”, “digit 8”', 'A classifier on top']],
        banner=('POOLING BETWEEN LAYERS', 'Keeping the max of each 2×2 block halves the map, saves computation and tolerates small shifts. Each layer then sees a wider area of the original image.', 'amber'))


def m3_resnet():
    g = [T(10, 22, 'A RESIDUAL BLOCK (RESNET, 2015)', 'th', 's', 'amber')]
    g.append(box(40, 200, 140, 70, 'blue', [('input x', 'tb')]))
    g.append(arrow(180, 235, 250, 235, 'amber'))
    g.append(box(250, 200, 150, 70, 'amber', [('conv + ReLU', 'tb')]))
    g.append(arrow(400, 235, 450, 235, 'amber'))
    g.append(box(450, 200, 150, 70, 'amber', [('conv', 'tb')]))
    g.append(arrow(600, 235, 650, 235, 'amber'))
    g.append(circ(680, 235, 30, 'purple'))
    g.append(T(680, 242, '+', 'tbig', 'm', 'purple'))
    g.append(arrow(710, 235, 790, 235, 'purple'))
    g.append(poly([(110, 200), (110, 130), (680, 130), (680, 205)], 'purple', dash=True))
    g.append(lab(395, 130, 'skip: add the input back', 'purple'))
    g.append(T(780, 260, 'out', 'tb', 'e'))
    g.append(card(10, 320, 400, 200, 'green', 'Why it works', ['Gradients flow straight back along the skip', '✓ 100+ layer networks became trainable', '→ Each block only learns a correction']))
    g.append(card(430, 320, 400, 200, 'purple', 'Where you will see it again', ['Every Transformer block (module 5) wraps attention and its feed-forward network in the same skip', '→ One of deep learning’s most reused ideas']))
    return svg(''.join(g))


def m3_results():
    g = [T(10, 22, '1,797 HANDWRITTEN DIGITS (8 × 8) · FROM THE 2.3 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 58, 'Test accuracy', 'tb'))
    sv, y = bars(10, 70, 200, 440, [('MLP (9,610 weights)', 97.8, 'gray', '97.8%'), ('CNN (6,090 weights)', 98.5, 'amber', '98.5%')], 100)
    g.append(sv)
    g.append(T(10, y + 20, 'Accuracy after shifting every image 1 pixel', 'tb'))
    sv, y = bars(10, y + 32, 200, 440, [('MLP', 49.6, 'red', '49.6%'), ('CNN', 63.3, 'green', '63.3%')], 100)
    g.append(sv)
    g.append(banner('SHARED FILTERS PAY OFF', 'Slightly better with fewer weights, and much more tolerant of a small shift. The CNN’s first-layer filters turn out to be little edge and stroke detectors, learned, not designed.', 'amber', y=380, h=110))
    return svg(''.join(g))


# ------------------------------------------------------------------ M04 sequences
def m4_unroll():
    g = [T(10, 22, 'ONE UPDATE RULE, REUSED AT EVERY STEP', 'th', 's', 'teal')]
    words = ['“card”', '“used”', '“abroad”', '“3 a.m.”']
    for i, w in enumerate(words):
        x = 30 + i * 180
        g.append(box(x, 250, 130, 56, 'blue', [(w, 'tb')]))
        g.append(arrow(x + 65, 250, x + 65, 186, 'blue'))
        g.append(box(x, 120, 130, 66, 'amber', [(f'h{i + 1}', 'tb'), ('memory so far', 'ts')]))
        if i:
            g.append(arrow(x - 50, 153, x, 153, 'teal'))
    g.append(arrow(700, 153, 740, 153, 'purple'))
    g.append(box(740, 118, 90, 70, 'purple', [('P(fraud)', 'tb')]))
    g.append(poly([(670, 200), (670, 225), (95, 225), (95, 190)], 'red', dash=True))
    g.append(lab(380, 225, 'training signal travels back through every step, shrinking', 'red'))
    g.append(banner('THE HIDDEN STATE IS WORKING MEMORY', 'After the last word it summarizes the whole sequence. Training it means backpropagating through every step: a 100-step sequence acts like a 100-layer network.', 'teal', y=380, h=110))
    return svg(''.join(g))


def m4_forget():
    g = [T(10, 22, 'HOW MUCH THE FIRST INPUT STILL MOVES THE FINAL STATE · 2.4 NOTEBOOK', 'th', 's', 'gray')]
    xl = ['5', '20', '50', '100']
    g.append(linechart(80, 50, 520, 300, xl, [('plain RNN', [-1.5, -4.9, -11.1, -20.5], 'red', False), ('LSTM', [-1.1, -1.5, -1.7, -2.0], 'green', False)],
                       ymin=-22, ymax=0, yticks=[0, -5, -10, -15, -20], ylabel='influence, powers of ten (log scale)', xlabel='sequence length →', legend=False))
    for k, (n, c) in enumerate([('plain RNN', 'red'), ('LSTM', 'green')]):
        g.append(line(100, 296 + k * 20, 124, 296 + k * 20, c, sw=2.4))
        g.append(T(132, 300 + k * 20, n, 'tmx', 's', c))
    g.append(card(620, 50, 210, 300, 'purple', 'Read it', ['RNN: 10⁻² → 10⁻²¹ over 100 steps', 'LSTM: stays near 10⁻²', '→ Training cannot learn what it cannot feel'], cls='ts'))
    g.append(banner('VANISHING GRADIENTS, STRETCHED ACROSS TIME', 'Each step multiplies the signal by a factor below one. The LSTM’s cell state is updated by adding, so the signal survives.', 'red', y=400, h=100))
    return svg(''.join(g))


def m4_lstm():
    g = [T(10, 22, 'AN LSTM CELL: A PROTECTED MEMORY LANE WITH THREE GATES', 'th', 's', 'teal')]
    g.append(rect(10, 60, 820, 60, 'teal', fill=C['teal'][1]))
    g.append(T(30, 96, 'cell state c (memory lane): updated by adding', 'tb', 's', 'teal'))
    g.append(arrow(600, 90, 820, 90, 'teal'))
    gates = [('Forget gate', 'what old memory to drop', 'red', 120), ('Input gate', 'what new memory to write', 'green', 360), ('Output gate', 'what to reveal now', 'purple', 600)]
    for t, s, c, x in gates:
        g.append(box(x, 180, 200, 70, c, [(t, 'tb'), (s, 'ts')]))
        g.append(arrow(x + 100, 180, x + 100, 124, c))
    g.append(box(300, 300, 240, 60, 'blue', [('input xₜ + previous hₜ₋₁', 'tb')]))
    for x in (220, 460, 700):
        g.append(line(420, 300, x, 252, 'blue', sw=1.2))
    g.append(card(10, 390, 400, 130, 'teal', 'LSTM', 'Three gates and a cell state. The long-time default for sequences.', cls='ts'))
    g.append(card(430, 390, 400, 130, 'teal', 'GRU', 'Two gates, no separate cell state. Simpler, often about as good.', cls='ts'))
    return svg(''.join(g))


def m4_vs():
    return t_compare([
        dict(t='RNN / LSTM / GRU', s='step by step', c='teal', items=['→ Processes step 50 after step 49', '✗ Limited parallelism in training', '✗ Distant info passes through every step', '✓ Small, streaming, on-device models'], foot=('STILL GOOD FOR', 'Sensor streams, small edge devices')),
        dict(t='Transformer', s='all positions at once', c='purple', items=['✓ Every position sees every other directly', '✓ Trains in parallel on GPUs', '✗ Cost grows with the square of length', '→ Module 5'], foot=('DEFAULT FOR', 'Language, and increasingly everything'))],
        banner=('WHY THE FIELD MOVED ON', 'Gates fixed forgetting well enough for twenty years. Parallel training at scale is what made the Transformer win.', 'purple'))


MODULES_A = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 2 opens the black box. By the end, learners can explain what happens inside a neural network, how it learns, why the Transformer won, how pretrained models are reused, and what all of it costs to run."),
        S(title='Phase 2 Map: 9 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump to any module'],
          notes="The order follows the chapters: the neuron, how it learns, two classic architectures, the Transformer, then reuse, tools and hardware."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', '<b>Solid</b> arrows: forward flow', '<b>Dashed</b>: gradients, skips, loops', 'Numbers come from the <b>notebooks</b>'],
          notes="Same visual language as Phase 1, with colors tuned to deep learning: amber for layers and models, teal for anything to do with training."),
    ]),
    dict(id=1, name='Neural Networks 101', c='amber', slides=[
        S(kind='overview', svg=ov(['Neurons'], 'What does a neural network actually compute, and why does it need hidden layers?', [
            ('01.1', 'One neuron', 'weigh, add, decide', 'amber'), ('01.2', 'Why XOR breaks it', 'and how a hidden layer fixes it', 'red'),
            ('01.3', 'Activations', 'sigmoid, tanh, ReLU', 'purple'), ('01.4', 'A forward pass by hand', 'three inputs to one probability', 'amber'),
            ('01.5', 'Notebook results', 'XOR and two moons', 'teal'), ('01.6', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain one <b>neuron</b>', 'Say why one neuron fails <b>XOR</b>', 'Trace a <b>forward pass</b>', 'Explain why <b>activations</b> matter'],
          notes="Everything else in the course is built from the unit on the next slide. Spend the time here."),
        S(title='One Neuron: Weigh, Add, Decide', svg=m1_neuron, acc='amber', bullets=['Inputs × <b>weights</b>', 'Plus a <b>bias</b>', 'Through an <b>activation</b>', 'Weights are <b>learned</b>'],
          notes="Walk through the arithmetic aloud. The neuron is a weighted vote: income pushes up, debt pushes down, tenure pushes up a little. ReLU lets the result through because it is positive."),
        S(title='Why One Neuron Cannot Do XOR', svg=m1_xor, acc='red', bullets=['XOR’s classes sit on <b>diagonals</b>', 'One neuron = <b>one line</b>', 'A hidden layer = <b>several lines</b>', 'Notebook: <b>50% → 100%</b>'],
          notes="This was the result that helped trigger the first AI winter: Minsky and Papert showed single-layer perceptrons cannot learn XOR. Hidden layers, and a way to train them, were the answer."),
        S(title='Activation Functions', svg=m1_acts, acc='purple', bullets=['<b>Sigmoid</b>: 0 to 1', '<b>Tanh</b>: −1 to 1', '<b>ReLU</b>: the default', 'No bend = <b>no power</b>'],
          notes="The flat ends of sigmoid and tanh are why their gradients vanish in deep networks (module 2). ReLU's straight positive side keeps gradients alive."),
        S(title='A Forward Pass by Hand', svg=m1_forward, acc='amber', bullets=['Two hidden neurons', 'One stays <b>silent</b> (ReLU = 0)', 'Output sum <b>0.52</b>', 'Probability <b>0.63</b>'],
          notes="This is the chapter's worked example. Ask learners to recompute one row. Hidden neuron 2 outputs zero for this customer, which is normal: different neurons respond to different patterns."),
        S(title='Notebook Results: XOR and Two Moons', svg=m1_results, acc='teal', bullets=['Perceptron on XOR: <b>50%</b>', 'Hidden layer: <b>100%</b>', 'Remove ReLU: <b>50%</b> again', 'Moons: <b>84.0% → 96.3%</b>'],
          notes="Real numbers from the 2.1 notebook. The no-ReLU result is the one to dwell on: same network size, no nonlinearity, no improvement."),
        S(kind='anti', title='Module 1 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('No activation between layers', 'A “deep” model that performs like logistic regression', 'A nonlinearity such as ReLU after every hidden layer'),
            ('Unscaled inputs', 'Slow, unstable or stuck training', 'Standardize features before training'),
            ('Networks first on small tables', 'A costly model no better than gradient boosting', 'Benchmark against classical baselines (Phase 1)'),
            ('Wider instead of deeper', 'Huge layers that learn slowly and overfit', 'Prefer more, narrower layers; validate'),
            ('Reading weights as explanations', 'Wrong stories about why the model decided', 'Use proper explanation tools and tests')]),
          bullets=['A neuron is a <b>weighted sum</b>', 'Hidden layers need <b>nonlinearity</b>', 'Depth beats width', 'Always beat a <b>baseline</b>'],
          notes="The third anti-pattern is the most expensive in industry: deep learning on small tabular data rarely beats gradient boosting."),
    ]),
    dict(id=2, name='Backpropagation', c='teal', slides=[
        S(kind='overview', svg=ov(['Backprop'], 'How does a network learn its weights from its mistakes?', [
            ('02.1', 'The training loop', 'forward, loss, backward, update', 'teal'), ('02.2', 'The chain rule by hand', 'one gradient, one step', 'teal'),
            ('02.3', 'Three optimizers', 'SGD, momentum, Adam', 'amber'), ('02.4', 'Vanishing gradients', 'and their fixes', 'red'),
            ('02.5', 'Reading loss curves', 'learning-rate diagnosis', 'purple'), ('02.6', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain <b>backpropagation</b>', 'Take one <b>gradient step</b>', 'Choose an <b>optimizer</b>', 'Diagnose a <b>loss curve</b>'],
          notes="This is the engine room. Every training run in the rest of the course is this loop."),
        S(title='The Training Loop', svg=m2_loop, acc='teal', bullets=['<b>Forward</b>: predict', '<b>Loss</b>: score it', '<b>Backward</b>: gradients', '<b>Update</b>: step downhill'],
          notes="Point out that step 3 runs from the loss towards the input, reusing each layer's work. That is why it is called back-propagation and why it is fast."),
        S(title='The Chain Rule, One Neuron', svg=m2_chain, acc='teal', bullets=['Forward: loss <b>0.0723</b>', 'Gradient <b>−0.2115</b>', 'One step: w <b>0.5 → 0.606</b>', 'Loss falls to <b>0.0526</b>'],
          notes="The chapter's worked example. The negative gradient means 'increase w'. PyTorch's autograd computes exactly the same number in the notebook."),
        S(title='Three Optimizers, One Problem', svg=m2_opts, acc='amber', bullets=['SGD: <b>slowest</b>', 'Momentum: <b>2× faster</b>', 'Adam: <b>fastest start</b>', 'Default: <b>Adam</b>'],
          notes="Real numbers from the 2.2 notebook. After 50 steps Adam's loss is less than a third of plain SGD's. Tuned SGD with momentum is still common for large vision models."),
        S(title='Vanishing and Exploding Gradients', svg=m2_vanish, acc='red', bullets=['Sigmoid: first layer <b>~10⁻⁹</b>', 'ReLU: <b>far healthier</b>', 'Fixes: ReLU, init, norm', 'Clip to stop <b>explosions</b>'],
          notes="From the notebook: a 10-layer sigmoid network sends a gradient of about 10⁻⁹ back to its first layer. That layer is effectively frozen. ReLU improves it by four orders of magnitude."),
        S(title='Read the Loss Curve', svg=m2_curves, acc='purple', bullets=['Jumpy: rate <b>too high</b>', 'Crawling: rate <b>too low</b>', 'Fast then flat: <b>right</b>', 'Check <b>validation</b> too'],
          notes="These shapes are illustrative but universal. Ask the room which curve they have seen most often in their own work."),
        S(kind='anti', title='Module 2 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Learning rate never tuned', 'Diverging or painfully slow training; wasted GPU hours', 'Range test or a short sweep; warm-up schedule'),
            ('No gradient clipping on deep or recurrent nets', 'Sudden loss spikes and NaNs late in training', 'Clip gradient norm; monitor it'),
            ('Only watching training loss', 'A model that memorized the training set ships', 'Track validation loss and metrics every epoch'),
            ('Deep sigmoid stacks', 'Early layers barely learn', 'ReLU-family activations, normalization, residuals'),
            ('Unreproducible runs', 'Results nobody can recreate or audit', 'Fix seeds, log configs and data versions')]),
          bullets=['Training is a <b>loop</b>', 'Backprop = <b>chain rule</b>', 'Adam by <b>default</b>', 'Watch the <b>curves</b>'],
          notes="Reproducibility matters especially in regulated industries: an auditor may ask you to recreate a model exactly."),
    ]),
    dict(id=3, name='CNNs', c='amber', slides=[
        S(kind='overview', svg=ov(['CNNs'], 'How do networks exploit the structure of images, and why are they so efficient?', [
            ('03.1', 'Why not an MLP?', 'the parameter explosion', 'red'), ('03.2', 'A filter slides', 'one number by hand', 'amber'),
            ('03.3', 'Edges to objects', 'pooling and the hierarchy', 'amber'), ('03.4', 'Residual connections', 'making depth trainable', 'purple'),
            ('03.5', 'Notebook results', 'digits and shifts', 'teal'), ('03.6', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Compute one <b>convolution</b>', 'Explain <b>parameter sharing</b>', 'Describe the <b>hierarchy</b>', 'Explain <b>residual</b> connections'],
          notes="Scans, documents, satellite images and spectrograms are all grids. CNNs made them tractable, and their residual trick lives on in Transformers."),
        S(title='Why Not an MLP for Images?', svg=m3_why, acc='red', bullets=['MLP: <b>150 million</b> weights', 'CNN: <b>1,792</b>', 'Filters are <b>reused</b>', 'Patterns found <b>anywhere</b>'],
          notes="The numbers are for a 224 by 224 color image. The CNN layer's size does not depend on the image size at all, only on the filter size and count."),
        S(title='A Filter Slides Across the Image', svg=m3_filter, acc='amber', bullets=['Multiply and <b>add</b>', 'Dark-to-bright edge: <b>3</b>', 'Flat patch: <b>0</b>', 'Slide and <b>repeat</b>'],
          notes="The chapter's worked example. Have learners compute the flat-patch case themselves. The filter is learned in training; nobody designs it."),
        S(title='From Edges to Objects', svg=m3_hier, acc='amber', bullets=['Layer 1: <b>edges</b>', 'Then <b>textures</b>, <b>parts</b>', 'Then <b>objects</b>', '<b>Pooling</b> between layers'],
          notes="This hierarchy is why transfer learning works (module 6): the early layers learn general features useful for almost any image."),
        S(title='Residual Connections', svg=m3_resnet, acc='purple', bullets=['Add the <b>input back</b>', 'Gradients take the <b>shortcut</b>', '<b>100+</b> layers trainable', 'Reused in <b>Transformers</b>'],
          notes="Before ResNet, adding layers beyond a point made networks worse, even on training data. The skip connection fixed that with one addition."),
        S(title='Notebook Results: Digits and Shifts', svg=m3_results, acc='teal', bullets=['CNN: <b>98.5%</b> with fewer weights', 'Shifted 1 px: CNN <b>63%</b>', 'MLP drops to <b>50%</b>', 'Filters are <b>learned</b>'],
          notes="Real numbers from the 2.3 notebook. The shift test is the memorable one: move every digit one pixel and the MLP loses half its accuracy."),
        S(kind='anti', title='Module 3 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Training big CNNs from scratch on small data', 'High training accuracy, poor validation', 'Start from a pretrained model; augment data'),
            ('Ignoring scanner or camera differences', 'A model fails at a new hospital or plant', 'Validate on each new source before rollout'),
            ('CNNs on ordinary tables', 'No gain over gradient boosting', 'Use convolutions where neighbors are related'),
            ('No augmentation', 'Fragile to rotation, lighting, crop', 'Flips, crops, color jitter that match reality'),
            ('Silent preprocessing changes', 'Different resizing in production breaks accuracy', 'One shared preprocessing pipeline (Phase 1, M7)')]),
          bullets=['Filters are <b>shared</b>', 'Hierarchy: <b>edges → objects</b>', 'Residuals enable <b>depth</b>', 'Validate on <b>new sources</b>'],
          notes="The second anti-pattern is the classic medical-imaging failure: a model trained on one scanner model underperforms on another."),
    ]),
    dict(id=4, name='Sequence Models', c='teal', slides=[
        S(kind='overview', svg=ov(['Sequences'], 'How do networks handle data that arrives in order, and why do they forget?', [
            ('04.1', 'The hidden state', 'memory carried step to step', 'teal'), ('04.2', 'Why RNNs forget', 'notebook measurements', 'red'),
            ('04.3', 'LSTM gates', 'a protected memory lane', 'teal'), ('04.4', 'RNNs vs Transformers', 'why the field moved on', 'purple'),
            ('04.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain the <b>hidden state</b>', 'Explain why RNNs <b>forget</b>', 'Describe LSTM <b>gates</b>', 'Say why Transformers <b>won</b>'],
          notes="Order carries meaning in transactions, vital signs and conversations. This module explains the classic way to model it, and its central weakness."),
        S(title='The Hidden State', svg=m4_unroll, acc='teal', bullets=['One rule, <b>every step</b>', 'Hidden state = <b>memory</b>', 'Predict from the <b>last state</b>', '100 steps ≈ <b>100 layers</b>'],
          notes="Follow the red dashed line: to learn from the first word, the gradient must pass back through every step. That is where forgetting comes from."),
        S(title='Why Plain RNNs Forget', svg=m4_forget, acc='red', bullets=['RNN influence: <b>10⁻² → 10⁻²¹</b>', 'LSTM: stays near <b>10⁻²</b>', 'Same problem as <b>deep nets</b>', 'Just stretched over <b>time</b>'],
          notes="Real measurements from the 2.4 notebook, averaged over 20 random networks. Note the y-axis is in powers of ten: the plain RNN's line falls by nineteen orders of magnitude."),
        S(title='LSTM Gates: Learned Memory Control', svg=m4_lstm, acc='teal', bullets=['<b>Forget</b>: drop old memory', '<b>Input</b>: write new memory', '<b>Output</b>: reveal now', 'GRU: <b>two</b> gates'],
          notes="The key is that the cell state is updated by adding, not by repeated multiplication, so the signal and its gradient survive. Starting the forget gate open is a standard and important initialization."),
        S(title='RNNs vs Transformers', svg=m4_vs, acc='purple', bullets=['RNNs: <b>step by step</b>', 'Transformers: <b>all at once</b>', 'Parallel training <b>won</b>', 'RNNs still fit <b>edge devices</b>'],
          notes="LSTMs were the default for twenty years. The Transformer's ability to train in parallel on GPUs is what let models scale to today's sizes."),
        S(kind='anti', title='Module 4 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Plain RNNs for long sequences', 'The model ignores anything beyond a few steps', 'LSTM or GRU, or a Transformer'),
            ('No gradient clipping', 'Training suddenly diverges', 'Clip gradient norm for recurrent models'),
            ('Random splits on time series', 'Future data leaks into training; validation lies', 'Train on the past, validate on the future'),
            ('Features computed with future data', 'Brilliant offline, useless live', 'Point-in-time feature computation'),
            ('Forget gate closed at start', 'LSTM learns slowly or not at all', 'Initialize forget-gate bias to about 1')]),
          bullets=['Hidden state = <b>memory</b>', 'Gradients fade <b>over time</b>', 'Gates <b>protect</b> memory', 'Respect <b>time</b> in splits'],
          notes="The third and fourth anti-patterns are Phase 1 lessons in a new setting: time-series leakage is one of the most common causes of models that fail in production."),
    ]),
]

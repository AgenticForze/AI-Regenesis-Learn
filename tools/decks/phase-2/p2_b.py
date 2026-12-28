"""Phase 2 deck — M05 Transformer, M06 transfer, M07 frameworks, M08 hardware, M09 wrap-up."""
from p_common import *


# ------------------------------------------------------------------ M05 Transformer
def m5_lookup():
    g = [T(10, 22, 'ATTENTION AS A SOFT LOOKUP: WHAT DOES “it” MEAN HERE?', 'th', 's', 'purple')]
    g.append(T(10, 58, 'The animal didn’t cross the street because it was too tired.', 'tb'))
    g.append(box(30, 100, 160, 60, 'blue', [('“it”', 'tb')]))
    for i, (n, s, c) in enumerate([('query', 'what am I looking for?', 'purple'), ('key', 'what can I be matched on?', 'teal'), ('value', 'what do I pass on?', 'amber')]):
        y = 80 + i * 70
        g.append(arrow(190, 130, 260, y + 25, c))
        g.append(box(260, y, 210, 52, c, [(n, 'tb'), (s, 'ts')]))
    words = [('animal', 0.48, 'teal'), ('tired', 0.03, 'gray'), ('it', 0.49, 'teal')]
    g.append(T(520, 90, 'attention weights from “it”', 'th', 's', 'gray'))
    for i, (w, v, c) in enumerate(words):
        y = 104 + i * 44
        g.append(T(600, y + 20, w, 'tr', 'e'))
        g.append(rect(610, y + 4, round(v * 400, 1), 24, c, rx=2, fill=col(c)))
        g.append(T(618 + v * 400, y + 21, f'{v:.2f}', 'tm', 's', c))
    g.append(T(520, 260, 'from the 2.5 notebook (hand-picked vectors)', 'ts', 's', 'gray'))
    g.append(banner('QUERY · KEY = RELEVANCE', 'Each word’s query is compared with every word’s key (a dot product), softmax turns the scores into weights that add up to 1, and the output is the weighted blend of values. Every word does this at once.', 'purple', y=340, h=120))
    return svg(''.join(g))


def m5_heat():
    g = [T(10, 22, 'THREE WORDS, BY HAND · FROM THE 2.5 NOTEBOOK', 'th', 's', 'gray')]
    words = ['animal', 'tired', 'it']
    A = [[0.51, 0.02, 0.47], [0.07, 0.83, 0.10], [0.48, 0.03, 0.49]]
    g.append(T(140, 60, 'attends to →', 'ts', 's', 'gray'))
    for j, w in enumerate(words):
        g.append(T(200 + j * 110 + 50, 86, w, 'tb', 'm'))
    for i, w in enumerate(words):
        g.append(T(180, 132 + i * 80, w, 'tb', 'e'))
        for j in range(3):
            v = A[i][j]
            g.append(f'<rect x="{200 + j * 110}" y="{100 + i * 80}" width="100" height="70" rx="6" fill="{col("purple")}" fill-opacity="{0.08 + v * 0.85:.2f}" stroke="{col("purple")}" stroke-width="1.2"/>')
            g.append(T(250 + j * 110, 142 + i * 80, f'{v:.2f}', 'tbig', 'm', '#ffffff' if v > 0.4 else 'ink'))
    g.append(card(560, 60, 270, 280, 'purple', 'Read the bottom row', ['“it” takes 48% of its new meaning from “animal”', 'and only 3% from “tired”', '→ because its vector is similar to “animal”', 'Causal mask: “animal” can only see itself (1.00)'], cls='ts'))
    g.append(banner('SCALED BY √d, THEN SOFTMAX', 'Scores are dot products divided by the square root of the vector size, which keeps softmax from saturating as vectors grow. Each row adds up to 1.', 'purple', y=380, h=100))
    return svg(''.join(g))


def m5_parts():
    return t_cards([
        ('HEADS', 'Multi-head attention', ['Several attention computations in parallel', 'Each with its own projections', '→ One head tracks grammar, another references'], 'purple'),
        ('POSITION', 'Positional encoding', ['Attention alone sees a set, not a sequence', 'A position signal is added to each token', '→ “dog bites man” ≠ “man bites dog”'], 'teal'),
        ('MASK', 'Causal masking', ['When generating, a token may only see earlier tokens', 'Future positions are blocked', '→ Lets decoders write left to right'], 'amber')], cols=3,
        banner=('PLUS TWO OLD FRIENDS', 'Residual connections (module 3) and layer normalization wrap every attention and feed-forward step, so dozens of blocks stack and still train.', 'gray'))


def m5_block():
    g = [T(10, 22, 'ONE TRANSFORMER BLOCK, BOTTOM TO TOP', 'th', 's', 'purple')]
    stack = [('Token embeddings + position', 'blue', 460), ('Multi-head self-attention', 'purple', 370), ('Add & normalize', 'gray', 290),
             ('Feed-forward network (per position)', 'amber', 210), ('Add & normalize', 'gray', 130), ('to the next block · × dozens', 'teal', 50)]
    for t, c, y in stack:
        g.append(box(120, y, 360, 56, c, [(t, 'tb')]))
    for (_, _, y1), (_, _, y2) in zip(stack, stack[1:]):
        g.append(arrow(300, y1, 300, y2 + 56, 'gray'))
    g.append(poly([(120, 488), (80, 488), (80, 318), (120, 318)], 'purple', dash=True))
    g.append(poly([(120, 318), (80, 318), (80, 158), (120, 158)], 'amber', dash=True))
    g.append(T(70, 410, 'skip', 'ts', 'e', 'purple'))
    g.append(T(70, 240, 'skip', 'ts', 'e', 'amber'))
    g.append(card(520, 50, 310, 200, 'purple', 'Shape in = shape out', ['10 tokens × 512 numbers in', '10 tokens × 512 numbers out', '→ that is why blocks stack'], cls='ts'))
    g.append(card(520, 270, 310, 242, 'amber', 'Size of one block', ['Width 512, 8 heads, feed-forward 2,048', '3,152,384 parameters (notebook)', '→ Large models stack dozens of much wider blocks'], cls='ts'))
    return svg(''.join(g))


def m5_families():
    return t_matrix([('Uses', 'purple'), ('Sees', 'gray'), ('Good at', 'green')], [
        ('Encoder-only', ['e.g. BERT', 'Whole input, both directions', 'Classifying, tagging, search embeddings']),
        ('Decoder-only', ['e.g. GPT-style chat models', 'Only earlier tokens (causal mask)', 'Generating text; most of today’s LLMs']),
        ('Encoder–decoder', ['e.g. T5, the original 2017 design', 'Encoder: all input; decoder: earlier output + input', 'Translation, summarization'])],
        first_w=180, banner=('SAME BLOCK, DIFFERENT WIRING', 'All three are built from the block on the previous slide. Chapter 3.4 compares the families in detail.', 'purple'))


def m5_cost():
    g = [T(10, 22, 'ATTENTION SCORES PER HEAD, PER LAYER (EVERY PAIR OF TOKENS)', 'th', 's', 'gray')]
    rows = [('1,000 tokens', 1, '1 million'), ('10,000 tokens', 2, '100 million'), ('100,000 tokens', 3, '10 billion')]
    for i, (n, k, v) in enumerate(rows):
        y = 60 + i * 80
        g.append(T(180, y + 30, n, 'tb', 'e'))
        g.append(rect(200, y + 8, k * 150, 40, 'red', rx=2, fill=col('red'), op=0.4 + 0.2 * k))
        g.append(T(210 + k * 150, y + 34, v, 'tbig', 's', 'red'))
    g.append(T(200, 320, 'bars on a log scale: each step is 100× more work', 'ts', 's', 'gray'))
    g.append(banner('DOUBLE THE PROMPT, FOUR TIMES THE ATTENTION', 'This quadratic cost is why long context windows are expensive (chapter 4.5), why retrieval sends only the relevant pieces (Phase 6), and why so much research targets cheaper attention.', 'red', y=360, h=120))
    return svg(''.join(g))


# ------------------------------------------------------------------ M06 transfer
def m6_layers():
    g = [T(10, 22, 'WHAT EACH LAYER OF A PRETRAINED VISION MODEL KNOWS', 'th', 's', 'gray')]
    layers = [('Early layers', 'edges, colors, textures', 'green', 'useful for almost any image'), ('Middle layers', 'shapes, parts', 'teal', 'useful for related images'),
              ('Late layers', 'task-specific features', 'amber', 'specific to the original task'), ('Output layer', 'the original classes', 'red', 'replace it for your task')]
    for i, (t, s, c, n) in enumerate(layers):
        y = 50 + i * 80
        g.append(box(10, y, 280, 62, c, [(t, 'tb'), (s, 'ts')]))
        g.append(arrow(290, y + 31, 340, y + 31, c))
        g.append(T(350, y + 36, n, 'tr', 's', c))
    g.append(arrow(700, 360, 700, 60, 'gray', dash=True))
    g.append(T(712, 210, 'more', 'ts', 's'))
    g.append(T(712, 226, 'task-specific', 'ts', 's'))
    g.append(banner('REUSE THE GENERAL, ADAPT THE SPECIFIC', 'An edge detector learned from holiday photos still detects edges in an X-ray. Language models work the same way: grammar and meaning transfer; the task head is new.', 'teal', y=400, h=100))
    return svg(''.join(g))


def m6_choose():
    g = []
    g.append(box(10, 40, 200, 70, 'amber', [('Pretrained model', 'tb'), ('general features', 'ts')]))
    g.append(box(10, 170, 200, 70, 'blue', [('Your dataset', 'tb'), ('few labels', 'ts')]))
    g.append(arrow(210, 75, 300, 140, 'amber'))
    g.append(arrow(210, 205, 300, 160, 'blue'))
    g.append(diamond(390, 150, 180, 110, 'purple', [('How much', 'tb'), ('data?', 'tb')]))
    g.append(poly([(480, 150), (530, 150), (530, 75), (560, 75)], 'green'))
    g.append(poly([(480, 150), (530, 150), (530, 225), (560, 225)], 'teal'))
    g.append(lab(530, 112, 'tiny', 'green'))
    g.append(lab(530, 190, 'more', 'teal'))
    g.append(box(560, 40, 270, 70, 'green', [('Feature extraction', 'tb'), ('freeze; train a new head', 'ts')]))
    g.append(box(560, 190, 270, 70, 'teal', [('Fine-tuning', 'tb'), ('unfreeze; small learning rate', 'ts')]))
    g.append(card(10, 300, 400, 210, 'green', 'Freeze when', ['Dozens of examples', 'Little compute', '✓ Nothing pretrained can be damaged']))
    g.append(card(430, 300, 400, 210, 'teal', 'Fine-tune when', ['Hundreds or thousands of examples', 'Learning rate 10–100× smaller', '⚠ Watch for catastrophic forgetting']))
    return svg(''.join(g))


def m6_results():
    g = [T(10, 22, 'NEW TASK “IS IT ABOVE 4?” · ONLY 20 LABELS · AVERAGE OF 5 RUNS · 2.6 NOTEBOOK', 'th', 's', 'gray')]
    items = [('Logistic regression on raw pixels', 68.3, 'gray', '68.3%'), ('Small CNN from scratch', 77.9, 'amber', '77.9%'),
             ('Fine-tune whole pretrained net', 77.1, 'red', '77.1%'), ('Logistic regression on frozen pretrained features', 80.8, 'green', '80.8%')]
    y = 50
    for lbl, v, c, vt in items:
        p, _ = para(10, y + 2, lbl, 260, 'tr')
        g.append(p)
        w = (v - 60) / 30 * 440
        g.append(rect(290, y, round(w, 1), 34, c, rx=2, fill=col(c)))
        g.append(T(298 + w, y + 23, vt, 'tm', 's', c))
        y += 62
    g.append(T(290, y + 4, 'axis starts at 60%', 'ts', 's', 'gray'))
    g.append(banner('PRETRAINED FEATURES WIN WITH TINY DATA', 'Same simple classifier, +12.5 points just from reading pretrained features. Fine-tuning everything on 20 examples overfits and loses what was learned: freeze first.', 'green', y=350, h=110))
    return svg(''.join(g))


def m6_forget():
    return t_compare([
        dict(t='Catastrophic forgetting', s='new learning overwrites old', c='red', items=['→ Fine-tune hard on task B', '✗ Performance on task A collapses', '✗ Common with high learning rates'], foot=('SYMPTOM', 'Old skills quietly disappear')),
        dict(t='How to avoid it', s='adapt gently', c='green', items=['✓ Small learning rates', '✓ Unfreeze layers gradually, top first', '✓ Mix in some original data', '✓ Parameter-efficient methods (Phase 7)'], foot=('CHECK', 'Evaluate old tasks after fine-tuning'))],
        banner=('THE SAME PATTERN BUILT TODAY’S LLMs', 'Pretrain on huge unlabeled text, then adapt: BERT, GPT and every modern language model. Phase 7 applies these lessons to fine-tuning LLMs.', 'teal'))


# ------------------------------------------------------------------ M07 frameworks
def m7_graph():
    g = [T(10, 22, 'f(w) = (3w² + 2w − 5)² AT w = 1.5 · RECORD FORWARD, REPLAY BACKWARD', 'th', 's', 'gray')]
    g.append(box(10, 60, 140, 70, 'blue', [('w', 'tb'), ('1.5', 'tm')]))
    g.append(arrow(150, 95, 230, 95, 'teal'))
    g.append(box(230, 60, 220, 70, 'amber', [('u = 3w² + 2w − 5', 'tb'), ('4.75', 'tm')]))
    g.append(arrow(450, 95, 530, 95, 'teal'))
    g.append(box(530, 60, 160, 70, 'amber', [('f = u²', 'tb'), ('22.5625', 'tm')]))
    g.append(T(420, 54, 'forward: values recorded →', 'tmx', 'm', 'teal'))
    g.append(poly([(610, 130), (610, 200), (340, 200), (340, 130)], 'purple', dash=True))
    g.append(poly([(340, 200), (80, 200), (80, 130)], 'purple', dash=True))
    g.append(lab(475, 200, 'df/du = 2u = 9.5', 'purple'))
    g.append(lab(210, 200, 'du/dw = 6w + 2 = 11', 'purple'))
    g.append(box(260, 240, 320, 60, 'purple', [('df/dw = 9.5 × 11 = 104.5', 'tb')]))
    g.append(t_banner('SAME ANSWER THREE WAYS (2.7 NOTEBOOK)', 'By hand: 104.5. PyTorch loss.backward(): 104.5. JAX jax.grad: 104.5. Autodiff is the chain rule, mechanized, not an approximation.', 'teal', y=340, h=100))
    return svg(''.join(g))


def m7_loop():
    return t_code([
        'model = torch.nn.Linear(1, 1)',
        'opt = torch.optim.SGD(model.parameters(), lr=0.1)',
        '',
        'for step in range(200):',
        '    pred = model(X)                  # forward',
        '    loss = ((pred - y) ** 2).mean()  # loss',
        '    opt.zero_grad()',
        '    loss.backward()                  # backward',
        '    opt.step()                       # update',
        '',
        ('# learned w = 2.98, b = 0.50', 'green'),
        ('# true    w = 3.00, b = 0.50', 'green')],
        [(1, 2, 'Model and optimizer', 'Parameters live inside the model; the optimizer holds a reference to them.', 'amber'),
         (5, 6, 'Forward and loss', 'Ordinary Python; every operation is recorded.', 'teal'),
         (7, 7, 'Reset gradients', 'PyTorch adds gradients up; forgetting this is a classic bug.', 'red'),
         (8, 9, 'Backward and update', 'One call computes every gradient; one call applies the step.', 'teal'),
         (11, 12, 'Result (notebook)', 'The loop recovers the true slope and intercept.', 'green')], fname='train.py', code_w=480)


def m7_three():
    return t_matrix([('PyTorch', 'amber'), ('TensorFlow', 'teal'), ('JAX', 'purple')], [
        ('Style', ['Eager, feels like Python', 'Eager since v2; graphs via tf.function', 'Functional; composable transforms']),
        ('Strengths', ['✓ Largest model ecosystem', '✓ Mature deployment tooling', '✓ grad, jit, vmap combine freely']),
        ('Compile', ['torch.compile', 'tf.function, XLA', 'jax.jit, XLA']),
        ('Typical home', ['Research and most industry teams', 'Long-running production systems', 'TPUs and large-scale research'])],
        first_w=150, banner=('CHOOSE FOR THE TEAM, NOT THE BENCHMARK', 'Default to PyTorch unless your team’s skills, deployment target or hardware point elsewhere.', 'gray'))


def m7_jit():
    g = [T(10, 22, 'GRADIENT OF A LEAST-SQUARES LOSS ON A 4,000 × 400 TABLE · JAX · 2.7 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 220, 460, [('jax.grad (not compiled)', 6.87, 'gray', '6.87 ms per call'), ('jax.jit(jax.grad) (compiled)', 0.57, 'purple', '0.57 ms per call')], 7.5, bar_h=40, gap=24)
    g.append(sv)
    g.append(card(10, 220, 400, 200, 'gray', 'Eager', ['Runs line by line', '✓ Easy to debug and print', '✗ No whole-program optimization']))
    g.append(card(430, 220, 400, 200, 'purple', 'Compiled', ['Traces once into an optimized graph', '✓ About 12× faster here', '⚠ First call pays the compile time']))
    return svg(''.join(g))


# ------------------------------------------------------------------ M08 hardware
def m8_chips():
    return t_compare([
        dict(t='CPU', s='few powerful cores', c='gray', items=['→ Built for branching, varied code', '✗ Most chip area is control logic', '→ Notebook: ~0.3 trillion ops/s'], foot=('USE FOR', 'Data prep, small models')),
        dict(t='GPU', s='thousands of simple cores', c='amber', items=['✓ Same instruction, many numbers', '✓ Tensor Cores for low precision', '→ Hundreds of trillions of ops/s'], foot=('USE FOR', 'Most training and serving')),
        dict(t='TPU', s='systolic array', c='purple', items=['✓ Grid of multiply-add units', '✓ Very efficient matrix math', '→ Reached through XLA (JAX, TF)'], foot=('USE FOR', 'Large-scale training on Google Cloud'))])


def m8_roofline():
    g = [T(10, 22, 'COMPUTE-BOUND OR MEMORY-BOUND? (ROOFLINE, ILLUSTRATIVE)', 'th', 's', 'gray')]
    x0, y0, W, H = 70, 50, 520, 280
    g.append(line(x0, y0 + H, x0 + W, y0 + H, 'gray', sw=1.2))
    g.append(line(x0, y0, x0, y0 + H, 'gray', sw=1.2))
    g.append(poly([(x0, y0 + H - 10), (x0 + 260, y0 + 40), (x0 + W, y0 + 40)], 'teal', head=False, sw=3))
    g.append(T(x0 + 120, y0 + 160, 'memory-bound', 'tb', 'm', 'red'))
    g.append(T(x0 + 400, y0 + 30, 'compute-bound', 'tb', 'm', 'green'))
    g.append(circ(x0 + 40, y0 + H - 40, 8, 'red', fill=col('red')))
    g.append(lab(x0 + 110, y0 + H - 58, 'add two vectors', 'red'))
    g.append(circ(x0 + 470, y0 + 40, 8, 'green', fill=col('green')))
    g.append(lab(x0 + 420, y0 + 70, 'big matrix multiply', 'green'))
    g.append(T(x0 + W, y0 + H + 22, 'operations per byte moved →', 'tmx', 'e', 'gray'))
    g.append(T(x0, y0 - 10, 'achieved speed', 'tmx', 's', 'gray'))
    g.append(card(610, 50, 220, 280, 'purple', 'Notebook (CPU)', ['Matrix multiply: ~168 billion ops/s', 'Vector add: ~1.1 billion ops/s', '→ Same chip, 150× apart'], cls='ts'))
    g.append(banner('WHY SERVING IS DIFFERENT', 'Generating one token reads every weight for little arithmetic: memory-bound. Batching users together and quantizing weights move it back towards the roof.', 'purple', y=380, h=110))
    return svg(''.join(g))


def m8_cost():
    return t_matrix([('Calculation', 'gray'), ('Answer', 'amber')], [
        ('Training compute', ['6 × 7×10⁹ params × 2×10¹² tokens', '8.4 × 10²² operations']),
        ('Training time', ['÷ 1.6×10¹⁴ ops/s (GPU at 40% of 400 TFLOP/s)', '≈ 6,100 GPU-days · e.g. 512 GPUs × 12 days']),
        ('Per generated token', ['2 × 7×10⁹', '1.4 × 10¹⁰ operations']),
        ('Weights, 16-bit', ['7×10⁹ × 2 bytes', '14 GB']),
        ('Weights, 4-bit', ['7×10⁹ × 0.5 bytes', '✓ 3.5 GB'])], first_w=180,
        banner=('RULES OF THUMB, NOT QUOTES', 'Round, illustrative numbers. Real costs depend on hardware, utilization, batch size and prices; measure before you commit.', 'gray'))


def m8_lifetime():
    g = [T(10, 22, 'CUMULATIVE COMPUTE: ONE-OFF TRAINING VS DAILY SERVING (7B MODEL, ILLUSTRATIVE)', 'th', 's', 'gray')]
    xl = ['0', '1', '2', '3', '4', '5', '6']
    g.append(linechart(80, 50, 540, 280, xl, [('training (one-off)', [8.4] * 7, 'amber', True),
                                              ('serving 100M requests/day', [0, 2.1, 4.2, 6.3, 8.4, 10.5, 12.6], 'red', False),
                                              ('serving 1M requests/day', [0, 0.021, 0.042, 0.063, 0.084, 0.105, 0.126], 'green', False)],
                       ymin=0, ymax=13, yticks=[0, 4, 8, 12], ylabel='× 10²² operations', xlabel='months after launch →', legend=False))
    for k, (n, c, d) in enumerate([('training (one-off)', 'amber', True), ('serving 100M requests/day', 'red', False), ('serving 1M requests/day', 'green', False)]):
        g.append(line(100, 66 + k * 20, 124, 66 + k * 20, c, sw=2.4, dash=d))
        g.append(T(132, 70 + k * 20, n, 'tmx', 's', c))
    g.append(card(640, 50, 190, 280, 'purple', 'Read it', ['1M requests/day: training ≈ 33 years of serving', '100M/day: serving passes training in ~4 months'], cls='ts'))
    g.append(banner('BUDGET FOR SERVING', 'At scale, inference dominates lifetime cost. Estimate cost per request and expected traffic before you pick a model size.', 'red', y=380, h=100))
    return svg(''.join(g))


def m8_bits():
    g = [T(10, 22, 'MEMORY FOR THE WEIGHTS OF A 7-BILLION-PARAMETER MODEL', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 180, 480, [('32-bit', 28, 'gray', '28 GB'), ('16-bit (bf16)', 14, 'amber', '14 GB'), ('8-bit', 7, 'teal', '7 GB'), ('4-bit', 3.5, 'green', '3.5 GB')], 28, bar_h=34, gap=18)
    g.append(sv)
    g.append(card(10, 300, 400, 210, 'amber', 'Mixed precision (training)', ['16-bit arithmetic, 32-bit master weights', '✓ About half the memory, faster Tensor Cores']))
    g.append(card(430, 300, 400, 210, 'green', 'Quantization (serving)', ['8- or 4-bit weights', '✓ 2–4× less memory than 16-bit', '⚠ Measure quality before and after']))
    return svg(''.join(g))


# ------------------------------------------------------------------ M09 wrap-up
def m9_recap():
    return t_cards([
        ('2.1', 'A neuron is a weighted sum', 'Hidden layers + nonlinearity bend the boundary', 'amber'),
        ('2.2', 'Backprop is the chain rule', 'Forward, loss, backward, update; Adam by default', 'teal'),
        ('2.3', 'Filters are shared', 'Edges → objects; residuals make depth trainable', 'amber'),
        ('2.4', 'RNNs forget', 'Gates protect memory; time-aware splits', 'teal'),
        ('2.5', 'Attention is a soft lookup', 'Quadratic cost; blocks stack', 'purple'),
        ('2.6', 'Pretrain, then adapt', 'Freeze with tiny data; fine-tune gently', 'teal'),
        ('2.7', 'Frameworks mechanize calculus', 'Same loop everywhere; compile for speed', 'gray'),
        ('2.8', 'Serving dominates cost at scale', 'Batch, quantize, estimate per request', 'gray')], cols=4, cls='ts')


def m9_project():
    return t_flow([
        ('1 · Data', 'a public image set', 'blue'), ('2 · Baseline', 'small CNN from scratch', 'amber'), ('3 · Transfer', 'pretrained backbone', 'teal'),
        ('4 · Diagnose', 'loss curves, gradients', 'purple'), ('5 · Cost it', 'memory, speed, $', 'gray')],
        details=[['Train / validation / test split', 'Augmentation'], ['Record accuracy and the loss curve'], ['Feature extraction, then fine-tune', 'Compare with step 2'],
                 ['Learning rate, overfitting gap', 'Explain one failure'], ['Model size in 16 and 8 bit', 'Latency per image']],
        banner=('MINI PROJECT · ABOUT 3 HOURS', 'Deliver a one-page model card: data, architecture, training choices, results against the baseline, cost per prediction and known limits.', 'amber'))


def m9_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the eight Colab notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 3: NLP & Language Models', ['Tokens, embeddings, pretraining objectives, scaling laws', 'Builds directly on modules 5 and 6'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter’s folded section has the formal math and sources'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Explain what happens inside a network, how it learns, why the Transformer won, how to reuse a pretrained model, and what it costs to run.', 'green'))


MODULES_B = [
    dict(id=5, name='The Transformer', c='purple', slides=[
        S(kind='overview', svg=ov(['Transformer'], 'How does self-attention work, and why did the Transformer replace everything before it?', [
            ('05.1', 'A soft lookup', 'queries, keys, values', 'purple'), ('05.2', 'Attention by hand', 'three words', 'purple'),
            ('05.3', 'Heads, position, mask', 'the other ingredients', 'teal'), ('05.4', 'Inside one block', 'bottom to top', 'amber'),
            ('05.5', 'Three families', 'encoder, decoder, both', 'gray'), ('05.6', 'The quadratic cost', 'why long prompts are expensive', 'red'),
            ('05.7', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain <b>self-attention</b>', 'Compute it for <b>three words</b>', 'Name the block’s <b>parts</b>', 'Explain the <b>quadratic cost</b>'],
          notes="Every model from Phase 3 onward is a Transformer. This module is the bridge from deep learning basics to language models."),
        S(title='Attention as a Soft Lookup', svg=m5_lookup, acc='purple', bullets=['<b>Query</b>: what I need', '<b>Key</b>: what I offer', '<b>Value</b>: what I pass on', '“it” → “animal”: <b>0.48</b>'],
          notes="These weights come from the 2.5 notebook, which uses hand-picked vectors so the pattern is visible: 'it' splits its attention between itself and 'animal'. Ask learners how they resolved 'it' when reading the sentence. Attention learns to do the same kind of lookup."),
        S(title='Attention by Hand', svg=m5_heat, acc='purple', bullets=['Each row sums to <b>1</b>', '“it” → “animal”: <b>0.48</b>', '“it” → “tired”: <b>0.03</b>', 'Scaled by <b>√d</b>'],
          notes="Real numbers from the 2.5 notebook, using hand-picked vectors so the pattern is visible. Darker cells mean more attention."),
        S(title='Heads, Position and Masking', svg=m5_parts, acc='teal', bullets=['<b>Heads</b>: parallel views', '<b>Position</b>: restores order', '<b>Mask</b>: no peeking ahead', 'Plus residuals and norm'],
          notes="Without position signals, a Transformer would treat a sentence as a bag of words. Without the mask, a decoder could cheat during training by reading the answer."),
        S(title='Inside One Transformer Block', svg=m5_block, acc='amber', bullets=['Attention, then <b>feed-forward</b>', 'Each with a <b>skip</b>', 'Shape in = <b>shape out</b>', '≈ <b>3.2M</b> parameters (small block)'],
          notes="Read the stack bottom to top. The two dashed skips are the residual connections from module 3. Because the shape never changes, blocks stack as deep as you like."),
        S(title='Encoder, Decoder, or Both', svg=m5_families, acc='gray', bullets=['<b>Encoder</b>: BERT', '<b>Decoder</b>: GPT-style', '<b>Both</b>: T5', 'Same <b>block</b> inside'],
          notes="Most of today's chat models are decoder-only. Encoder-only models remain the workhorse for embeddings and classification, including the retrieval in Phase 6."),
        S(title='The Quadratic Cost', svg=m5_cost, acc='red', bullets=['Every <b>pair</b> of tokens', '10× longer = <b>100×</b> work', 'Drives <b>context costs</b>', 'Motivates <b>retrieval</b>'],
          notes="This one fact explains a lot of later design: why retrieval sends only relevant chunks, why long-context models cost more, and why prompt length is a budget line."),
        S(kind='anti', title='Module 5 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Stuffing everything into the prompt', 'Cost and latency grow with the square of length', 'Retrieve only what is needed; budget tokens'),
            ('Reading attention maps as explanations', 'Confident but wrong stories about model behavior', 'Treat attention as a clue; test with real explanations'),
            ('Missing causal mask in a custom decoder', 'Perfect training loss, nonsense generation', 'Mask future positions; unit-test generation'),
            ('Ignoring position limits', 'Silent truncation of long inputs', 'Check context length; chunk or summarize'),
            ('Training Transformers from scratch by default', 'Huge cost for worse results', 'Start from a pretrained model (module 6)')]),
          bullets=['Attention = <b>soft lookup</b>', 'Blocks <b>stack</b>', 'Cost grows <b>quadratically</b>', 'Start <b>pretrained</b>'],
          notes="The first anti-pattern is the most expensive in LLM applications today. It reappears in Phases 4 and 6."),
    ]),
    dict(id=6, name='Transfer Learning', c='teal', slides=[
        S(kind='overview', svg=ov(['Transfer'], 'How do you reuse a model trained on one task for another, with little data?', [
            ('06.1', 'Why knowledge transfers', 'general to specific layers', 'teal'), ('06.2', 'Freeze or fine-tune?', 'decided by data', 'purple'),
            ('06.3', 'Notebook results', '20 labels, four strategies', 'green'), ('06.4', 'Catastrophic forgetting', 'and how to avoid it', 'red'),
            ('06.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain why features <b>transfer</b>', 'Choose <b>freeze</b> or <b>fine-tune</b>', 'Avoid <b>forgetting</b>', 'Link to how <b>LLMs</b> are built'],
          notes="Almost nobody trains from scratch in industry. This module is the practical core of applied deep learning, and the foundation for Phase 7."),
        S(title='Why Knowledge Transfers', svg=m6_layers, acc='teal', bullets=['Early layers: <b>general</b>', 'Late layers: <b>specific</b>', 'Replace the <b>output layer</b>', 'Same for <b>language</b>'],
          notes="Link back to module 3's hierarchy. The earlier a layer, the more general its features, and the more safely it can be reused."),
        S(title='Freeze or Fine-Tune?', svg=m6_choose, acc='purple', bullets=['Tiny data: <b>freeze</b>', 'More data: <b>fine-tune</b>', '<b>Small</b> learning rates', 'Unfreeze <b>gradually</b>'],
          notes="A practical recipe: train the new head with the backbone frozen, then unfreeze the top layers at a low learning rate, and stop if validation gets worse."),
        S(title='Notebook Results: 20 Labels', svg=m6_results, acc='green', bullets=['Raw pixels: <b>68.3%</b>', 'From scratch: <b>77.9%</b>', 'Fine-tune all: <b>77.1%</b>', 'Frozen features: <b>80.8%</b>'],
          notes="Real numbers from the 2.6 notebook, averaged over five random choices of the 20 labels. The surprise for many learners is that fine-tuning everything is worse than freezing with so little data."),
        S(title='Catastrophic Forgetting', svg=m6_forget, acc='red', bullets=['New task <b>overwrites</b> old', 'Small rates <b>protect</b>', 'Check <b>old tasks</b> too', 'Same story for <b>LLMs</b>'],
          notes="This is why Phase 7 spends so long on parameter-efficient fine-tuning: it adapts models while leaving most of their knowledge untouched."),
        S(kind='anti', title='Module 6 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Fine-tuning everything on tiny data', 'Worse than the frozen baseline', 'Freeze first; unfreeze only as data grows'),
            ('Original learning rate when fine-tuning', 'Pretrained skills collapse', '10–100× smaller rates for pretrained layers'),
            ('Ignoring the domain gap', 'Everyday-photo models struggle on scans', 'Closer pretrained models or domain-adaptive pretraining'),
            ('Unchecked licenses on pretrained weights', 'Legal risk in commercial products', 'Review model licenses and data provenance'),
            ('Never testing what was forgotten', 'Old capabilities silently lost', 'Keep evaluation sets for the original tasks')]),
          bullets=['Start <b>pretrained</b>', 'Freeze with <b>tiny</b> data', 'Fine-tune <b>gently</b>', 'Check <b>licenses</b>'],
          notes="The license anti-pattern catches many teams: not every published model can be used commercially."),
    ]),
    dict(id=7, name='Frameworks', c='gray', slides=[
        S(kind='overview', svg=ov(['Frameworks'], 'What do PyTorch, TensorFlow and JAX actually do for you, and how do you choose?', [
            ('07.1', 'Autodiff', 'record forward, replay backward', 'purple'), ('07.2', 'The shared loop', 'in PyTorch', 'teal'),
            ('07.3', 'Three frameworks', 'style, strengths, homes', 'gray'), ('07.4', 'Eager vs compiled', 'notebook timings', 'amber'),
            ('07.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain <b>autodiff</b>', 'Write the <b>training loop</b>', 'Compare the <b>three</b>', 'Know when to <b>compile</b>'],
          notes="A framework choice lasts years. This module gives learners what the three share, so any of them is easy to pick up."),
        S(title='Autodiff: Record, Then Replay', svg=m7_graph, acc='purple', bullets=['Forward: <b>record</b> values', 'Backward: <b>chain rule</b>', 'Exact, not <b>approximate</b>', 'df/dw = <b>104.5</b>'],
          notes="The chapter's worked example as a graph. The framework stores u = 4.75 on the way forward, then multiplies the two local slopes on the way back."),
        S(title='The Training Loop in PyTorch', svg=m7_loop, acc='teal', bullets=['<b>Forward</b>, <b>loss</b>', '<b>zero_grad</b> first', '<b>backward</b>, <b>step</b>', 'Recovers w = <b>2.98</b>'],
          notes="Real result from the 2.7 notebook. Point at zero_grad: forgetting it is one of the most common PyTorch bugs."),
        S(title='PyTorch, TensorFlow and JAX', svg=m7_three, acc='gray', bullets=['PyTorch: <b>default</b>', 'TensorFlow: <b>deployment</b>', 'JAX: <b>transforms</b>', 'Choose for the <b>team</b>'],
          notes="All three compile through optimizing compilers when asked. The real differences are ecosystem, team experience and deployment targets."),
        S(title='Eager versus Compiled', svg=m7_jit, acc='amber', bullets=['Eager: <b>debuggable</b>', 'Compiled: <b>faster</b>', 'Notebook: <b>~12×</b>', 'First call <b>compiles</b>'],
          notes="Real timings from the 2.7 notebook on a CPU. Measure the steady state; the first call includes compilation."),
        S(kind='anti', title='Module 7 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Forgetting to reset gradients', 'Gradients pile up; training behaves strangely', 'optimizer.zero_grad() every step'),
            ('Choosing by benchmark headlines', 'Tooling nobody on the team knows', 'Choose for skills, models needed and deployment'),
            ('Timing compiled code once', '“Compilation made it slower”', 'Warm up, then measure steady-state calls'),
            ('Unpinned framework versions', 'Results change after an upgrade', 'Pin versions; record them with every model'),
            ('Hand-writing gradients', 'Subtle bugs, wasted time', 'Let autodiff do it; test with gradient checks')]),
          bullets=['Autodiff = <b>chain rule</b>', 'One <b>shared loop</b>', 'Compile for <b>speed</b>', 'Pin <b>versions</b>'],
          notes="Version pinning matters for reproducibility and audits, the same theme as module 2."),
    ]),
    dict(id=8, name='Hardware & Cost', c='gray', slides=[
        S(kind='overview', svg=ov(['Hardware'], 'Why does AI run on GPUs and TPUs, and what does a model really cost to train and serve?', [
            ('08.1', 'CPU, GPU, TPU', 'the right shape for matrix math', 'gray'), ('08.2', 'Compute vs memory', 'the roofline', 'purple'),
            ('08.3', 'Costing a 7B model', 'rules of thumb', 'amber'), ('08.4', 'Training vs serving', 'over the model’s life', 'red'),
            ('08.5', 'Fewer bits', 'mixed precision, quantization', 'green'), ('08.6', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain why <b>GPUs</b> win', 'Tell <b>compute</b> from <b>memory</b> bound', 'Estimate <b>training</b> and <b>serving</b>', 'Use <b>quantization</b> wisely'],
          notes="This module turns architecture into budget lines. It is the one non-technical stakeholders care about most."),
        S(title='CPU, GPU and TPU', svg=m8_chips, acc='gray', bullets=['CPU: <b>few, complex</b> cores', 'GPU: <b>thousands</b> of simple cores', 'TPU: <b>systolic array</b>', 'Deep learning = <b>matrix math</b>'],
          notes="The CPU figure is from the notebook run. A modern data-center GPU is rated hundreds of times higher for low-precision matrix work."),
        S(title='Compute-Bound or Memory-Bound?', svg=m8_roofline, acc='purple', bullets=['Big matmul: <b>compute-bound</b>', 'Vector add: <b>memory-bound</b>', 'Same chip: <b>150×</b> apart', 'Serving one user: <b>memory-bound</b>'],
          notes="The roofline shape is illustrative; the two speeds are measured. Generating text for one user sits on the left of this chart, which is why batching and quantization matter so much."),
        S(title='Costing a 7-Billion-Parameter Model', svg=m8_cost, acc='amber', bullets=['Training ≈ <b>6 × N × D</b>', 'Per token ≈ <b>2 × N</b>', '≈ <b>6,100</b> GPU-days', '<b>14 GB</b> → <b>3.5 GB</b>'],
          notes="Walk through the first two rows slowly. These rules of thumb let anyone sanity-check a vendor's or team's estimate in a minute."),
        S(title='Training versus Serving, Over Time', svg=m8_lifetime, acc='red', bullets=['Training: paid <b>once</b>', 'Serving: paid <b>forever</b>', '100M req/day: <b>~4 months</b>', 'Budget per <b>request</b>'],
          notes="Illustrative curves built from the chapter's numbers. At low traffic, training dominates; at high traffic, serving overtakes it within months."),
        S(title='Fewer Bits, Lower Cost', svg=m8_bits, acc='green', bullets=['32 → 16 bit: <b>half</b>', '16 → 4 bit: <b>a quarter</b>', 'Mixed precision for <b>training</b>', 'Quantization for <b>serving</b>'],
          notes="A 7B model in 4-bit fits on a single consumer GPU; in 32-bit it needs a data-center card. Always measure quality after quantizing (Phase 7)."),
        S(kind='anti', title='Module 8 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Budgeting only for training', 'A launch that costs far more to run than planned', 'Estimate cost per request × expected traffic'),
            ('Serving one request at a time', 'Expensive GPUs mostly idle', 'Batching serving engines'),
            ('Quantizing without measuring', 'Subtle quality drops in production', 'Run the evaluation set before and after'),
            ('Biggest model by default', 'Latency and cost the product cannot afford', 'Smallest model that meets the quality bar'),
            ('Ignoring utilization', 'Paying for GPUs that run at 10%', 'Profile; fix data loading and batch sizes')]),
          bullets=['GPUs fit <b>matrix math</b>', 'Serving is often <b>memory-bound</b>', 'Serving <b>dominates</b> at scale', 'Measure after <b>quantizing</b>'],
          notes="The fourth anti-pattern returns in Phase 3 when choosing a base model: pick the smallest one that meets the bar."),
    ]),
    dict(id=9, name='Wrap-up', c='amber', slides=[
        S(title='Phase 2 in One Slide', svg=m9_recap, acc='amber', bullets=['Eight chapters, <b>eight ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>language models</b>'],
          notes="Ask learners to cover the cards and explain one idea per chapter to a neighbor."),
        S(title='Mini Project: An Image Classifier, End to End', svg=m9_project, acc='amber', bullets=['Baseline <b>from scratch</b>', 'Then <b>transfer</b>', '<b>Diagnose</b> the training', '<b>Cost</b> the result'],
          notes="The project ties every module together. The cost step is deliberate: a model card that includes memory and latency is far more useful to a business than accuracy alone."),
        S(title='What’s Next', svg=m9_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 3</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'],
          notes="Close by pointing to Phase 3: everything there is built on the Transformer and on pretrain-then-adapt."),
    ]),
]

"""Phase 3 deck — M00 intro, M01 embeddings, M02 contextual, M03 objectives, M04 families."""
from p_common import *


def TITLE_VIZ():
    g = []
    words = [('the', 'blue'), ('customer', 'blue'), ('asked', 'blue'), ('the', 'blue'), ('bank', 'blue')]
    for i, (w, c) in enumerate(words):
        x = 40 + i * 156
        g.append(box(x, 20, 120, 46, c, [(w, 'tb')]))
        g.append(arrow(x + 60, 66, x + 60, 112, 'gray'))
        g.append(box(x, 112, 120, 40, 'gray', [(str([5, 25, 63, 5, 7][i]), 'tm')], fill='#ffffff'))
        g.append(arrow(x + 60, 152, x + 60, 196, 'amber'))
        for k in range(6):
            h = [18, 30, 12, 26, 20, 34][(k + i * 2) % 6]
            g.append(rect(x + 8 + k * 18, 270 - h, 12, h, 'amber', rx=2, fill=col('amber'), op=0.35 + 0.1 * k))
        g.append(line(x, 272, x + 120, 272, 'gray', sw=1))
    g.append(T(10, 320, 'tokens  →  IDs  →  learned vectors', 'th', 's', 'gray'))
    return svg(''.join(g), '0 0 840 340')


def m0_map():
    mods = [('M01', 'Text to Vectors', 'tokens, IDs, embeddings', 'blue'), ('M02', 'Contextual Embeddings', 'Word2Vec to BERT', 'amber'),
            ('M03', 'Training Objectives', 'causal, masked, seq2seq', 'teal'), ('M04', 'Model Families', 'GPT, BERT, T5', 'teal'),
            ('M05', 'Tokenizers', 'BPE, WordPiece, Unigram', 'amber'), ('M06', 'Scaling Laws', 'Chinchilla, emergence', 'gray'),
            ('M07', 'Choosing a Model', 'open vs closed, size, cost', 'purple'), ('M08', 'Wrap-up', 'recap and a mini project', 'amber'),
            ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=3, cls='ts')


def m0_legend():
    g = [T(10, 22, 'COLOR = WHAT A BOX IS', 'th', 's', 'gray')]
    rows = [('blue', 'Text / data', 'sentences, tokens, IDs'), ('teal', 'Training', 'objectives, masks, losses'),
            ('amber', 'Models / vectors', 'embeddings, encoders, decoders'), ('purple', 'Risk / attention', 'attention, failure modes, decisions'),
            ('gray', 'Cost / tools', 'compute, prices, hardware')]
    for i, (c, a, b) in enumerate(rows):
        y = 36 + i * 64
        g.append(box(10, y, 150, 50, c, [(a.split(' / ')[0], 'tb')]))
        g.append(T(176, y + 22, a, 'tb'))
        g.append(T(176, y + 40, b, 'ts'))
    g.append(T(450, 22, 'SHAPES & LINES', 'th', 's', 'gray'))
    g.append(arrow(450, 61, 540, 61, 'teal'))
    g.append(T(560, 58, 'Forward flow', 'tb'))
    g.append(T(560, 76, 'text moves this way', 'ts'))
    g.append(arrow(450, 125, 540, 125, 'purple', dash=True))
    g.append(T(560, 122, 'Loop / look-back', 'tb'))
    g.append(T(560, 140, 'repeat, cross-attention', 'ts'))
    g.append(diamond(495, 189, 80, 46, 'purple', [('?', 'tb')]))
    g.append(T(560, 186, 'Decision', 'tb'))
    g.append(T(560, 204, 'a choice you make', 'ts'))
    g.append(rect(10, 372, 820, 150, 'gray', fill='#ffffff'))
    g.append(T(26, 398, 'STATUS MARKS', 'th', 's', 'gray'))
    for i, (m, c, t) in enumerate([('✓', 'green', 'works / recommended'), ('✗', 'red', 'fails / anti-pattern'), ('⚠', 'amber', 'caveat'), ('→', 'teal', 'action')]):
        g.append(T(26 + i * 200, 446, m, 'tbig', 's', c))
        g.append(T(52 + i * 200, 445, t, 't'))
    g.append(T(26, 494, 'Numbers come from the Phase 3 notebooks unless marked “illustrative”.', 'tr'))
    return svg(''.join(g))


# ------------------------------------------------------------------ M01 embeddings
def m1_pipe():
    return t_flow([
        ('1 · Raw text', '“The customer asked the bank”', 'blue'), ('2 · Tokens', 'the | customer | asked …', 'blue'),
        ('3 · IDs', '5, 25, 63, 5, 7', 'gray'), ('4 · Vectors', 'one learned row per ID', 'amber')],
        details=[['Characters only', 'A network cannot use them'], ['Words or word pieces', 'Chapter 3.5 covers how'],
                 ['Vocabulary lookup', 'Unknown words → ID 0'], ['Embedding matrix', 'Similar words, similar rows']],
        banner=('TWO LOOKUPS', 'A fixed vocabulary turns text into IDs. A learned embedding matrix turns IDs into vectors. Every later layer works on the vectors.', 'blue'))


def m1_onehot():
    return t_compare([
        dict(t='IDs and one-hot vectors', s='labels, not meaning', c='red', items=['→ bank = 7, customer = 25', '✗ ID size and order mean nothing', '✗ One-hot: every pair scores 0', '✗ “loan” as far from “mortgage” as from “heron”'],
             foot=('COSINE(loan, mortgage)', '0.00')),
        dict(t='Learned embeddings', s='dense vectors from context', c='green', items=['→ A few hundred numbers per token', '✓ Learned during training', '✓ Similar contexts → similar vectors', '✓ Similarity becomes geometry'],
             foot=('COSINE(loan, mortgage)', '0.81 (notebook)'))],
        banner=('THE DISTRIBUTIONAL HYPOTHESIS', 'You can know a word by the company it keeps. Nobody labels meaning; it falls out of predicting context.', 'amber'))


def m1_cosine():
    g = [T(10, 22, 'COSINE SIMILARITY = THE ANGLE BETWEEN TWO VECTORS (ILLUSTRATIVE 2-D VIEW)', 'th', 's', 'gray')]
    ox, oy = 120, 330
    g.append(line(ox, oy, 560, oy, 'gray', sw=1))
    g.append(line(ox, oy, ox, 50, 'gray', sw=1))
    pts = [('loan', 440, 120, 'blue', 's'), ('mortgage', 470, 160, 'blue', 's'), ('doctor', 250, 66, 'amber', 's'), ('nurse', 200, 84, 'amber', 'e'), ('heron', 520, 300, 'teal', 's')]
    for n, x, y, c, a in pts:
        g.append(arrow(ox, oy, x, y, c))
        g.append(T(x + 8 if a == 's' else x - 8, y - 6, n, 'tb', a, c))
    g.append(card(600, 50, 230, 280, 'purple', 'Read it', ['Same direction → cosine near 1', 'At right angles → 0', 'Opposite → −1', '→ Length is ignored'], cls='ts'))
    g.append(banner('WHY COSINE', 'Frequent words tend to have longer vectors. Cosine compares direction only, so it measures meaning rather than frequency.', 'blue', y=380, h=100))
    return svg(''.join(g))


def m1_results():
    g = [T(10, 22, '4,000 SENTENCES · 82-WORD VOCABULARY · FROM THE 3.1 NOTEBOOK', 'th', 's', 'gray'), T(10, 58, 'Cosine similarity of learned 10-number vectors', 'tb')]
    sv, y = bars(10, 70, 200, 440, [('loan, mortgage', 0.81, 'green', '0.81'), ('doctor, nurse', 1.00, 'green', '1.00'),
                                   ('loan, heron', 0.00, 'gray', '0.00'), ('doctor, river', 0.00, 'gray', '0.00')], 1.0, bar_h=30, gap=14)
    g.append(sv)
    g.append(card(10, y + 10, 400, 130, 'blue', 'Nearest to “loan”', ['paid, lender, applied, interest'], cls='tr'))
    g.append(card(430, y + 10, 400, 130, 'amber', 'With one-hot vectors', ['Every pair above scores 0.00', '✗ no notion of similarity at all'], cls='tr'))
    return svg(''.join(g))


# ------------------------------------------------------------------ M02 contextual
def m2_skipgram():
    g = [T(10, 22, 'SKIP-GRAM: PREDICT THE NEIGHBORS OF EACH WORD', 'th', 's', 'amber')]
    words = ['customer', 'withdrew', 'cash', 'from', 'bank']
    for i, w in enumerate(words):
        c = 'amber' if i == 2 else 'blue'
        g.append(box(40 + i * 156, 60, 130, 50, c, [(w, 'tb')], fill=None if i == 2 else '#ffffff'))
    g.append(T(420, 140, 'centre word', 'ts', 'm', 'amber'))
    g.append(box(355, 200, 130, 56, 'amber', [('cash', 'tb'), ('vector', 'ts')]))
    for i in (0, 1, 3, 4):
        g.append(arrow(420, 200, 105 + i * 156, 112, 'teal'))
    g.append(lab(420, 170, 'predict each neighbor', 'teal'))
    g.append(card(10, 290, 400, 130, 'teal', 'No labels needed', ['Every (word, neighbor) pair in ordinary text is a training example']))
    g.append(card(430, 290, 400, 130, 'amber', 'Result', ['Words with similar neighbors get similar vectors', '→ CBOW does the reverse; GloVe factorizes counts']))
    g.append(banner('WORD2VEC (2013)', 'Cheap enough to train on billions of words. It became the default way to make word vectors for years.', 'amber', y=440, h=80))
    return svg(''.join(g))


def m2_bank():
    g = [T(10, 22, 'ONE STATIC VECTOR MUST SERVE BOTH MEANINGS (ILLUSTRATIVE)', 'th', 's', 'gray')]
    g.append(scatter(200, 170, 14, 55, 3, 'blue'))
    g.append(scatter(640, 170, 14, 55, 5, 'teal'))
    g.append(T(200, 292, 'money words', 'tb', 'm', 'blue'))
    g.append(T(640, 292, 'river words', 'tb', 'm', 'teal'))
    g.append(circ(420, 170, 12, 'red', fill=col('red')))
    g.append(T(420, 140, '“bank”', 'tb', 'm', 'red'))
    g.append(arrow(405, 175, 265, 175, 'red', dash=True))
    g.append(arrow(435, 175, 575, 175, 'red', dash=True))
    g.append(card(10, 310, 820, 100, 'amber', 'From the 3.2 notebook', 'Word2Vec’s nearest neighbors of “bank”: withdrew, sat, moved, loan, deposited, stream. Money and river words, mixed.', cls='tr'))
    g.append(banner('STATIC = LOOKUP TABLE', 'Once trained, every use of a word gets the same vector. A word with two meanings lands between them, close to neither.', 'red', y=430, h=90))
    return svg(''.join(g))


def m2_contextual():
    return t_compare([
        dict(t='Static (Word2Vec, GloVe)', s='look up one vector', c='gray', items=['→ One row per word', '✗ Same vector in every sentence', '✓ Tiny and fast', '✓ Fine for keyword-style tasks'], foot=('“bank” in two sentences', 'one vector')),
        dict(t='Contextual (ELMo, BERT)', s='compute a vector per use', c='amber', items=['→ Reads the whole sentence', '✓ Attention draws on neighbors', '✓ Different vector per meaning', '✗ More compute per text'], foot=('“bank” in two sentences', 'two vectors'))],
        banner=('2018: THE SHIFT', 'ELMo used bidirectional LSTMs; BERT used a Transformer encoder. Contextual vectors became the default for understanding text and for search.', 'amber'))


def m2_results():
    g = [T(10, 22, '55 “BANK” SENTENCES · TESTED ON UNSEEN SENTENCE PATTERNS · 3.2 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 58, 'Can a simple classifier read the meaning from the “bank” vector?', 'tb'))
    sv, y = bars(10, 74, 230, 420, [('static Word2Vec vector', 67, 'gray', 'at best 67% (same answer for all)'), ('contextual encoder vector', 80, 'amber', '80%')], 100, bar_h=36, gap=20)
    g.append(sv)
    g.append(card(10, y + 20, 400, 160, 'gray', 'Why static cannot win', ['The vector never changes, so it carries no information about which meaning is used']))
    g.append(card(430, y + 20, 400, 160, 'amber', 'Tiny model, real effect', ['A 2-layer encoder trained in seconds', '→ Large models separate meanings far more cleanly']))
    return svg(''.join(g))


# ------------------------------------------------------------------ M03 objectives
def m3_masks():
    g = [T(10, 22, 'WHO MAY SEE WHOM WHEN PREDICTING (ROWS = PREDICTING, COLUMNS = VISIBLE)', 'th', 's', 'gray')]
    def grid(x, title, c, fn):
        out = [T(x + 105, 58, title, 'tb', 'm', c)]
        for r in range(6):
            for k in range(6):
                on = fn(r, k)
                out.append(rect(x + k * 35, 72 + r * 35, 30, 30, c if on else 'gray', rx=3, fill=col(c) if on else '#ffffff', op=0.8 if on else None))
        return ''.join(out)
    g.append(grid(20, 'Causal', 'teal', lambda r, k: k <= r))
    g.append(grid(310, 'Masked', 'amber', lambda r, k: True))
    g.append(grid(600, 'Seq2seq decoder', 'purple', lambda r, k: k <= r))
    g.append(T(125, 300, 'only earlier tokens', 'ts', 'm'))
    g.append(T(415, 300, 'every token, some hidden', 'ts', 'm'))
    g.append(T(705, 300, 'earlier outputs + all input', 'ts', 'm'))
    g.append(banner('THE MASK DEFINES THE OBJECTIVE', 'Same Transformer blocks, different visibility. What a model may see while training decides what it is naturally good at.', 'teal', y=360, h=110))
    return svg(''.join(g))


def m3_causal():
    return t_flow([
        ('Prompt', '“the banker”', 'blue'), ('Predict', 'next-token scores', 'teal'), ('Pick a token', '“approved”', 'amber'), ('Append, repeat', 'until done', 'teal')],
        details=[['Any text to continue'], ['Causal mask: left only', 'Every token was a target'], ['Highest score here', 'Chapter 4.3: sampling'], ['Generation = prediction', 'in a loop']],
        banner=('WHY CAUSAL MODELS WRITE', 'Training already asks “what comes next?” at every position, so generating text needs no new machinery.', 'teal'))


def m3_seq2seq():
    g = [T(10, 22, 'SEQ2SEQ: AN ENCODER READS, A DECODER WRITES', 'th', 's', 'purple')]
    g.append(box(20, 60, 180, 56, 'blue', [('Input', 'tb'), ('“the loan was approved”', 'ts')]))
    g.append(arrow(200, 88, 260, 88, 'amber'))
    g.append(box(260, 50, 200, 76, 'amber', [('Encoder', 'tb'), ('bidirectional', 'ts')]))
    g.append(box(260, 210, 200, 76, 'purple', [('Decoder', 'tb'), ('causal, writes the output', 'ts')]))
    g.append(arrow(360, 126, 360, 208, 'purple', dash=True))
    g.append(lab(360, 168, 'cross-attention', 'purple'))
    g.append(arrow(460, 248, 530, 248, 'purple'))
    g.append(box(530, 220, 280, 56, 'green', [('Output', 'tb'), ('“le prêt a été approuvé”', 'ts')]))
    g.append(poly([(670, 276), (670, 316), (360, 316), (360, 288)], 'teal', dash=True))
    g.append(lab(515, 316, 'each new token fed back', 'teal'))
    g.append(card(10, 350, 400, 170, 'purple', 'Natural fits', ['Translation', 'Summarization', 'Structured data → narrative']))
    g.append(card(430, 350, 400, 170, 'amber', 'Families', ['T5: every task as text-to-text', 'BART: repair damaged text', '→ Chapter 3.4']))
    return svg(''.join(g))


def m3_results():
    return t_matrix([('Masked model', 'amber'), ('Causal model', 'teal')], [
        ('Training targets from 18,000 tokens', ['about 2,700 (15% masked)', '15,000 (every next token)']),
        ('Fill “the ___ approved the loan today”', ['✓ 100% correct', '✗ 29%: cannot see the clue on the right (chance 33%)']),
        ('Continue “the banker”', ['✗ no natural way to write', '✓ “the banker approved the loan today”'])],
        first_w=230, banner=('EACH MODEL IS GOOD AT ITS OWN OBJECTIVE', 'Same small Transformer, same 3,000 sentences, trained two ways. From the 3.3 notebook.', 'teal'))


# ------------------------------------------------------------------ M04 families
def m4_three():
    return t_compare([
        dict(t='GPT', s='decoder-only · causal', c='teal', items=['→ Reads a prompt, continues it', '✓ Chat, drafting, code', '✓ Few-shot from examples', '⚠ Higher cost per request'], foot=('OUTPUT', 'free text')),
        dict(t='BERT', s='encoder-only · masked', c='amber', items=['→ Vectors + a small task head', '✓ Classify, tag, embed', '✓ Fast, cheap, stable', '✗ Does not write'], foot=('OUTPUT', 'label, span or vector')),
        dict(t='T5 / BART', s='encoder-decoder · seq2seq', c='purple', items=['→ Encoder reads, decoder writes', '✓ Translate, summarize', '✓ Text-to-text for all tasks', '⚠ Cross-attention cost'], foot=('OUTPUT', 'rewritten text'))])


def m4_timeline():
    g = [T(10, 22, 'THE GPT LINE: SCALE CHANGED WHAT A PROMPT CAN DO', 'th', 's', 'teal')]
    g.append(line(40, 150, 800, 150, 'gray', sw=2))
    ev = [(90, '2018', 'GPT-1', 'pretrain, then fine-tune'), (260, '2019', 'GPT-2', 'zero-shot tasks'), (440, '2020', 'GPT-3 · 175B', 'few-shot in the prompt'),
          (620, '2023', 'GPT-4', 'images, alignment'), (750, '2026', 'Many labs', 'decoder-only chat')]
    for i, (x, y, t, s) in enumerate(ev):
        g.append(circ(x, 150, 9, 'teal', fill=col('teal')))
        g.append(T(x, 128, y, 'tb', 'm', 'teal'))
        yy = 190 if i % 2 == 0 else 250
        g.append(line(x, 160, x, yy - 4, 'teal', sw=1, dash=True))
        g.append(box(x - 75, yy, 150, 50, 'teal', [(t, 'tb'), (s, 'ts')], fill='#ffffff'))
    g.append(card(10, 330, 400, 190, 'amber', 'BERT line', ['BERT 2018 → RoBERTa (more data) → ALBERT (shared weights) → DeBERTa (refined attention)', '→ Workhorses for classification and search']))
    g.append(card(430, 330, 400, 190, 'purple', 'T5 / BART line', ['T5 2019: every task as text-to-text', 'BART 2019: repair damaged text', '→ Strong for translation and summaries']))
    return svg(''.join(g))


def m4_choose():
    g = []
    g.append(box(10, 200, 140, 70, 'blue', [('Your task', 'tb')]))
    g.append(arrow(150, 235, 210, 235, 'gray'))
    g.append(diamond(300, 235, 170, 100, 'purple', [('What is the', 'tb'), ('output?', 'tb')]))
    for y, lb, t, s, c, o in [(70, 'a label', 'BERT family', 'encoder-only', 'amber', 'classify · extract · search'),
                              (235, 'a rewrite', 'T5 / BART', 'encoder-decoder', 'purple', 'translate · summarize'),
                              (400, 'free text', 'GPT family', 'decoder-only', 'teal', 'chat · draft · reason')]:
        g.append(poly([(385, 235), (430, 235), (430, y), (480, y)], c))
        g.append(lab(430, y - 18 if y != 235 else 216, lb, c))
        g.append(box(480, y - 35, 160, 70, c, [(t, 'tb'), (s, 'ts')]))
        g.append(arrow(640, y, 680, y, c))
        g.append(T(690, y + 5, o, 'tr', 's', c))
    g.append(T(10, 520, 'At scale, GPT-style models can do all three when asked: convenient, but not always the cheapest or most stable choice.', 'ts', 's', 'gray'))
    return svg(''.join(g))


def m4_params():
    g = [T(10, 22, 'PARAMETERS FROM PUBLISHED SHAPES (768-WIDE LAYERS) · 3.4 NOTEBOOK', 'th', 's', 'gray')]
    rows = [('BERT-base', [(23.8, 'blue', 'emb'), (85.1, 'amber', 'encoder')], '≈ 109M'), ('GPT-2 small', [(39.4, 'blue', 'emb'), (85.1, 'teal', 'decoder')], '≈ 124M'),
            ('T5-base', [(24.7, 'blue', 'emb'), (85.1, 'amber', 'encoder'), (113.4, 'purple', 'decoder')], '≈ 223M')]
    for i, (n, parts, tot) in enumerate(rows):
        y = 60 + i * 70
        g.append(T(150, y + 26, n, 'tb', 'e'))
        x = 170
        for v, c, lb in parts:
            w = v * 2.3
            g.append(rect(x, y, round(w, 1), 40, c, rx=2, fill=col(c), op=0.85))
            if w > 50:
                g.append(T(x + w / 2, y + 25, f'{lb} {v}M', 'tmx', 'm', '#ffffff'))
            x += w + 2
        g.append(T(x + 8, y + 26, tot, 'tb', 's'))
    g.append(banner('CROSS-ATTENTION COSTS EXTRA', 'Each T5 decoder layer adds a second attention block that looks back at the encoder: 113.4M versus 85.1M for the same number of layers.', 'purple', y=290, h=100))
    g.append(card(10, 410, 820, 110, 'gray', 'Check your intuition', 'Published sizes are about 110M, 124M and 220M. GPT-3 has the same pattern at 12,288 wide and 96 layers: about 175B.', cls='tr'))
    return svg(''.join(g))


MODULES_A = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 3 explains how language models see text and how they are built. By the end, learners can trace text to vectors, name the three training objectives and families, explain tokenizers and scaling laws, and choose a base model for a regulated workload."),
        S(title='Phase 3 Map: 8 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump to any module'],
          notes="The order follows the chapters: text to vectors, contextual meaning, how models are trained, the families, tokenizers, scale and finally how to choose."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', '<b>Solid</b> arrows: forward flow', '<b>Dashed</b>: loops and look-backs', 'Numbers come from the <b>notebooks</b>'],
          notes="Same visual language as Phases 1 and 2, with colors tuned to language: blue for text, amber for vectors and models, teal for training."),
    ]),
    dict(id=1, name='Text to Vectors', c='blue', slides=[
        S(kind='overview', svg=ov(['Embeddings'], 'How does raw text become numbers a model can learn from?', [
            ('01.1', 'The pipeline', 'text, tokens, IDs, vectors', 'blue'), ('01.2', 'IDs vs embeddings', 'labels versus meaning', 'red'),
            ('01.3', 'Cosine similarity', 'meaning as geometry', 'purple'), ('01.4', 'Notebook results', 'loan, mortgage, heron', 'teal'),
            ('01.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Trace text to <b>vectors</b>', 'Explain why <b>IDs</b> carry no meaning', 'Explain the <b>distributional hypothesis</b>', 'Measure <b>cosine</b> similarity'],
          notes="Every model in the rest of the course starts with these two lookups. Errors here cannot be repaired later."),
        S(title='From Sentence to Vectors', svg=m1_pipe, acc='blue', bullets=['<b>Tokenize</b> the text', 'Look up <b>IDs</b>', 'Look up <b>vectors</b>', 'Unknown words → <b>ID 0</b>'],
          notes="The IDs on this slide are real, from the notebook's 82-word vocabulary. 'overdraft' was never seen, so it became ID 0, the unknown token."),
        S(title='IDs Are Labels; Embeddings Carry Meaning', svg=m1_onehot, acc='red', bullets=['IDs: <b>arbitrary</b>', 'One-hot: all pairs <b>0</b>', 'Embeddings: <b>learned</b>', 'loan ~ mortgage: <b>0.81</b>'],
          notes="Ask the room why 'bank = 7' cannot mean anything. Then show that one-hot vectors make every pair equally unrelated."),
        S(title='Cosine Similarity: Meaning as Geometry', svg=m1_cosine, acc='purple', bullets=['Same direction: <b>1</b>', 'Right angle: <b>0</b>', 'Opposite: <b>−1</b>', 'Ignores <b>length</b>'],
          notes="The picture is a 2-D sketch; real embeddings have hundreds of dimensions, but the angle idea is the same."),
        S(title='Notebook Results: Words That Keep Company', svg=m1_results, acc='teal', bullets=['loan ~ mortgage: <b>0.81</b>', 'doctor ~ nurse: <b>1.00</b>', 'loan ~ heron: <b>0.00</b>', 'One-hot: all <b>0.00</b>'],
          notes="Real numbers from the 3.1 notebook: co-occurrence counts, reweighted and compressed to 10 numbers per word. Nobody told it that loan and mortgage are related."),
        S(kind='anti', title='Module 1 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Assuming every word is in the vocabulary', 'Codes and new terms silently become unknown', 'Inspect how your tokenizer splits your domain text'),
            ('Treating similarity as truth', '“approved” and “declined” look alike', 'Test on near-opposites from your task'),
            ('Mixing vectors from different models', 'Search quality collapses after an upgrade', 'Re-embed everything when the model changes'),
            ('Skipping text normalization checks', 'Same term, different tokens and vectors', 'One shared preprocessing step for all text'),
            ('Embedding sensitive text unredacted', 'Personal data stored in a search index', 'Redact or de-identify before embedding')]),
          bullets=['Text → tokens → IDs → <b>vectors</b>', 'IDs are <b>labels</b>', 'Context gives <b>meaning</b>', 'Re-embed on <b>model change</b>'],
          notes="The last anti-pattern matters in healthcare and finance: vectors can leak the information they were computed from."),
    ]),
    dict(id=2, name='Contextual Embeddings', c='amber', slides=[
        S(kind='overview', svg=ov(['Contextual'], 'How are embeddings trained, and how do models handle a word with two meanings?', [
            ('02.1', 'Word2Vec', 'predict the neighbors', 'amber'), ('02.2', 'The “bank” problem', 'one vector, two meanings', 'red'),
            ('02.3', 'Static vs contextual', 'look up or compute', 'amber'), ('02.4', 'Notebook results', 'can we read the meaning?', 'teal'),
            ('02.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain <b>Word2Vec</b>', 'Explain the <b>static</b> blind spot', 'Describe <b>contextual</b> vectors', 'Choose between them'],
          notes="Words with several meanings are everywhere in regulated text. This module explains why modern models handle them and older ones did not."),
        S(title='Word2Vec: Learn by Predicting Neighbors', svg=m2_skipgram, acc='amber', bullets=['Predict <b>neighbors</b>', 'No <b>labels</b> needed', 'Similar neighbors → <b>similar vectors</b>', 'CBOW, GloVe: variants'],
          notes="Skip-gram turns the distributional hypothesis into a training task that gradient descent can optimize."),
        S(title='The “Bank” Problem', svg=m2_bank, acc='red', bullets=['One vector per <b>word</b>', 'Meanings <b>blur</b>', 'Neighbors: money <b>and</b> river', 'Close to <b>neither</b>'],
          notes="The neighbor list is real, from the 3.2 notebook. Ask learners for examples from their own domain: interest, discharge, cell."),
        S(title='Static versus Contextual', svg=m2_contextual, acc='amber', bullets=['Static: <b>look up</b>', 'Contextual: <b>compute</b>', 'ELMo, <b>BERT</b> (2018)', 'Default for <b>meaning</b>'],
          notes="The embedding models behind semantic search in Phase 6 are contextual encoders that output one vector per passage."),
        S(title='Notebook Results: Reading the Meaning', svg=m2_results, acc='teal', bullets=['Static: at best <b>67%</b>', 'Contextual: <b>80%</b>', 'On <b>unseen</b> patterns', 'Bigger models: <b>cleaner</b>'],
          notes="The 67% is what you get by giving every sentence the same answer, because the static vector never changes. The contextual vector from a tiny 2-layer encoder already does better."),
        S(kind='anti', title='Module 2 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Static vectors for meaning-sensitive tasks', '“No evidence of fracture” scored like “fracture”', 'Contextual encoders where sense or negation matters'),
            ('Raw token vectors used for search', 'Odd similarity scores', 'Models trained for sentence or passage embeddings'),
            ('Ignoring the embedding job’s cost', 'Re-encoding an archive takes days', 'Budget the one-off job; cache the results'),
            ('No domain check', 'General models miss domain senses', 'Test on your own ambiguous terms'),
            ('Silent embedding-model updates', 'Different documents surface without code changes', 'Version the embedding model; validate changes')]),
          bullets=['Word2Vec: <b>predict neighbors</b>', 'Static: <b>one vector</b>', 'Contextual: <b>per use</b>', 'Version the <b>embedder</b>'],
          notes="The last anti-pattern is a model-risk issue: an embedding update can change search results without any code change."),
    ]),
    dict(id=3, name='Training Objectives', c='teal', slides=[
        S(kind='overview', svg=ov(['Objectives'], 'What exactly are language models trained to do, and why does it matter?', [
            ('03.1', 'Three masks', 'who may see whom', 'teal'), ('03.2', 'Causal', 'predict the next token', 'teal'),
            ('03.3', 'Seq2seq', 'read, then write', 'purple'), ('03.4', 'Notebook results', 'fill versus continue', 'amber'),
            ('03.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Describe the <b>three objectives</b>', 'Explain why causal models <b>write</b>', 'Match objectives to <b>tasks</b>', 'Explain <b>training targets</b>'],
          notes="The training objective decides what a model is naturally good at, more than almost anything else."),
        S(title='Three Masks, Three Objectives', svg=m3_masks, acc='teal', bullets=['Causal: <b>left only</b>', 'Masked: <b>both sides</b>', 'Seq2seq: <b>both</b>, in two parts', 'Mask = <b>objective</b>'],
          notes="Point at the triangle: that is the causal mask from chapter 2.5. The full grid is BERT's view, with about 15% of tokens hidden."),
        S(title='Causal: Generation Is Prediction in a Loop', svg=m3_causal, acc='teal', bullets=['Predict the <b>next token</b>', 'Every token is a <b>target</b>', 'Append and <b>repeat</b>', 'Chapter 4.3: <b>sampling</b>'],
          notes="This is why GPT-style models write: generation is the training task, repeated."),
        S(title='Seq2seq: Read, Then Write', svg=m3_seq2seq, acc='purple', bullets=['<b>Encoder</b> reads both ways', '<b>Decoder</b> writes left to right', '<b>Cross-attention</b> looks back', 'Translate, <b>summarize</b>'],
          notes="The dashed purple arrow is cross-attention: each decoder layer looks back at the encoder's reading of the input."),
        S(title='Notebook Results: Fill or Continue', svg=m3_results, acc='amber', bullets=['Targets: <b>15,000</b> vs <b>2,700</b>', 'Masked fills: <b>100%</b>', 'Causal fills: <b>29%</b>', 'Only causal <b>writes</b>'],
          notes="Real results from the 3.3 notebook. The subject could only be inferred from words to its right, which a causal model cannot see."),
        S(kind='anti', title='Module 3 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Encoder-only model asked to generate', 'No sensible way to produce an answer', 'Causal or seq2seq models for generation'),
            ('Huge causal model for simple labels', 'High cost and latency at volume', 'Compare with a fine-tuned encoder'),
            ('Trusting fluent drafts', 'Invented details in reports and notes', 'Human review or automated checks (4.6)'),
            ('Wrong objective for the data', 'Weak results after costly training', 'Match the objective to the output shape'),
            ('Ignoring masking at inference', 'Train/serve mismatch in custom models', 'Test generation exactly as it will run')]),
          bullets=['Causal: <b>writes</b>', 'Masked: <b>understands</b>', 'Seq2seq: <b>transforms</b>', 'Match <b>objective to task</b>'],
          notes="The third anti-pattern returns throughout Phases 4 to 6: fluent is not the same as factual."),
    ]),
    dict(id=4, name='Model Families', c='teal', slides=[
        S(kind='overview', svg=ov(['Families'], 'What model families did the three objectives produce, and which fits your task?', [
            ('04.1', 'Three architectures', 'decoder, encoder, both', 'teal'), ('04.2', 'How they evolved', 'GPT, BERT, T5 lines', 'teal'),
            ('04.3', 'Which one?', 'choose by output', 'purple'), ('04.4', 'Counting parameters', '109M, 124M, 223M', 'amber'),
            ('04.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Name each family’s <b>architecture</b>', 'Describe their <b>evolution</b>', 'Know what each <b>cannot</b> do', 'Choose for a <b>task</b>'],
          notes="'Use an LLM' is not one decision. Each family fits a different job at a very different cost."),
        S(title='Three Families', svg=m4_three, acc='teal', bullets=['GPT: <b>decoder-only</b>', 'BERT: <b>encoder-only</b>', 'T5: <b>encoder-decoder</b>', 'Each from one <b>objective</b>'],
          notes="Each family follows directly from one of the three objectives in module 3."),
        S(title='How the Families Evolved', svg=m4_timeline, acc='teal', bullets=['GPT-2: <b>zero-shot</b>', 'GPT-3: <b>few-shot</b>', 'BERT line: <b>efficiency</b>', 'T5: <b>text-to-text</b>'],
          notes="The key lesson of the GPT line is that scale changed what a prompt alone can do, without fine-tuning."),
        S(title='Which Family Fits the Task?', svg=m4_choose, acc='purple', bullets=['A label: <b>BERT</b>', 'A rewrite: <b>T5 / BART</b>', 'Free text: <b>GPT</b>', 'Check <b>cost</b> at volume'],
          notes="Many teams now use one big chat model for everything. Convenient, but a fine-tuned encoder still wins many high-volume, fixed-label jobs."),
        S(title='Counting the Classics', svg=m4_params, acc='amber', bullets=['BERT-base ≈ <b>109M</b>', 'GPT-2 small ≈ <b>124M</b>', 'T5-base ≈ <b>223M</b>', 'Cross-attention <b>adds</b>'],
          notes="Computed in the 3.4 notebook from the published shapes, and checked by building the layers in PyTorch."),
        S(kind='anti', title='Module 4 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Biggest chat model by default', 'High cost per request for simple labels', 'Benchmark a fine-tuned encoder first'),
            ('Assuming prompted behavior is fixed', 'Results shift on a vendor update', 'Pin versions; re-run evaluations on change'),
            ('Ignoring cross-attention cost', 'Slow on long inputs', 'Measure latency on realistic lengths'),
            ('No task head validation', 'Encoder outputs mapped to wrong labels', 'Hold-out tests per label'),
            ('One family for every job', 'Over-spend or under-perform', 'Choose by output shape and volume')]),
          bullets=['Choose by <b>output</b>', 'Encoders for <b>volume</b>', 'Pin <b>versions</b>', 'Measure <b>latency</b>'],
          notes="The second anti-pattern is a model-risk management issue in finance: a prompted model has no fixed checkpoint to re-certify unless you pin it."),
    ]),
]

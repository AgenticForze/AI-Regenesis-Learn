"""Phase 4 deck — M00 intro, M01 generative vs discriminative, M02 families, M03 decoding, M04 multimodal."""
import math
from p_common import *


def TITLE_VIZ():
    g = []
    import random
    r = random.Random(3)
    for k in range(5):
        x = 60 + k * 170
        lvl = 1 - k / 4
        for _ in range(40):
            cx, cy = (x + 50 + r.gauss(0, 34 * lvl + 3), 150 + r.gauss(0, 34 * lvl + 3))
            if k == 4:
                cx, cy = x + 50 + r.gauss(0, 10) + (25 if r.random() > .5 else -25), 150 + r.gauss(0, 10)
            g.append(circ(round(cx, 1), round(cy, 1), 3, 'amber' if k == 4 else 'gray', fill=col('amber' if k == 4 else 'gray'), op=0.4 + 0.15 * k))
        if k < 4:
            g.append(arrow(x + 110, 150, x + 160, 150, 'teal'))
    g.append(T(10, 300, 'noise  →  denoise  →  denoise  →  …  →  a new sample', 'th', 's', 'gray'))
    return svg(''.join(g), '0 0 900 320')


def m0_map():
    mods = [('M01', 'What Is Generative AI', 'label vs create', 'amber'), ('M02', 'Model Families', 'GAN, VAE, diffusion, LLM', 'amber'),
            ('M03', 'Decoding', 'greedy, sampling, speculative', 'teal'), ('M04', 'Multimodal', 'image, video, speech', 'teal'),
            ('M05', 'Context & Cost', 'prefill, KV cache, price', 'gray'), ('M06', 'Hallucination', 'causes and defenses', 'purple'),
            ('M07', 'Responsible GenAI', 'safety, watermarks, provenance', 'purple'), ('M08', 'Wrap-up', 'recap and a mini project', 'amber'),
            ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=3, cls='ts')


def m0_legend():
    g = [T(10, 22, 'COLOR = WHAT A BOX IS', 'th', 's', 'gray')]
    rows = [('blue', 'Data', 'inputs, prompts, noise'), ('teal', 'Process', 'decoding, checks, steps'),
            ('amber', 'Model', 'generators, encoders, LLMs'), ('purple', 'Risk', 'failure modes, safety, decisions'), ('gray', 'Cost', 'compute, memory, money')]
    for i, (c, a, b) in enumerate(rows):
        y = 36 + i * 64
        g.append(box(10, y, 150, 50, c, [(a, 'tb')]))
        g.append(T(176, y + 22, a, 'tb'))
        g.append(T(176, y + 40, b, 'ts'))
    g.append(T(450, 22, 'SHAPES & LINES', 'th', 's', 'gray'))
    g.append(arrow(450, 61, 540, 61, 'teal'))
    g.append(T(560, 58, 'Forward flow', 'tb'))
    g.append(T(560, 76, 'data moves this way', 'ts'))
    g.append(arrow(450, 125, 540, 125, 'purple', dash=True))
    g.append(T(560, 122, 'Loop / repeat', 'tb'))
    g.append(T(560, 140, 'denoising steps, token loop', 'ts'))
    g.append(diamond(495, 189, 80, 46, 'purple', [('?', 'tb')]))
    g.append(T(560, 186, 'Decision', 'tb'))
    g.append(T(560, 204, 'a choice or a check', 'ts'))
    g.append(rect(10, 372, 820, 150, 'gray', fill='#ffffff'))
    g.append(T(26, 398, 'STATUS MARKS', 'th', 's', 'gray'))
    for i, (m, c, t) in enumerate([('✓', 'green', 'works / recommended'), ('✗', 'red', 'fails / anti-pattern'), ('⚠', 'amber', 'caveat'), ('→', 'teal', 'action')]):
        g.append(T(26 + i * 200, 446, m, 'tbig', 's', c))
        g.append(T(52 + i * 200, 445, t, 't'))
    g.append(T(26, 494, 'Numbers come from the Phase 4 notebooks unless marked “illustrative”.', 'tr'))
    return svg(''.join(g))


# ------------------------------------------------------------------ M01
def m1_two():
    return t_compare([
        dict(t='Discriminative', s='learns P(label | input)', c='teal', items=['→ Draws the boundary between classes', '✓ Simple, cheap, easy to validate', '✗ Cannot create new examples', '→ Fraud flags, diagnoses, routing'], foot=('NOTEBOOK ACCURACY', '96.8%')),
        dict(t='Generative', s='learns P(input)', c='amber', items=['→ Learns how the data is spread', '✓ Samples brand-new examples', '✓ Can also label via Bayes’ rule', '→ Text, images, synthetic data'], foot=('NOTEBOOK ACCURACY', '96.8%, and it can sample'))],
        banner=('KEEP DECISIONS DISCRIMINATIVE', 'Use generation where you need new content: drafts, summaries, synthetic data. Keep the decision itself in a model you can validate.', 'amber'))


def m1_density():
    return t_cards([
        ('EXPLICIT', 'Explicit density', ['Can score any example', 'Autoregressive LLMs: exact, token by token', 'VAEs: an approximation'], 'teal'),
        ('IMPLICIT', 'Implicit density', ['Can sample, cannot score', 'GANs', '→ Harder to evaluate directly'], 'purple'),
        ('TRILEMMA', 'Quality · diversity · speed', ['No family gets all three', 'GAN: fast, sharp, may collapse', 'VAE: fast, diverse, blurry', 'Diffusion: sharp, diverse, slow'], 'amber')], cols=3)


def m1_collapse():
    g = [T(10, 22, 'MODE COLLAPSE: REALISTIC SAMPLES, MISSING GROUPS · 4.1 NOTEBOOK', 'th', 's', 'gray')]
    def panel(x, title, c, a, b):
        out = [rect(x, 40, 260, 230, c, fill='#ffffff'), T(x + 130, 64, title, 'tb', 'm', c)]
        out.append(scatter(x + 80, 170, 14 if a else 0, 28, 3, c))
        out.append(scatter(x + 180, 170, 14 if b else 0, 28, 7, c))
        out.append(T(x + 80, 250, 'group A', 'ts', 'm'))
        out.append(T(x + 180, 250, 'group B', 'ts', 'm'))
        return ''.join(out)
    g.append(panel(10, 'Real data', 'blue', True, True))
    g.append(panel(290, 'Good generator', 'green', True, True))
    g.append(panel(570, 'Collapsed generator', 'red', True, False))
    sv, y = bars(10, 300, 230, 420, [('real data near group B', 50, 'blue', '50%'), ('good generator', 50, 'green', '50%'), ('collapsed generator', 0, 'red', '0%')], 60, bar_h=24, gap=10)
    g.append(sv)
    g.append(banner('CHECK COVERAGE, NOT LOOKS', 'Every collapsed sample is realistic. Compare group-by-group frequencies with real data before using synthetic data.', 'red', y=y + 8, h=80))
    return svg(''.join(g))


# ------------------------------------------------------------------ M02
def m2_four():
    return t_matrix([('How it generates', 'amber'), ('Strength', 'green'), ('Weakness', 'red')], [
        ('Autoregressive (LLM)', ['One token at a time', 'Exact probabilities; text and code', 'Sequential; can drift']),
        ('GAN', ['Generator vs critic; one pass', 'Fast and sharp', 'Unstable; mode collapse']),
        ('VAE', ['Decode a sampled code; one pass', 'Fast, covers the data', 'Blurry samples']),
        ('Diffusion', ['Remove noise over many steps', 'Sharp and diverse', 'Slow unless distilled'])],
        first_w=180, banner=('TODAY', 'Text is mostly autoregressive; images and video mostly diffusion. VAE-style encoders live on inside latent diffusion.', 'amber'))


def m2_diffusion():
    g = [T(10, 22, 'DIFFUSION: TRAIN TO PREDICT NOISE, GENERATE BY REMOVING IT', 'th', 's', 'amber')]
    import random
    r = random.Random(5)
    for k in range(5):
        x = 30 + k * 165
        spread = [4, 12, 24, 38, 52][k]
        g.append(rect(x, 50, 140, 120, 'gray', fill='#ffffff'))
        for _ in range(26):
            cx = x + 70 + r.gauss(0, spread) + (0 if spread > 30 else (22 if r.random() > .5 else -22))
            cy = 110 + r.gauss(0, spread * 0.8 + 3)
            cx = min(max(cx, x + 6), x + 134); cy = min(max(cy, 56), 164)
            g.append(circ(round(cx, 1), round(cy, 1), 3, 'amber', fill=col('amber'), op=0.7))
        g.append(T(x + 70, 190, ['data', 'step 25', 'step 50', 'step 75', 'pure noise'][k], 'ts', 'm'))
    g.append(arrow(40, 215, 790, 215, 'blue'))
    g.append(lab(415, 215, 'training: add noise, learn to predict it', 'blue'))
    g.append(arrow(790, 250, 40, 250, 'teal', dash=True))
    g.append(lab(415, 250, 'generation: start from noise, remove it step by step', 'teal'))
    g.append(card(10, 290, 400, 140, 'teal', 'Why it works well', ['Each step is a small, easy prediction', '✓ Sharp and diverse samples']))
    g.append(card(430, 290, 400, 140, 'red', 'The price', ['Tens to hundreds of network calls per sample', '→ Distillation and better samplers cut this']))
    return svg(''.join(g))


def m2_results():
    return t_matrix([('Clusters covered', 'blue'), ('Samples near a cluster', 'green'), ('Calls per sample', 'gray')], [
        ('GAN', ['8 of 8', '97%', '1']),
        ('VAE', ['8 of 8', '✗ 70% (blurry)', '1']),
        ('Diffusion', ['8 of 8', '92%', '✗ 100'])],
        first_w=170, banner=('8 CLUSTERS ON A RING · 4.2 NOTEBOOK', 'On this easy problem all three cover every cluster. The VAE smears samples between clusters; diffusion needs 100 calls. On real, high-dimensional data GANs are much harder to train.', 'amber'))


# ------------------------------------------------------------------ M03
def m3_step():
    return t_flow([
        ('1 · Scores', 'one per vocabulary token', 'amber'), ('2 · Temperature', 'sharpen or flatten', 'teal'), ('3 · Cut the tail', 'top-k or top-p', 'teal'), ('4 · Choose', 'greedy or sample', 'purple')],
        details=[['The model’s raw output'], ['Divide scores by T', 'Low T: confident'], ['Drop unlikely tokens', 'Top-p adapts its size'], ['Append the token', 'Repeat']],
        banner=('DECODING SETTINGS ARE CONFIGURATION', 'The same model extracts figures reliably or writes varied replies depending on these settings. Version them with the prompt and model.', 'teal'))


def m3_temp():
    g = [T(10, 22, '“THE LOAN WAS ___” · NEXT-TOKEN PROBABILITIES · 4.3 NOTEBOOK', 'th', 's', 'gray')]
    toks = ['approved', 'declined', 'pending', 'reviewed', 'escalated']
    sets = [('T = 0.5', [0.71, 0.22, 0.04, 0.02, 0.0], 'teal'), ('T = 1.0', [0.47, 0.26, 0.12, 0.08, 0.04], 'amber'), ('T = 1.5', [0.35, 0.23, 0.14, 0.11, 0.07], 'red')]
    for k, (name, ps, c) in enumerate(sets):
        x = 20 + k * 275
        g.append(T(x + 120, 54, name, 'tb', 'm', c))
        for i, (t, p) in enumerate(zip(toks, ps)):
            y = 70 + i * 34
            g.append(T(x + 80, y + 17, t, 'ts', 'e'))
            g.append(rect(x + 88, y + 4, max(2, round(p * 220, 1)), 18, c, rx=2, fill=col(c)))
            g.append(T(x + 94 + p * 220, y + 18, f'{p:.2f}', 'tmx', 's', c))
    g.append(card(10, 260, 260, 160, 'teal', 'Greedy', ['Always “approved”', '→ Extraction, labels'], cls='ts'))
    g.append(card(290, 260, 260, 160, 'amber', 'Top-3', ['approved, declined, pending'], cls='ts'))
    g.append(card(570, 260, 260, 160, 'purple', 'Top-p = 0.9', ['Keeps 4 tokens covering 92%', '→ Adapts to uncertainty'], cls='ts'))
    return svg(''.join(g))


def m3_repeat():
    return t_compare([
        dict(t='Greedy', s='always the top token', c='red', items=['“…was approved for a car loan and the bank reviewed the file . the client was approved for a car loan and the bank reviewed the file …”', '✗ Loops'], foot=('DISTINCT WORD PAIRS', '41%')),
        dict(t='Top-p sampling', s='p = 0.9', c='green', items=['“…called about a personal loan and the request was escalated . the customer was declined for an overdraft …”', '✓ Varied, mostly sensible'], foot=('DISTINCT WORD PAIRS', '73%'))],
        banner=('THE MOST LIKELY TEXT IS NOT HUMAN TEXT', 'Maximizing probability at every step produces bland loops. Sampling from a trimmed distribution reads more naturally. 4.3 notebook.', 'teal'))


def m3_spec():
    g = [T(10, 22, 'SPECULATIVE DECODING: DRAFT 4 TOKENS, CHECK IN ONE BIG CALL · 4.3 NOTEBOOK', 'th', 's', 'gray')]
    g.append(box(10, 50, 180, 60, 'teal', [('Small draft model', 'tb'), ('proposes 4 tokens', 'ts')]))
    g.append(arrow(190, 80, 250, 80, 'teal'))
    for i, (t, ok) in enumerate([('was', True), ('approved', True), ('for', True), ('two', False)]):
        g.append(box(250 + i * 95, 55, 85, 50, 'green' if ok else 'red', [(t, 'tm')]))
    g.append(arrow(630, 80, 690, 80, 'amber'))
    g.append(box(690, 50, 140, 60, 'amber', [('Big target model', 'tb'), ('checks all in 1 call', 'ts')]))
    g.append(T(420, 130, 'keep the agreeing prefix, plus one token from the target', 'ts', 'm', 'gray'))
    sv, y = bars(10, 160, 230, 440, [('plain decoding', 1.0, 'gray', '1.00 tokens per big call'), ('draft agrees 50%', 1.93, 'teal', '1.93'), ('draft agrees 70%', 2.76, 'teal', '2.76'), ('draft agrees 90%', 4.11, 'green', '4.11')], 4.5, bar_h=28, gap=12)
    g.append(sv)
    g.append(banner('FASTER, SAME OUTPUT', 'The accepted text follows exactly the big model’s distribution, so validated behavior does not change. Speed depends on how often the draft agrees.', 'teal', y=y + 10, h=90))
    return svg(''.join(g))


# ------------------------------------------------------------------ M04
def m4_t2i():
    return t_flow([
        ('Prompt', 'text encoder', 'blue'), ('Noise', 'compressed latent', 'gray'), ('Denoise', 'cross-attends to prompt', 'amber'), ('Guidance', 'with vs without prompt', 'purple'), ('Image', 'decode to pixels', 'green')],
        details=[['Embeddings for each word'], ['Cheaper than pixels'], ['Each region reads', 'the relevant words'], ['Push towards', 'the difference'], ['Many steps later']],
        banner=('TEXT-TO-IMAGE IN ONE LINE', 'A diffusion model removes noise while attending to the prompt, steered by classifier-free guidance.', 'amber'))


def m4_cfg():
    g = [T(10, 22, 'PROMPT = WHICH OF 8 CLUSTERS · SAMPLES LANDING IN THE REQUESTED ONE · 4.4 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 220, 460, [('w = 0 (prompt ignored)', 10, 'red', '10%'), ('w = 1', 100, 'green', '100%'), ('w = 3', 100, 'green', '100%'), ('w = 6', 100, 'green', '100%')], 100, bar_h=32, gap=16)
    g.append(sv)
    g.append(card(10, y + 10, 400, 170, 'purple', 'How guidance works', ['Train with the prompt dropped 20% of the time', 'At generation: unconditional + w × (conditional − unconditional)']))
    g.append(card(430, y + 10, 400, 170, 'amber', 'In real image models', ['Richer prompts need larger w', '⚠ Too high: over-saturated, less varied']))
    return svg(''.join(g))


def m4_speech():
    g = [T(10, 22, 'SPEECH AS TOKENS: A CODEC TURNS AUDIO INTO STREAMS OF DISCRETE TOKENS', 'th', 's', 'teal')]
    g.append(box(10, 60, 150, 60, 'blue', [('Text', 'tb'), ('what to say', 'ts')]))
    g.append(arrow(160, 90, 220, 90, 'teal'))
    g.append(box(220, 60, 200, 60, 'amber', [('Autoregressive model', 'tb'), ('predicts audio tokens', 'ts')]))
    g.append(arrow(420, 90, 480, 90, 'teal'))
    g.append(box(480, 60, 150, 60, 'gray', [('Codec decoder', 'tb'), ('tokens → sound', 'ts')]))
    g.append(arrow(630, 90, 690, 90, 'teal'))
    g.append(box(690, 60, 140, 60, 'green', [('Speech', 'tb')]))
    g.append(box(220, 150, 200, 50, 'red', [('Voice prompt', 'tb'), ('a few seconds can clone', 'ts')], fill=None))
    g.append(arrow(320, 150, 320, 122, 'red', dash=True))
    sv, y = bars(10, 240, 230, 440, [('codec A: 75 frames × 8 streams', 36000, 'purple', '36,000 tokens per minute'), ('codec B: 50 × 4', 12000, 'teal', '12,000'), ('codec C: 12.5 × 8', 6000, 'teal', '6,000')], 36000, bar_h=28, gap=14)
    g.append(sv)
    g.append(T(10, y + 16, 'Illustrative codecs · 4.4 notebook. A minute of text is only a few hundred tokens.', 'ts', 's', 'gray'))
    return svg(''.join(g))


MODULES_A = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 4 explains how generative AI produces content and how to keep it trustworthy. By the end, learners can tell generative from discriminative jobs, compare the model families, set decoding sensibly, reason about context cost, and design defenses against hallucination and misuse."),
        S(title='Phase 4 Map: 8 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump to any module'],
          notes="The arc: what generates, how output is chosen, what it costs, and how to keep it safe."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', '<b>Solid</b> arrows: forward flow', '<b>Dashed</b>: loops and repeats', 'Numbers come from the <b>notebooks</b>'],
          notes="Same visual language as earlier phases. Purple marks risk, which matters more in this phase than any before."),
    ]),
    dict(id=1, name='What Is Generative AI', c='amber', slides=[
        S(kind='overview', svg=ov(['Generative'], 'What makes a model generative, and when do you actually need one?', [
            ('01.1', 'Label vs create', 'discriminative vs generative', 'amber'), ('01.2', 'Density and trilemma', 'explicit, implicit, trade-offs', 'teal'),
            ('01.3', 'Mode collapse', 'realistic but incomplete', 'red'), ('01.4', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Tell <b>discriminative</b> from <b>generative</b>', 'Explain <b>sampling</b>', 'Know <b>explicit</b> vs <b>implicit</b>', 'Spot <b>mode collapse</b>'],
          notes="Many 'use generative AI' requests are really labeling jobs. This module helps learners tell the difference."),
        S(title='Label or Create?', svg=m1_two, acc='amber', bullets=['Discriminative: <b>boundary</b>', 'Generative: <b>shape</b>', 'Same accuracy: <b>96.8%</b>', 'Only one can <b>sample</b>'],
          notes="Real numbers from the 4.1 notebook. Both classify equally well here; only the generative model can create new synthetic customers."),
        S(title='Density and the Trilemma', svg=m1_density, acc='teal', bullets=['Explicit: <b>can score</b>', 'Implicit: <b>only samples</b>', 'Quality, diversity, <b>speed</b>', 'Pick <b>two</b>'],
          notes="The trilemma frames the next module: each family gives up one of the three."),
        S(title='Mode Collapse', svg=m1_collapse, acc='red', bullets=['Real: <b>50%</b> near B', 'Good: <b>50%</b>', 'Collapsed: <b>0%</b>', 'Measure <b>coverage</b>'],
          notes="From the 4.1 notebook. A fraud model trained on the collapsed synthetic data would never see group B."),
        S(kind='anti', title='Module 1 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Generative model making the decision', 'Hard-to-validate fraud or diagnosis calls', 'Keep the decision discriminative'),
            ('Trusting synthetic data by eye', 'A customer group missing from training', 'Measure coverage group by group'),
            ('Synthetic data without privacy checks', 'Real records leak into “synthetic” ones', 'Test for memorized records'),
            ('One family for every job', 'Slow or blurry output where it hurts', 'Choose with the trilemma in mind'),
            ('No label on synthetic data', 'Synthetic records mistaken for real', 'Tag and track synthetic data')]),
          bullets=['Decide <b>discriminatively</b>', 'Check <b>coverage</b>', 'Check <b>privacy</b>', '<b>Label</b> synthetic data'],
          notes="The third anti-pattern matters in healthcare: generators can memorize and reproduce real patient records."),
    ]),
    dict(id=2, name='Model Families', c='amber', slides=[
        S(kind='overview', svg=ov(['Families'], 'How do autoregressive models, GANs, VAEs and diffusion models generate, and how do they differ?', [
            ('02.1', 'Four families', 'how each generates', 'amber'), ('02.2', 'Diffusion', 'add noise, remove noise', 'teal'),
            ('02.3', 'Notebook results', '8 clusters on a ring', 'green'), ('02.4', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Describe the <b>four families</b>', 'Explain <b>diffusion</b>', 'Place each on the <b>trilemma</b>', 'Know each <b>failure mode</b>'],
          notes="Each family fails differently, which tells you what to test."),
        S(title='Four Families at a Glance', svg=m2_four, acc='amber', bullets=['LLMs: <b>token by token</b>', 'GANs: <b>forger vs detective</b>', 'VAEs: <b>compress, rebuild</b>', 'Diffusion: <b>denoise</b>'],
          notes="Autoregressive models dominate text; diffusion dominates images and video."),
        S(title='How Diffusion Works', svg=m2_diffusion, acc='teal', bullets=['Train: <b>add noise</b>', 'Learn to <b>predict</b> it', 'Generate: <b>remove</b> it', 'Many <b>steps</b>'],
          notes="The picture is a sketch. Each step is a small prediction, which is why diffusion is stable and high quality, and also why it is slow."),
        S(title='Notebook Results: 8 Clusters', svg=m2_results, acc='green', bullets=['All cover <b>8 of 8</b>', 'VAE: <b>70%</b> sharp', 'Diffusion: <b>100</b> calls', 'GAN: <b>1</b> call'],
          notes="Real numbers from the 4.2 notebook. Be honest with learners: on this easy problem the GAN did well. Its weaknesses show on real, high-dimensional data."),
        S(kind='anti', title='Module 2 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('No tail checks on synthetic data', 'Stress tests miss rare, costly events', 'Compare rare-event rates with real data'),
            ('Ignoring sampling cost', 'Generator too slow for its use', 'Measure steps per sample; distill'),
            ('Judging quality by a demo', 'Blur or gaps found after launch', 'Quantitative quality and coverage metrics'),
            ('Unstable GAN training unmonitored', 'Silent collapse mid-training', 'Track diversity during training'),
            ('Wrong family for the modality', 'Poor results, wasted effort', 'Follow the field’s defaults first')]),
          bullets=['Know each <b>failure mode</b>', 'Check <b>tails</b>', 'Measure <b>speed</b>', 'Use <b>metrics</b>'],
          notes="Tail checks matter most for financial synthetic data, where rare events drive risk."),
    ]),
    dict(id=3, name='Decoding', c='teal', slides=[
        S(kind='overview', svg=ov(['Decoding'], 'How does a language model turn probabilities into text, and which settings fit which job?', [
            ('03.1', 'One decoding step', 'scores to a token', 'teal'), ('03.2', 'Temperature and cut-offs', 'top-k, top-p', 'amber'),
            ('03.3', 'Repetition', 'greedy vs sampling', 'red'), ('03.4', 'Speculative decoding', 'faster, same output', 'green'),
            ('03.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain <b>decoding</b>', 'Use <b>temperature</b>, top-k, top-p', 'Match settings to <b>tasks</b>', 'Explain <b>speculative</b> decoding'],
          notes="These few settings change behavior dramatically and belong in your validated configuration."),
        S(title='One Step of Decoding', svg=m3_step, acc='teal', bullets=['<b>Scores</b> for every token', '<b>Temperature</b>', '<b>Cut</b> the tail', '<b>Choose</b> and repeat'],
          notes="Walk through each step with the loan example on the next slide."),
        S(title='Temperature and Cut-offs', svg=m3_temp, acc='amber', bullets=['T 0.5: approved <b>0.71</b>', 'T 1.0: <b>0.47</b>', 'T 1.5: <b>0.35</b>', 'Top-p keeps <b>4</b>'],
          notes="Real numbers from the 4.3 notebook. Low temperature concentrates probability on the top token; high temperature spreads it out."),
        S(title='Greedy Loops; Sampling Varies', svg=m3_repeat, acc='red', bullets=['Greedy: <b>41%</b> distinct', 'Top-p: <b>73%</b>', 'Greedy for <b>extraction</b>', 'Sampling for <b>writing</b>'],
          notes="Generated by the notebook's small model trained on loan-officer notes."),
        S(title='Speculative Decoding', svg=m3_spec, acc='green', bullets=['Draft <b>proposes</b>', 'Target <b>checks</b>', 'Up to <b>4.11</b> tokens per call', '<b>Same</b> distribution'],
          notes="Simulated in the 4.3 notebook. Because the output distribution is unchanged, adopting speculative decoding is a performance change, not a behavior change."),
        S(kind='anti', title='Module 3 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Sampling for extraction', 'Different figures on different runs', 'Greedy (temperature 0) for extraction'),
            ('High temperature for factual text', 'More invented details', 'Low temperature where facts matter'),
            ('Untracked decoding settings', 'Behavior changes after a “small tweak”', 'Version settings with prompt and model'),
            ('Beam search for open-ended writing', 'Bland, repetitive text', 'Top-p sampling at moderate temperature'),
            ('No max-length limit', 'Runaway outputs and costs', 'Set token limits per use case')]),
          bullets=['Greedy for <b>extraction</b>', 'Top-p for <b>writing</b>', '<b>Version</b> settings', 'Limit <b>length</b>'],
          notes="The first anti-pattern is common in document-processing pilots and breaks reproducibility for auditors."),
    ]),
    dict(id=4, name='Multimodal', c='teal', slides=[
        S(kind='overview', svg=ov(['Multimodal'], 'How does generative AI produce images, video and speech, and what new risks come with it?', [
            ('04.1', 'Text-to-image', 'diffusion + cross-attention', 'amber'), ('04.2', 'Guidance', 'following the prompt', 'purple'),
            ('04.3', 'Speech as tokens', 'codecs and cloning', 'teal'), ('04.4', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain <b>text-to-image</b>', 'Explain <b>guidance</b>', 'Describe <b>video</b> and <b>speech</b>', 'Name the new <b>risks</b>'],
          notes="The same families from module 2, applied to new kinds of data, with new failure modes."),
        S(title='Text-to-Image', svg=m4_t2i, acc='amber', bullets=['Encode the <b>prompt</b>', 'Denoise a <b>latent</b>', '<b>Cross-attention</b>', '<b>Guidance</b>'],
          notes="Video extends the same idea over time, treating a clip as spacetime patches denoised together."),
        S(title='Classifier-Free Guidance', svg=m4_cfg, acc='purple', bullets=['w = 0: <b>10%</b>', 'w ≥ 1: <b>100%</b>', 'Drop prompt in <b>training</b>', 'Too high: <b>less variety</b>'],
          notes="Real numbers from the 4.4 notebook's tiny conditional diffusion model, where the prompt is a cluster number."),
        S(title='Speech as Tokens', svg=m4_speech, acc='teal', bullets=['Codec → <b>tokens</b>', 'Predict like <b>words</b>', '<b>36,000</b> tokens/min', 'Voice <b>cloning</b> risk'],
          notes="Codec settings are illustrative. The control point: a few seconds of voice can be enough to imitate someone, so voice alone should not authenticate."),
        S(kind='anti', title='Module 4 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Unlabeled synthetic media', 'Generated images taken as real', 'Label and attach provenance (4.7)'),
            ('Voice as proof of identity', 'Cloned voices pass authentication', 'Add factors a clone cannot supply'),
            ('No domain review of media', 'Mispronounced drug names, wrong anatomy', 'Expert review before use'),
            ('Ignoring generation cost', 'Video budgets blow up', 'Price by resolution, length and steps'),
            ('Rights not checked', 'Likeness or style disputes', 'Clear consent and usage rights')]),
          bullets=['<b>Label</b> media', 'Voice ≠ <b>identity</b>', 'Expert <b>review</b>', 'Check <b>rights</b>'],
          notes="The voice-authentication anti-pattern is an active fraud vector against banks and telecoms."),
    ]),
]

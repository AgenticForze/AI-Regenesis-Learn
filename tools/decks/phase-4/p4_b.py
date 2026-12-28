"""Phase 4 deck — M05 context, M06 hallucination, M07 responsible GenAI, M08 wrap-up."""
from p_common import *


# ------------------------------------------------------------------ M05 context
def m5_flow():
    return t_flow([
        ('Long prompt', 'history + documents', 'blue'), ('Prefill', 'grows with length²', 'gray'), ('KV cache', 'grows per token', 'amber'), ('Decode', 'reads whole cache', 'gray'), ('The bill', 'tokens × price', 'red')],
        details=[['Every token counts', 'Input and output share', 'the window'], ['All tokens attend', 'to all others'], ['Keys and values', 'for every layer'], ['Memory-speed bound'], ['Plus latency']],
        banner=('LONG CONTEXT IS NEVER FREE', 'It raises cost, memory and latency at once, and details in the middle get missed. Retrieval (Phase 6) often beats stuffing everything in.', 'gray'))


def m5_quad():
    g = [T(10, 22, 'ATTENTION TIME ON A LAPTOP CPU · 4.5 NOTEBOOK', 'th', 's', 'gray')]
    g.append(linechart(80, 50, 500, 280, ['512', '1,024', '2,048'], [('ms per call', [2.2, 8.1, 32.6], 'red', False)],
                       ymin=0, ymax=35, yticks=[0, 10, 20, 30], ylabel='milliseconds', xlabel='prompt tokens →', legend=False))
    g.append(card(610, 50, 220, 280, 'purple', 'Read it', ['2× tokens → about 4× time', '512 → 2,048: 14.7× slower', '→ FlashAttention cuts memory traffic, not the square'], cls='ts'))
    g.append(banner('PREFILL IS QUADRATIC', 'Every prompt token is compared with every other. Your own timings will differ; the shape will not.', 'red', y=390, h=90))
    return svg(''.join(g))


def m5_kv():
    g = [T(10, 22, 'KV-CACHE MEMORY, 7B-CLASS SHAPE (32 LAYERS, 32 × 128 HEADS, 16-BIT) · 4.5 NOTEBOOK', 'th', 's', 'gray')]
    rows = [('4,000 tokens', 2.1, 0.5), ('32,000 tokens', 16.8, 4.2), ('128,000 tokens', 67.1, 16.8)]
    y = 56
    for n, full, gqa in rows:
        g.append(T(10, y + 16, n, 'tb'))
        g.append(rect(170, y, round(full * 8, 1), 22, 'red', rx=2, fill=col('red')))
        g.append(T(178 + full * 8, y + 16, f'{full} GB full', 'tmx', 's', 'red'))
        g.append(rect(170, y + 26, round(gqa * 8, 1), 22, 'green', rx=2, fill=col('green')))
        g.append(T(178 + gqa * 8, y + 42, f'{gqa} GB grouped-query', 'tmx', 's', 'green'))
        y += 74
    g.append(line(170 + 14 * 8, 46, 170 + 14 * 8, y - 10, 'amber', dash=True))
    g.append(lab(170 + 14 * 8, y - 2, '14 GB = the 16-bit weights', 'amber'))
    g.append(card(10, 300, 400, 130, 'amber', '524 KB per token', ['Every token adds keys and values in every layer']))
    g.append(card(430, 300, 400, 130, 'green', 'Grouped-query attention', ['8 shared key/value heads → 4× smaller cache']))
    return svg(''.join(g))


def m5_cost():
    g = [T(10, 22, 'A 30-TURN CONVERSATION THAT RESENDS ITS HISTORY (ILLUSTRATIVE PRICES) · 4.5 NOTEBOOK', 'th', 's', 'gray')]
    g.append(linechart(80, 50, 500, 260, ['1', '10', '20', '30'], [('cost of this turn ($)', [0.011, 0.0231, 0.0366, 0.0501], 'red', False)],
                       ymin=0, ymax=0.06, yticks=[0, 0.02, 0.04, 0.06], ylabel='$ per turn', xlabel='turn →', legend=False))
    g.append(card(610, 50, 220, 260, 'purple', 'Totals', ['Turn 1: $0.011', 'Turn 30: $0.050', 'Whole chat: $0.92', '→ Same short question each time'], cls='ts'))
    g.append(banner('KEEP CONTEXT FLAT', 'Summarize or trim old turns, cache stable prefixes where supported, and retrieve only what is relevant.', 'gray', y=370, h=90))
    return svg(''.join(g))


# ------------------------------------------------------------------ M06 hallucination
def m6_types():
    return t_compare([
        dict(t='Intrinsic', s='contradicts the source', c='red', items=['Source: “no early repayment”', 'Summary: “early repayment allowed”', '→ Caught by checking against the source'], foot=('CHECK', 'claim vs source')),
        dict(t='Extrinsic', s='not supported by the source', c='purple', items=['Summary adds “see clause 14.2”', 'Not in the source; may or may not be true', '→ Require citations for every claim'], foot=('CHECK', 'is there any support?'))],
        banner=('FLUENT AND CONFIDENT EITHER WAY', 'Hallucinations sound exactly like correct answers, which is why casual review misses them.', 'red'))


def m6_why():
    g = [T(10, 22, 'WHY SOME HALLUCINATION IS UNAVOIDABLE · 4.6 NOTEBOOK', 'th', 's', 'gray')]
    g.append(card(10, 40, 400, 200, 'purple', 'The floor: rare facts', ['100,000 mentions of facts', '21.1% of mentions are one-offs', '→ A calibrated model is wrong about that often on such facts (Kalai & Vempala)']))
    g.append(T(430, 60, 'The incentive: a 25% chance the guess is right', 'tb'))
    rows = [('right 1 · wrong 0 · abstain 0', 0.25, 'guess wins'), ('right 1 · wrong −1 · abstain 0', -0.50, 'abstain wins')]
    for i, (n, v, w) in enumerate(rows):
        y = 80 + i * 80
        g.append(T(430, y + 14, n, 'tr'))
        c = 'red' if v > 0 else 'green'
        g.append(box(430, y + 22, 180, 40, c, [(f'guess {v:+.2f}', 'tm')]))
        g.append(box(620, y + 22, 100, 40, 'gray', [('abstain 0', 'tm')], fill='#ffffff'))
        g.append(T(730, y + 47, w, 'ts', 's', c))
    g.append(banner('BENCHMARKS TEACH GUESSING', 'When a wrong answer costs nothing, any chance of being right beats “I don’t know”. Reward abstention, and plan for a floor that better data cannot remove.', 'purple', y=280, h=110))
    return svg(''.join(g))


def m6_consist():
    g = [T(10, 22, 'SELF-CONSISTENCY: ASK 5 TIMES, FLAG LOW AGREEMENT · 200 SIMULATED QUESTIONS · 4.6 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 56, 260, 400, [('answers wrong overall', 28, 'red', '28%'), ('answers flagged (< 3 of 5 agree)', 26, 'amber', '26%'),
                                   ('wrong answers caught by the flag', 69, 'green', '69%'), ('wrong among unflagged answers', 12, 'red', '12%')], 100, bar_h=30, gap=14)
    g.append(sv)
    g.append(card(10, y + 10, 400, 150, 'green', 'Cheap and useful', ['No ground truth needed', '→ Route flagged answers to a person']))
    g.append(card(430, y + 10, 400, 150, 'red', 'Not enough alone', ['A model can be consistently wrong', '→ Combine with grounding and verification']))
    return svg(''.join(g))


def m6_defense():
    return t_flow([
        ('Question', 'may touch rare facts', 'blue'), ('Retrieve', 'ground in sources', 'teal'), ('Draft', 'cite every claim', 'amber'), ('Check', 'consistency, claims', 'purple'), ('Release or escalate', 'abstain if unsure', 'green')],
        details=[['Long-tail questions', 'are the riskiest'], ['Phase 6'], ['Uncited claims', 'stand out'], ['Second prompt, tool', 'or person'], ['Human review where', 'stakes are high']],
        banner=('LAYERS, NOT A SINGLE FIX', 'No technique removes hallucination. Grounding, verification, consistency and abstention together reduce it to a level you can manage.', 'purple'))


# ------------------------------------------------------------------ M07 responsible
def m7_layers():
    return t_cards([
        ('SAFETY', 'Content safety', ['Red-team before launch', 'Moderate prompts and outputs at runtime', '→ Stops harm'], 'red'),
        ('WATERMARK', 'Watermarking', ['Hidden statistical signal', 'Survives copying', '⚠ Weakened by editing'], 'amber'),
        ('PROVENANCE', 'Provenance (C2PA)', ['Signed record of origin and edits', 'Tampering breaks the signature', '⚠ Can be stripped'], 'teal')], cols=3,
        banner=('NONE IS ENOUGH ALONE', 'Each layer covers gaps in the others. Regulations such as the EU AI Act increasingly expect disclosure and labeling of AI-generated content.', 'purple'))


def m7_wm():
    g = [T(10, 22, 'GREEN-LIST WATERMARK: DETECTION z-SCORE ON 200-TOKEN TEXTS (FLAG ABOVE 4) · 4.7 NOTEBOOK', 'th', 's', 'gray')]
    items = [('not watermarked', 0.2, 'gray'), ('watermarked', 11.0, 'green'), ('20% of tokens edited', 7.1, 'green'), ('40% edited', 4.4, 'amber'), ('60% edited', 1.9, 'red')]
    for i, (n, z, c) in enumerate(items):
        y = 56 + i * 44
        g.append(T(230, y + 20, n, 'tr', 'e'))
        g.append(rect(240, y + 4, max(2, round(z * 40, 1)), 26, c, rx=2, fill=col(c)))
        g.append(T(248 + z * 40, y + 22, f'z = {z:+.1f}', 'tmx', 's', c))
    g.append(line(240 + 4 * 40, 50, 240 + 4 * 40, 280, 'red', dash=True))
    g.append(lab(240 + 4 * 40, 290, 'threshold 4', 'red'))
    g.append(card(10, 320, 400, 140, 'amber', 'How it works', ['The previous token seeds a secret green half of the vocabulary', 'Generation favors green tokens']))
    g.append(card(430, 320, 400, 140, 'red', 'Its limit', ['Edits replace green tokens', '60% edited: missed']))
    return svg(''.join(g))


def m7_prov():
    g = [T(10, 22, 'PROVENANCE: A SIGNED MANIFEST TRAVELS WITH THE CONTENT · 4.7 NOTEBOOK', 'th', 's', 'teal')]
    g.append(box(10, 60, 200, 70, 'blue', [('Content', 'tb'), ('report image', 'ts')]))
    g.append(arrow(210, 95, 270, 95, 'teal'))
    g.append(box(270, 60, 220, 70, 'teal', [('Sign manifest', 'tb'), ('who, which model, which edits', 'ts')]))
    g.append(arrow(490, 95, 550, 95, 'teal'))
    g.append(box(550, 60, 280, 70, 'gray', [('Published with manifest', 'tb')]))
    for i, (t, s, c) in enumerate([('Original', '✓ verifies', 'green'), ('One phrase edited', '✗ signature fails', 'red'), ('Manifest stripped', '? origin unknown', 'amber')]):
        x = 10 + i * 280
        g.append(box(x, 180, 260, 80, c, [(t, 'tb'), (s, 'tr')]))
    g.append(banner('PROOF OF ORIGIN, NOT OF TRUTH', 'A valid manifest shows who made the content and how. It does not show the content is accurate, and missing records prove nothing.', 'teal', y=300, h=100))
    return svg(''.join(g))


# ------------------------------------------------------------------ M08
def m8_recap():
    return t_cards([
        ('4.1', 'Label or create', 'Keep decisions discriminative; check coverage', 'amber'),
        ('4.2', 'Four families', 'Each fails differently: drift, collapse, blur, slowness', 'amber'),
        ('4.3', 'Decoding is configuration', 'Greedy to extract, top-p to write', 'teal'),
        ('4.4', 'Beyond text', 'Diffusion + guidance; speech as tokens', 'teal'),
        ('4.5', 'Context costs', 'Quadratic prefill, growing KV cache', 'gray'),
        ('4.6', 'Hallucination', 'Unavoidable floor; layer defenses', 'purple'),
        ('4.7', 'Trust layers', 'Safety, watermark, provenance', 'purple')], cols=4, cls='ts')


def m8_project():
    return t_flow([
        ('1 · Use case', 'e.g. policy Q&A', 'blue'), ('2 · Decoding', 'settings per task', 'teal'), ('3 · Context budget', 'tokens and cost', 'gray'),
        ('4 · Hallucination tests', 'long-tail questions', 'purple'), ('5 · Safety layers', 'moderation, labels', 'red')],
        details=[['One page: users, risks'], ['Extraction vs writing'], ['Cost per request', 'at expected volume'], ['Grounding, abstention', 'Consistency flag'], ['Red-team findings', 'as tests']],
        banner=('MINI PROJECT · ABOUT 3 HOURS', 'Deliver a one-page generation design: decoding settings, context budget, hallucination tests and safety layers for one real use case.', 'amber'))


def m8_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the seven Colab notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 5: Prompt Engineering', ['Prompting patterns, structured outputs, tool calling, evaluation', 'Builds on modules 3, 5 and 6'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter’s folded section has the formal details and sources'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Tell generative from discriminative jobs, compare the families, set decoding, budget context, and design defenses against hallucination and misuse.', 'green'))


MODULES_B = [
    dict(id=5, name='Context & Cost', c='gray', slides=[
        S(kind='overview', svg=ov(['Context'], 'What does long context really cost, and when should you retrieve instead?', [
            ('05.1', 'Where it costs', 'prefill, cache, decode', 'gray'), ('05.2', 'Quadratic prefill', 'notebook timings', 'red'),
            ('05.3', 'KV-cache memory', 'and grouped-query attention', 'amber'), ('05.4', 'Conversation cost', 'turn by turn', 'purple'),
            ('05.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Tell <b>prefill</b> from <b>decode</b>', 'Estimate <b>KV-cache</b> memory', 'Price a <b>conversation</b>', 'Know when to <b>retrieve</b>'],
          notes="Context size is one of the biggest levers on cost and latency in any LLM application."),
        S(title='Where Long Context Costs You', svg=m5_flow, acc='gray', bullets=['<b>Prefill</b>: length²', '<b>KV cache</b>: per token', '<b>Decode</b>: memory-bound', 'You pay <b>per token</b>'],
          notes="Point at the banner: retrieval often gives better answers for less, which is the subject of Phase 6."),
        S(title='Prefill Is Quadratic', svg=m5_quad, acc='red', bullets=['512: <b>2.2 ms</b>', '1,024: <b>8.1 ms</b>', '2,048: <b>32.6 ms</b>', '2× → <b>4×</b>'],
          notes="Real timings from the 4.5 notebook on a laptop CPU. Absolute numbers vary by machine; the square-law shape does not."),
        S(title='KV-Cache Memory', svg=m5_kv, acc='amber', bullets=['<b>524 KB</b> per token', '128k: <b>67 GB</b>', 'Bigger than the <b>weights</b>', 'GQA: <b>4×</b> smaller'],
          notes="Computed in the 4.5 notebook. Multiply by the number of concurrent users to see why long-context serving is memory-hungry."),
        S(title='The Cost of a Long Conversation', svg=m5_cost, acc='purple', bullets=['Turn 1: <b>$0.011</b>', 'Turn 30: <b>$0.050</b>', 'Whole chat: <b>$0.92</b>', 'Keep context <b>flat</b>'],
          notes="Illustrative prices. Each turn resends the whole history, so the same short question costs more as the chat grows."),
        S(kind='anti', title='Module 5 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Stuffing whole documents in', 'Slow, costly answers that still miss details', 'Retrieve relevant passages (Phase 6)'),
            ('Key fact in the middle', 'The model overlooks it', 'Put critical content at start or end; test'),
            ('Unbounded history', 'Cost per turn keeps rising', 'Summarize or trim; cache stable prefixes'),
            ('Trusting advertised window size', 'Quality drops long before the limit', 'Test accuracy at your real lengths'),
            ('No per-request cost tracking', 'Budget surprises at month end', 'Log tokens and cost per request')]),
          bullets=['Retrieve, don’t <b>stuff</b>', 'Mind the <b>middle</b>', 'Trim <b>history</b>', 'Track <b>cost</b>'],
          notes="The fourth anti-pattern: a model may accept 1M tokens but use them far less reliably than 10k."),
    ]),
    dict(id=6, name='Hallucination', c='purple', slides=[
        S(kind='overview', svg=ov(['Hallucination'], 'Why do models state false things with confidence, and how do you defend against it?', [
            ('06.1', 'Two kinds', 'intrinsic and extrinsic', 'red'), ('06.2', 'Why it happens', 'the floor and the incentive', 'purple'),
            ('06.3', 'Self-consistency', 'a cheap detector', 'green'), ('06.4', 'Layered defense', 'ground, verify, abstain', 'teal'),
            ('06.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Define <b>hallucination</b>', 'Explain the <b>floor</b>', 'Explain the <b>incentive</b>', 'Design <b>defenses</b>'],
          notes="In regulated work, a confident fabrication is an incident. This module is about designing for it."),
        S(title='Intrinsic and Extrinsic', svg=m6_types, acc='red', bullets=['Intrinsic: <b>contradicts</b>', 'Extrinsic: <b>unsupported</b>', 'Both sound <b>confident</b>', 'Require <b>citations</b>'],
          notes="Ask learners for an example of each from their own domain."),
        S(title='Why It Happens', svg=m6_why, acc='purple', bullets=['Rare facts: <b>21.1%</b> one-offs', 'A <b>floor</b> data cannot remove', 'Grading rewards <b>guessing</b>', 'Reward <b>abstention</b>'],
          notes="Numbers from the 4.6 notebook. The floor argument is from Kalai and Vempala; the incentive argument is from recent work on how evaluations score abstention."),
        S(title='Self-Consistency', svg=m6_consist, acc='green', bullets=['Ask <b>5 times</b>', 'Flag <b>low agreement</b>', 'Catches <b>69%</b> of errors', 'Not <b>all</b>'],
          notes="Simulated in the 4.6 notebook. Consistent errors still slip through, so this is one layer, not a solution."),
        S(title='A Layered Defense', svg=m6_defense, acc='teal', bullets=['<b>Ground</b> in sources', '<b>Cite</b> claims', '<b>Check</b> before release', '<b>Abstain</b> or escalate'],
          notes="Each layer catches what the others miss. This pipeline reappears in Phase 6 as retrieval-augmented generation."),
        S(kind='anti', title='Module 6 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Trusting fluency', 'Fake citations and figures pass review', 'Require sources; verify citations automatically'),
            ('Testing only common cases', 'Wrong on rare products or conditions', 'Over-sample the long tail in evaluation'),
            ('No way to say “I don’t know”', 'The system always answers', 'Allow abstention; route to a person'),
            ('High temperature for facts', 'More invented details', 'Low temperature for factual tasks'),
            ('One-off evaluation', 'Regressions after model changes', 'Re-run hallucination tests on every change')]),
          bullets=['Design <b>for</b> hallucination', 'Test the <b>tail</b>', 'Allow <b>abstention</b>', 'Re-test on <b>change</b>'],
          notes="The first anti-pattern caused real incidents: lawyers and analysts submitting fabricated citations."),
    ]),
    dict(id=7, name='Responsible GenAI', c='purple', slides=[
        S(kind='overview', svg=ov(['Responsible'], 'How do you keep generated content safe, identifiable and traceable?', [
            ('07.1', 'Three layers', 'safety, watermark, provenance', 'purple'), ('07.2', 'Watermarking', 'and how edits weaken it', 'amber'),
            ('07.3', 'Provenance', 'signed records', 'teal'), ('07.4', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Describe <b>content safety</b>', 'Explain <b>watermarking</b>', 'Explain <b>provenance</b>', 'Combine all <b>three</b>'],
          notes="This module sets the responsible-AI baseline that later phases build on, including governance in Phase 15."),
        S(title='Three Layers of Trust', svg=m7_layers, acc='purple', bullets=['<b>Safety</b>: stop harm', '<b>Watermark</b>: mark AI content', '<b>Provenance</b>: prove origin', 'Use <b>all three</b>'],
          notes="Each layer has a gap that another covers."),
        S(title='Watermarks Under Attack', svg=m7_wm, acc='amber', bullets=['Plain: z <b>+0.2</b>', 'Marked: z <b>+11.0</b>', '40% edited: <b>+4.4</b>', '60% edited: <b>missed</b>'],
          notes="Real results from the 4.7 notebook's green-list watermark on a stand-in model."),
        S(title='Provenance: A Signed Record', svg=m7_prov, acc='teal', bullets=['Original: <b>verifies</b>', 'Edited: <b>fails</b>', 'Stripped: <b>unknown</b>', 'Origin ≠ <b>truth</b>'],
          notes="The notebook uses an HMAC as a stand-in for C2PA's public-key signatures; the behavior is the same."),
        S(kind='anti', title='Module 7 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Relying on one layer', 'Edited or stripped content evades checks', 'Combine safety, watermark and provenance'),
            ('Moderating only inputs', 'Harmful replies to innocent prompts', 'Screen outputs too'),
            ('One-off red-teaming', 'New failures after a model change', 'Turn findings into regression tests'),
            ('Treating detection as proof', 'False accusations from weak signals', 'Use thresholds and human review'),
            ('No disclosure', 'Regulatory and trust breaches', 'Label AI-generated content clearly')]),
          bullets=['<b>Layer</b> defenses', 'Screen <b>outputs</b>', 'Red-team <b>continuously</b>', '<b>Disclose</b>'],
          notes="The fourth anti-pattern matters for HR and education settings, where detectors have produced false accusations."),
    ]),
    dict(id=8, name='Wrap-up', c='amber', slides=[
        S(title='Phase 4 in One Slide', svg=m8_recap, acc='amber', bullets=['Seven chapters, <b>seven ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>prompting</b>'],
          notes="Ask learners to cover the cards and explain one idea per chapter to a neighbor."),
        S(title='Mini Project: A Generation Design', svg=m8_project, acc='amber', bullets=['Pick a <b>use case</b>', 'Set <b>decoding</b>', 'Budget <b>context</b>', 'Test and <b>protect</b>'],
          notes="The deliverable is a design note an architecture or risk review can approve."),
        S(title='What’s Next', svg=m8_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 5</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'],
          notes="Phase 5 turns these foundations into practical prompting and application patterns."),
    ]),
]

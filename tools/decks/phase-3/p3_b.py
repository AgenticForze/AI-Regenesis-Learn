"""Phase 3 deck — M05 tokenizers, M06 scaling, M07 choosing a model, M08 wrap-up."""
from p_common import *


# ------------------------------------------------------------------ M05 tokenizers
def m5_why():
    return t_compare([
        dict(t='Whole words', s='one token per word', c='red', items=['✓ Short sequences', '✗ Unseen words become unknown', '✗ Huge vocabulary'], foot=('“repayments”', 'unknown')),
        dict(t='Characters', s='one token per letter', c='gray', items=['✓ Nothing is ever unknown', '✗ Very long sequences', '✗ Little meaning per token'], foot=('“repayments”', '10 tokens')),
        dict(t='Subwords', s='common words whole, rare ones in pieces', c='green', items=['✓ Nothing unknown', '✓ Short for common words', '→ BPE, WordPiece, Unigram'], foot=('“repayments”', 're · pay · m · en · t · s'))],
        banner=('THE BUILDING-BLOCK IDEA', 'Keep common words as single blocks and build rare ones from smaller, common pieces. Every modern LLM tokenizer works this way.', 'amber'))


def m5_bpe():
    g = [T(10, 22, 'BPE: REPEATEDLY MERGE THE MOST FREQUENT NEIGHBORING PAIR', 'th', 's', 'amber')]
    steps = [('start', ['t', 'h', 'e', '</w>']), ('merge 1: e + </w>', ['t', 'h', 'e</w>']), ('merge 2: t + h', ['th', 'e</w>']), ('merge 3: th + e</w>', ['the</w>'])]
    for i, (lbl, toks) in enumerate(steps):
        y = 50 + i * 72
        g.append(T(10, y + 30, lbl, 'tr'))
        x = 250
        for t in toks:
            w = 30 + 12 * len(t)
            g.append(box(x, y + 8, w, 36, 'amber' if len(t) > 1 else 'blue', [(t, 'tm')], fill=None if len(t) > 1 else '#ffffff'))
            x += w + 8
        if i < 3:
            g.append(arrow(270, y + 46, 270, y + 78, 'gray'))
    g.append(card(560, 50, 270, 270, 'teal', 'From the 3.5 notebook', ['The first merges learned from the text were exactly these: e + end-of-word, th, then the whole word “the”', '→ Commonest pieces first'], cls='ts'))
    g.append(banner('THE MERGE LIST IS THE TOKENIZER', 'Training records an ordered list of merges. Encoding new text applies the same merges in the same order. Byte-level BPE (GPT models) starts from bytes, so any input works.', 'amber', y=350, h=120))
    return svg(''.join(g))


def m5_algos():
    return t_matrix([('BPE', 'amber'), ('WordPiece', 'teal'), ('Unigram (SentencePiece)', 'purple')], [
        ('Direction', ['Bottom-up: merge', 'Bottom-up: merge', 'Top-down: prune']),
        ('Picks by', ['Most frequent pair', 'Biggest likelihood gain', 'Smallest loss when removed']),
        ('Spaces', ['Pre-split (byte-level in GPT)', 'Pre-split; “##” marks word pieces', 'Treated as a character (▁)']),
        ('Used by', ['GPT family, many LLMs', 'BERT family', 'T5, mT5, many multilingual models'])],
        first_w=150, banner=('SENTENCEPIECE IS A FRAMEWORK', 'It needs no language-specific word splitting and the text can be restored exactly. Inside it you can run BPE or Unigram.', 'purple'))


def m5_tradeoff():
    g = [T(10, 22, 'MORE MERGES → BIGGER VOCABULARY → FEWER TOKENS PER WORD · 3.5 NOTEBOOK', 'th', 's', 'gray')]
    g.append(linechart(80, 50, 500, 280, ['0', '20', '60', '120', '250'], [('tokens per word', [5.84, 3.56, 2.36, 1.50, 1.00], 'amber', False)],
                       ymin=0, ymax=6, yticks=[0, 2, 4, 6], ylabel='tokens per word', xlabel='merges learned →', legend=False))
    g.append(card(610, 50, 220, 280, 'purple', 'Vocabulary size', ['0 merges: 23', '60 merges: 83', '250 merges: 193', '→ Real LLMs: 30,000 to 200,000+'], cls='ts'))
    g.append(banner('THE TRADE-OFF', 'A bigger vocabulary shortens sequences but enlarges the embedding table and leaves rare tokens with little training.', 'amber', y=390, h=100))
    return svg(''.join(g))


def m5_langs():
    g = [T(10, 22, 'SAME SENTENCE, TOKENIZER TRAINED ONLY ON ENGLISH · 3.5 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 220, 460, [('English (5 words)', 5, 'green', '5 tokens'), ('Spanish (5 words)', 20, 'amber', '20 tokens'), ('German (5 words)', 23, 'red', '23 tokens')], 25, bar_h=38, gap=22)
    g.append(sv)
    g.append(card(10, y + 10, 260, 150, 'gray', 'Cost', 'You pay per token: 4× the tokens, about 4× the price.', cls='ts'))
    g.append(card(290, y + 10, 260, 150, 'purple', 'Context', 'More tokens fill the context window faster.', cls='ts'))
    g.append(card(570, y + 10, 260, 150, 'red', 'Quality', 'Words shattered into letters carry less meaning.', cls='ts'))
    return svg(''.join(g))


# ------------------------------------------------------------------ M06 scaling
def m6_law():
    g = [T(10, 22, 'PREDICTED LOSS BY TRAINING COMPUTE · CHINCHILLA FORMULA · 3.6 NOTEBOOK', 'th', 's', 'gray')]
    g.append(linechart(80, 50, 520, 300, ['10²¹', '10²²', '10²³', '10²⁴', '10²⁵'],
                       [('best split of size and data', [2.329, 2.139, 2.005, 1.911, 1.845], 'green', False),
                        ('1B model, only more data', [2.340, 2.199, 2.126, 2.087, 2.066], 'red', True)],
                       ymin=1.8, ymax=2.4, yticks=[1.8, 2.0, 2.2, 2.4], ylabel='predicted loss (lower is better)', xlabel='training compute (operations) →', legend=False))
    for k, (n, c, d) in enumerate([('best split of size and data', 'green', False), ('1B model, only more data', 'red', True)]):
        g.append(line(100, 296 + k * 20, 124, 296 + k * 20, c, sw=2.4, dash=d))
        g.append(T(132, 300 + k * 20, n, 'tmx', 's', c))
    g.append(card(620, 50, 210, 300, 'purple', 'Read it', ['Smooth, predictable curves', '→ Plan big runs from small ones', 'A fixed-size model flattens out', '→ Grow size and data together'], cls='ts'))
    g.append(banner('KAPLAN 2020 · HOFFMANN 2022', 'Loss falls as a power law in parameters, data and compute over many orders of magnitude.', 'gray', y=400, h=90))
    return svg(''.join(g))


def m6_chin():
    return t_compare([
        dict(t='Gopher', s='280B parameters · 300B tokens', c='gray', items=['→ Built under “bigger is better”', '✗ Too big for its data', '→ Compute 5.0 × 10²³'], foot=('PREDICTED LOSS', '1.993')),
        dict(t='Chinchilla', s='70B parameters · 1.4T tokens', c='green', items=['→ 4× smaller, ~5× more data', '✓ Similar compute: 5.9 × 10²³', '✓ Better on most benchmarks'], foot=('PREDICTED LOSS', '1.937'))],
        banner=('GROW SIZE AND DATA TOGETHER', 'Rule of thumb from the paper: about 20 training tokens per parameter. The loss values come from the published formula in the 3.6 notebook.', 'green'))


def m6_past():
    return t_cards([
        ('TRAINING', 'Compute-optimal', ['Lowest loss for a fixed training budget', '→ About 20 tokens per parameter'], 'gray'),
        ('SERVING', 'Serving dominates at scale', ['Trained once, served millions of times (2.8)', '→ Smaller models cost less per request'], 'red'),
        ('2026', 'Train smaller, longer', ['Many models go far past 20 tokens per parameter', '✓ A bit more training, much cheaper serving'], 'green')], cols=3,
        banner=('OPTIMAL FOR WHOM?', 'Chinchilla optimizes the training bill. A product team pays the serving bill too, which is why small models trained on huge data are so capable today.', 'teal'))


def m6_emerge():
    g = [T(10, 22, 'A 5-DIGIT ANSWER: PER-DIGIT ACCURACY VS EXACT MATCH · 3.6 NOTEBOOK', 'th', 's', 'gray')]
    xl = ['10²⁰', '10²¹', '10²²', '10²³', '10²⁴', '10²⁵']
    g.append(linechart(80, 50, 520, 300, xl, [('per-digit accuracy', [0.0, 4, 25, 75, 96, 100], 'green', False), ('exact match (all 5 digits)', [0.0, 0.0, 0.1, 23.8, 83.4, 98.0], 'red', False)],
                       ymin=0, ymax=100, yticks=[0, 25, 50, 75, 100], ylabel='% correct', xlabel='compute →', legend=False))
    for k, (n, c) in enumerate([('per-digit accuracy', 'green'), ('exact match (all 5 digits)', 'red')]):
        g.append(line(100, 76 + k * 20, 124, 76 + k * 20, c, sw=2.4))
        g.append(T(132, 80 + k * 20, n, 'tmx', 's', c))
    g.append(card(620, 50, 210, 300, 'purple', 'Same model', ['Per-digit: rises steadily', 'Exact match: flat, then a jump', '→ “Emergence” can be in the ruler'], cls='ts'))
    g.append(banner('WEI 2022 · SCHAEFFER 2023', 'Some abilities seem to switch on at a scale threshold; some of that jump vanishes with a smoother metric. Track partial-credit metrics too.', 'red', y=400, h=100))
    return svg(''.join(g))


# ------------------------------------------------------------------ M07 choosing
def m7_open():
    return t_compare([
        dict(t='Closed (API only)', s='OpenAI, Anthropic, Google …', c='purple', items=['✓ Top capability, little to operate', '⚠ Data goes to the vendor (per contract)', '⚠ Vendor controls versions and retirement'], foot=('YOU RUN', 'API calls')),
        dict(t='Open-weight (self-host)', s='Qwen, DeepSeek, Kimi, GLM, Mistral, Llama, Gemma, gpt-oss …', c='teal', items=['✓ Data and versions stay with you', '⚠ You run, secure and scale it', '→ Largest are mixture-of-experts models'], foot=('YOU RUN', 'the whole serving stack'))],
        banner=('AS OF DECEMBER 2026', 'The names change every few months. The trade-off between control and convenience does not.', 'gray'))


def m7_license():
    g = [T(10, 22, '“OPEN” IS A SPECTRUM: READ THE ACTUAL LICENSE', 'th', 's', 'purple')]
    g.append(f'<defs><linearGradient id="lg3" x1="0" x2="1"><stop offset="0" stop-color="{col("purple")}"/><stop offset="1" stop-color="{col("green")}"/></linearGradient></defs>')
    g.append(rect(40, 70, 760, 16, 'gray', rx=8, fill='url(#lg3)', sw=0))
    pts = [(95, 'Closed', 'API only', 'purple'), (315, 'Conditional', 'community licenses, thresholds', 'amber'), (535, 'Permissive', 'Apache 2.0, MIT', 'teal'), (745, 'Open source', 'weights + data + code (OSI)', 'green')]
    for x, t, s, c in pts:
        g.append(circ(x, 78, 11, c, fill='#ffffff'))
        g.append(box(x - 85, 110, 170, 60, c, [(t, 'tb'), (s, 'ts')]))
    g.append(card(10, 210, 400, 190, 'amber', 'Open-weight ≠ open source', ['Most “open” models publish weights and inference code only', '✗ You cannot rebuild or fully audit training']))
    g.append(card(430, 210, 400, 190, 'red', 'Clauses to look for', ['Usage or user-count thresholds', 'Acceptable-use restrictions', 'Attribution and naming rules']))
    g.append(banner('RECORD IT', 'Store the license with the model’s documentation, and re-check it on every version upgrade.', 'purple', y=420, h=80))
    return svg(''.join(g))


def m7_sizes():
    g = [T(10, 22, 'SIZE CLASS IS A SEPARATE CHOICE FROM OPENNESS', 'th', 's', 'gray')]
    for i, (t, s, items, c) in enumerate([('Frontier', 'hundreds of B to trillions', ['Highest capability', 'Highest cost and latency'], 'purple'),
                                         ('Mid-size', 'tens of billions', ['Strong for most business tasks', 'Practical to self-host'], 'teal'),
                                         ('Small', 'a few billion or less', ['Fast and cheap', 'Runs on a laptop or device'], 'green')]):
        g.append(card(10 + i * 280, 40, 260, 160, c, t + ' · ' + s, items, cls='ts'))
    g.append(T(10, 240, 'Memory for the weights alone (weights only; serving also needs a KV cache, chapter 4.5) · 3.7 notebook', 'th', 's', 'gray'))
    sv, y = bars(10, 256, 220, 470, [('70B at 16-bit', 140, 'teal', '140 GB'), ('70B at 4-bit', 35, 'teal', '35 GB'), ('8B at 16-bit', 16, 'green', '16 GB'), ('8B at 4-bit', 4, 'green', '4 GB')], 140, bar_h=30, gap=14)
    g.append(sv)
    g.append(T(10, y + 20, 'A 1-trillion-parameter model needs about 500 GB even at 4-bit.', 'tr', 's', 'purple'))
    return svg(''.join(g))


def m7_process():
    return t_flow([
        ('1 · Requirements', 'residency, license, latency', 'purple'), ('2 · Filter', 'remove non-compliant', 'red'), ('3 · Test', 'your own evaluation set', 'teal'),
        ('4 · Cost & ops', 'per request, team skills', 'gray'), ('5 · Pick', 'smallest that passes', 'green')],
        details=[['Pass/fail, not trade-offs'], ['However good the model'], ['Leaderboards only to shortlist'], ['At your real volume'], ['Pin the version', 'Plan an exit']],
        banner=('THE PROCESS OUTLASTS THE RANKINGS', 'Models change every few months. A documented, requirements-first process lets you re-run the choice quickly and explain it to a risk review.', 'purple'))


def m7_bank():
    return t_matrix([('Self-host?', 'gray'), ('Quality (≥ 75)', 'teal'), ('Result', 'purple')], [
        ('Closed frontier API', ['✗ No', '95', '✗ Out: data may not leave']),
        ('Closed mid-size API', ['✗ No', '85', '✗ Out: data may not leave']),
        ('Open frontier MoE', ['✓ Yes', '90', 'Passes; ~500 GB at 4-bit']),
        ('Open mid-size (70B)', ['✓ Yes', '80', '✓ Pick: ~35 GB at 4-bit']),
        ('Open small (8B)', ['✓ Yes', '65', '✗ Out: below the bar'])],
        first_w=190, banner=('A BANK THAT CANNOT SEND DATA OUT', 'Scores and options are illustrative, from the 3.7 notebook. Compliance filtered first; then the smallest model that passed won.', 'purple'))


def m7_cost():
    g = [T(10, 22, 'MONTHLY COST AT 1,500 TOKENS PER REQUEST (ILLUSTRATIVE PRICES) · 3.7 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 58, '10,000 requests per day', 'tb'))
    sv, y = bars(10, 70, 230, 400, [('frontier API ($10 / M tokens)', 4500, 'purple', '$4,500'), ('mid-size API ($1 / M tokens)', 450, 'teal', '$450'), ('self-hosted mid-size server', 30000, 'gray', '$30,000')], 30000, bar_h=28, gap=12)
    g.append(sv)
    g.append(T(10, y + 16, '1,000,000 requests per day', 'tb'))
    sv, y = bars(10, y + 28, 230, 400, [('frontier API', 450000, 'purple', '$450,000'), ('mid-size API', 45000, 'teal', '$45,000'), ('self-hosted mid-size server', 30000, 'gray', '$30,000')], 450000, bar_h=28, gap=12)
    g.append(sv)
    g.append(banner('VOLUME DECIDES, UNLESS COMPLIANCE ALREADY DID', 'Here self-hosting beats the mid-size API only above about 670,000 requests a day. Replace these placeholders with real quotes.', 'gray', y=y + 14, h=90))
    return svg(''.join(g))


# ------------------------------------------------------------------ M08 wrap-up
def m8_recap():
    return t_cards([
        ('3.1', 'Text becomes vectors', 'Tokens → IDs → learned embeddings', 'blue'),
        ('3.2', 'Context changes meaning', 'Static: one vector; contextual: one per use', 'amber'),
        ('3.3', 'The objective decides', 'Causal writes, masked understands, seq2seq transforms', 'teal'),
        ('3.4', 'Three families', 'GPT, BERT, T5: choose by output', 'teal'),
        ('3.5', 'Tokens cost money', 'Subwords; rare words and languages cost more', 'amber'),
        ('3.6', 'Scale is predictable', 'Grow size and data; watch your metrics', 'gray'),
        ('3.7', 'Requirements first', 'Then your tests, then cost; plan an exit', 'purple')], cols=4, cls='ts')


def m8_project():
    return t_flow([
        ('1 · Pick a task', 'e.g. ticket routing', 'blue'), ('2 · Tokenize', 'count tokens, find bad splits', 'amber'), ('3 · Two families', 'encoder vs chat model', 'teal'),
        ('4 · Evaluate', 'your own test set', 'purple'), ('5 · Decide', 'requirements, cost, exit', 'gray')],
        details=[['50–200 labeled examples', 'From your domain'], ['Codes, names, languages'], ['Fine-tuned encoder', 'Prompted chat model'], ['Accuracy, cost per request', 'Latency'], ['One-page model choice record']],
        banner=('MINI PROJECT · ABOUT 3 HOURS', 'Deliver a one-page model choice record: task, requirements, candidates, test results, cost at expected volume, license and exit plan.', 'amber'))


def m8_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the seven Colab notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 4: Generative AI Foundations', ['Decoding, multimodal models, context windows, hallucination', 'Builds on modules 3, 5 and 6'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter’s folded section has the formal details and sources'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Trace text to vectors, explain how language models are trained, compare the families, reason about tokens and scale, and choose a base model.', 'green'))


MODULES_B = [
    dict(id=5, name='Tokenizers', c='amber', slides=[
        S(kind='overview', svg=ov(['Tokenizers'], 'How do tokenizers decide the pieces, and why does it matter for cost and quality?', [
            ('05.1', 'Why subwords', 'words vs characters vs pieces', 'amber'), ('05.2', 'BPE step by step', 'merge the top pair', 'amber'),
            ('05.3', 'Three algorithms', 'BPE, WordPiece, Unigram', 'purple'), ('05.4', 'The trade-off', 'vocabulary vs length', 'gray'),
            ('05.5', 'Other languages', 'why they cost more', 'red'), ('05.6', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain <b>subwords</b>', 'Describe <b>BPE</b>, WordPiece, Unigram', 'Explain the <b>trade-off</b>', 'Predict <b>token cost</b>'],
          notes="You pay for tokens and models have token limits. This module explains where the tokens come from."),
        S(title='Why Subwords?', svg=m5_why, acc='amber', bullets=['Words: <b>unknowns</b>', 'Characters: <b>too long</b>', 'Subwords: <b>both fixed</b>', 'Common words <b>whole</b>'],
          notes="The 'repayments' split on the right is real, from the 3.5 notebook's tokenizer after 120 merges."),
        S(title='BPE, One Merge at a Time', svg=m5_bpe, acc='amber', bullets=['Start from <b>characters</b>', 'Merge the <b>top pair</b>', '<b>Repeat</b> to target size', 'Merges = <b>tokenizer</b>'],
          notes="These are the actual first three merges the notebook learned. Common pieces come first, so 'the' becomes one token almost immediately."),
        S(title='BPE, WordPiece and Unigram', svg=m5_algos, acc='purple', bullets=['BPE: <b>frequency</b>', 'WordPiece: <b>likelihood</b>', 'Unigram: <b>prune</b>', 'SentencePiece: <b>framework</b>'],
          notes="The difference rarely shows to end users, but it shapes vocabulary size, sequence length and multilingual behavior."),
        S(title='Vocabulary Size versus Sequence Length', svg=m5_tradeoff, acc='gray', bullets=['0 merges: <b>5.84</b> per word', '250 merges: <b>1.00</b>', 'Bigger vocab, <b>shorter</b> text', 'But <b>rarer</b> tokens'],
          notes="Real values from the 3.5 notebook on its tiny corpus. The same curve shape holds for production tokenizers."),
        S(title='Other Languages Pay More', svg=m5_langs, acc='red', bullets=['English: <b>5</b> tokens', 'Spanish: <b>20</b>', 'German: <b>23</b>', 'Cost, context, <b>quality</b>'],
          notes="The tokenizer was trained only on English. Production tokenizers train on many languages to narrow this gap, but it rarely closes completely."),
        S(kind='anti', title='Module 5 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Estimating cost in words', 'Budgets off by 30% or more', 'Count with the model’s own tokenizer'),
            ('Assuming tokens survive a model change', 'Token-based limits and rules break', 'Re-test token-dependent logic on upgrade'),
            ('Ignoring how codes split', 'Tickers, drug names, error codes misread', 'Inspect splits; normalize key terms'),
            ('One-language testing', 'Quality and cost gaps for other languages', 'Test every supported language'),
            ('Silent truncation', 'Long inputs cut without warning', 'Check token counts before sending')]),
          bullets=['Subwords <b>everywhere</b>', 'Count <b>real tokens</b>', 'Inspect your <b>key terms</b>', 'Test every <b>language</b>'],
          notes="The second anti-pattern bites compliance teams: keyword rules written against one tokenizer can stop matching after a model upgrade."),
    ]),
    dict(id=6, name='Scaling Laws', c='gray', slides=[
        S(kind='overview', svg=ov(['Scaling'], 'How does quality grow with size, data and compute, and are sudden abilities real?', [
            ('06.1', 'Power laws', 'smooth, predictable curves', 'gray'), ('06.2', 'Chinchilla', 'grow size and data together', 'green'),
            ('06.3', 'Past optimal', 'why models train longer', 'teal'), ('06.4', 'Emergence', 'real, or in the ruler?', 'red'),
            ('06.5', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Explain a <b>scaling law</b>', 'Explain <b>Chinchilla</b>', 'Explain <b>training past optimal</b>', 'Spot a <b>metric artifact</b>'],
          notes="Scaling laws explain why labs build bigger models, why small models became so capable, and how to evaluate a model change."),
        S(title='Smooth, Predictable Curves', svg=m6_law, acc='gray', bullets=['Loss falls as a <b>power law</b>', 'Plan from <b>small runs</b>', 'Fixed size <b>flattens</b>', 'Grow <b>both</b>'],
          notes="Values from the published Chinchilla formula, computed in the 3.6 notebook. The red line keeps the model at 1B parameters and only adds data."),
        S(title='Gopher versus Chinchilla', svg=m6_chin, acc='green', bullets=['Gopher: <b>280B</b>, 0.3T tokens', 'Chinchilla: <b>70B</b>, 1.4T', 'Similar <b>compute</b>', 'Chinchilla <b>wins</b>'],
          notes="A model four times smaller, trained on nearly five times more data, beat the bigger one at similar compute. Many models of that era were undertrained."),
        S(title='Optimal for Whom?', svg=m6_past, acc='teal', bullets=['Chinchilla: <b>training</b> bill', 'Products pay <b>serving</b> too', 'Train <b>smaller, longer</b>', 'Hence capable <b>small</b> models'],
          notes="This connects to chapter 2.8: at scale, serving dominates lifetime cost."),
        S(title='Emergence, or a Measurement Artifact?', svg=m6_emerge, acc='red', bullets=['Per-digit: <b>steady</b>', 'Exact match: <b>sudden</b>', 'Same <b>model</b>', 'Track <b>partial credit</b>'],
          notes="At 50% per-digit accuracy, exact match on 5 digits is only 3.1%. The jump is in the ruler. Some abilities may still be genuinely threshold-like; the debate continues."),
        S(kind='anti', title='Module 6 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Bigger is always better value', 'Paying frontier prices for a mid-size task', 'Test the smallest candidate first'),
            ('Assuming a cheaper model keeps every skill', 'Multi-step tasks quietly fail', 'Full re-evaluation on every model change'),
            ('Only pass/fail metrics', 'Sudden “regressions” months in the making', 'Track partial-credit metrics too'),
            ('Too little domain data', 'A domain model that never converges', 'Budget data with the scaling rules'),
            ('Leaderboard extrapolation', 'Benchmarks unlike your task', 'Measure on your own evaluation set')]),
          bullets=['Scale is <b>predictable</b>', 'Size and data <b>together</b>', 'Re-evaluate on <b>change</b>', 'Use <b>smooth</b> metrics'],
          notes="The second and third anti-patterns are model-risk issues: they decide whether a capability loss is caught before or after customers see it."),
    ]),
    dict(id=7, name='Choosing a Model', c='purple', slides=[
        S(kind='overview', svg=ov(['Choosing'], 'How do you choose a base model you can defend to a risk review?', [
            ('07.1', 'Closed vs open', 'convenience vs control', 'purple'), ('07.2', 'Licenses', '“open” is a spectrum', 'amber'),
            ('07.3', 'Size classes', 'and the memory they need', 'gray'), ('07.4', 'The process', 'requirements first', 'purple'),
            ('07.5', 'A bank example', 'compliance decides', 'teal'), ('07.6', 'Cost by volume', 'API vs self-hosting', 'gray'),
            ('07.7', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]),
          bullets=['Compare <b>closed</b> and <b>open</b>', 'Read <b>licenses</b> properly', 'Choose a <b>size class</b>', 'Run a <b>requirements-first</b> choice'],
          notes="The landscape changes every few months. The process in this module does not."),
        S(title='Closed versus Open-Weight', svg=m7_open, acc='purple', bullets=['Closed: <b>API only</b>', 'Open-weight: <b>self-host</b>', 'Control vs <b>convenience</b>', 'Names <b>change</b>'],
          notes="Vendor names are as of December 2026. Expect them to change; the trade-off will not."),
        S(title='“Open” Is a Spectrum', svg=m7_license, acc='amber', bullets=['Open-weight ≠ <b>open source</b>', 'Permissive vs <b>conditional</b>', 'Look for <b>thresholds</b>', '<b>Record</b> the license'],
          notes="Have learners find the license of one open-weight model they know and list its conditions."),
        S(title='Size Classes and Memory', svg=m7_sizes, acc='gray', bullets=['Frontier, <b>mid-size</b>, small', '70B at 4-bit: <b>35 GB</b>', '8B at 4-bit: <b>4 GB</b>', 'Plus the <b>KV cache</b>'],
          notes="Memory numbers are parameters × bits ÷ 8, computed in the 3.7 notebook. Serving needs extra memory for the KV cache (chapter 4.5)."),
        S(title='A Requirements-First Process', svg=m7_process, acc='purple', bullets=['<b>Requirements</b> first', '<b>Filter</b>, then test', 'Then <b>cost</b>', '<b>Smallest</b> that passes'],
          notes="Hard requirements are pass/fail. Only models that pass go on to testing, and only models that meet the quality bar are compared on cost."),
        S(title='Worked Example: A Bank That Cannot Send Data Out', svg=m7_bank, acc='teal', bullets=['Residency rule: <b>APIs out</b>', 'Quality bar: <b>small out</b>', 'Pick: <b>open mid-size</b>', 'Smallest that <b>passes</b>'],
          notes="Illustrative options and scores from the 3.7 notebook. Point out that the 'best' model by quality was never in the running."),
        S(title='Cost by Volume', svg=m7_cost, acc='gray', bullets=['10k/day: <b>API</b> cheapest', '1M/day: <b>self-host</b> cheapest', 'Break-even ~<b>670k/day</b>', 'Use <b>real quotes</b>'],
          notes="Illustrative prices. The shape of the comparison is what matters: per-token pricing grows with volume; a server is a fixed monthly cost."),
        S(kind='anti', title='Module 7 · Top 5 Production Anti-Patterns', acc='red', svg=anti([
            ('Choosing from a leaderboard', 'Top model underperforms on your documents', 'Always test on your own evaluation set'),
            ('Treating “open” as “no restrictions”', 'License clause found late in legal review', 'Read and record the license before building'),
            ('One vendor, no exit plan', 'A retirement or outage stops a core workflow', 'Design for a swappable second model'),
            ('Ignoring operations cost', 'Self-hosting cheaper on paper, not in practice', 'Include staff, security and on-call'),
            ('Unpinned model versions', 'Behavior changes without a release', 'Pin versions; change through review')]),
          bullets=['Requirements <b>first</b>', 'Test on <b>your data</b>', 'Read the <b>license</b>', 'Plan an <b>exit</b>'],
          notes="Vendor concentration is a real regulatory concern in finance and healthcare: regulators increasingly ask how a critical workflow survives a vendor change."),
    ]),
    dict(id=8, name='Wrap-up', c='amber', slides=[
        S(title='Phase 3 in One Slide', svg=m8_recap, acc='amber', bullets=['Seven chapters, <b>seven ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>generative AI</b>'],
          notes="Ask learners to cover the cards and explain one idea per chapter to a neighbor."),
        S(title='Mini Project: Choose a Model for a Real Task', svg=m8_project, acc='amber', bullets=['Pick a <b>task</b>', 'Inspect <b>tokens</b>', 'Compare <b>two families</b>', 'Write the <b>choice record</b>'],
          notes="The deliverable is the kind of document a model-risk or architecture review asks for."),
        S(title='What’s Next', svg=m8_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 4</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'],
          notes="Phase 4 builds on causal generation (module 3), tokens (module 5) and cost (modules 6 and 7)."),
    ]),
]

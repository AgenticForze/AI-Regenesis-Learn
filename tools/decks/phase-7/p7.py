"""Phase 7 deck — fine-tuning and alignment (M00–M08)."""
from p_common import *
from helpers import mod, tp


def TITLE_VIZ():
    g = []
    g.append(box(20, 120, 180, 80, 'gray', [('Base model', 'tb'), ('frozen', 'ts')]))
    for i, (t, c) in enumerate([('adapter: trade notes', 'blue'), ('adapter: discharge notes', 'teal'), ('adapter: ticket triage', 'amber'), ('adapter: KYC summaries', 'purple')]):
        y = 20 + i * 75
        g.append(arrow(200, 160, 300, y + 25, c))
        g.append(box(300, y, 220, 50, c, [(t, 'tb')]))
        g.append(arrow(520, y + 25, 600, y + 25, c))
        g.append(box(600, y, 200, 50, 'green', [('evaluated · canary', 'ts')]))
    return svg(''.join(g), '0 0 820 330')


def m0_map():
    mods = [('M01', 'When to Fine-Tune', 'knowledge vs behavior', 'blue'), ('M02', 'Full vs PEFT', 'LoRA, QLoRA', 'blue'),
            ('M03', 'Alignment', 'SFT, RLHF, DPO, RLAIF', 'teal'), ('M04', 'Domain Adaptation', 'forgetting, replay', 'teal'),
            ('M05', 'Compression', 'quantize, prune, distill', 'purple'), ('M06', 'Evaluation', 'three checks', 'purple'),
            ('M07', 'Deployment', 'adapters, canaries', 'amber'), ('M08', 'Wrap-up', 'recap and a mini project', 'gray'),
            ('★', 'Every module', 'overview → deep dive → top 5 anti-patterns', 'red')]
    return t_cards(mods, cols=3, cls='ts')


def m0_legend():
    return t_cards([
        ('BLUE', 'Data', ['Training data, preferences'], 'blue'), ('TEAL', 'Process', ['Training, checks, rollout'], 'teal'),
        ('AMBER', 'Model / output', ['Models, adapters, results'], 'amber'), ('PURPLE', 'Risk / decision', ['Regressions, choices'], 'purple'),
        ('GRAY', 'Cost', ['Memory, money, time'], 'gray'), ('MARKS', 'Status', ['✓ works', '✗ fails', '⚠ caveat', '→ action'], 'red')], cols=3,
        banner=('NUMBERS', 'Figures come from the Phase 7 notebooks, where small models stand in for large ones so mechanics run on a CPU. Prices are illustrative.', 'gray'))


# M01
def m1_test():
    return t_compare([
        dict(t='Knowledge problem', s='the model lacks or misstates facts', c='teal', items=['→ Policies, rates, client facts', '✓ Retrieval: update and cite', '✗ Fine-tuned facts go stale'], foot=('TOOL', 'RAG (Phase 6)')),
        dict(t='Behavior problem', s='format, style, consistent judgment', c='blue', items=['→ Report formats, tone, narrow labels', '✓ Prompt first, then fine-tune', '✓ Short prompts at high volume'], foot=('TOOL', 'prompt, then fine-tune'))],
        banner=('THE SHARPEST TEST', 'Fine-tuning changes how a model responds far more reliably than what it knows.', 'blue'))


def m1_stale():
    return t_matrix([('2025 policy', 'gray'), ('2026 policy', 'purple')], [
        ('Fine-tuned model', ['✓ 6 of 6', '✗ 4 of 6 until retrained']),
        ('Lookup from current table', ['—', '✓ 6 of 6'])],
        first_w=230, banner=('FACTS IN WEIGHTS GO STALE', 'Two fee tiers changed; the fine-tuned model kept the old ones. 7.1 notebook.', 'purple'))


def m1_payback():
    g = [T(10, 22, 'FINE-TUNING TO DROP 2,500 EXAMPLE TOKENS PER CALL (ILLUSTRATIVE) · 7.1 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 220, 440, [('500 requests/day', 112, 'gray', '$112/month saved: never pays back'), ('5,000/day', 1125, 'amber', '$1,125/month: never'), ('50,000/day', 11250, 'green', '$11,250/month: 1.5 months')], 11250, bar_h=34, gap=18)
    g.append(sv)
    g.append(banner('VOLUME DECIDES', 'With $15,000 up front and $1,500 a month extra hosting, savings must exceed hosting before training pays back.', 'gray', y=y + 20, h=90))
    return svg(''.join(g))


# M02
def m2_lora():
    return t_flow([('Input x', '', 'blue'), ('Frozen W', 'pretrained', 'gray'), ('A: down to r', 'trained', 'teal'), ('B: back up', 'trained, starts at 0', 'teal'), ('Wx + BAx', 'merge or keep', 'amber')],
                  details=[['Same input'], ['Never updated'], ['Rank r = 4–64'], ['Correction starts', 'at zero'], ['Adapter or', 'merged weights']],
                  banner=('LOW-RANK UPDATES', 'LoRA trains two thin matrices per adapted layer: often well under 1% of a large model. QLoRA does the same on a 4-bit base.', 'blue'))


def m2_results():
    g = [T(10, 22, 'ADAPTING A PRETRAINED NETWORK TO A NEW LABELING TASK · 7.2 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 220, 440, [('full fine-tune (85,002 params)', 98.1, 'gray', '98.1%'), ('LoRA rank 1 (1,098)', 80.9, 'teal', '80.9%'), ('LoRA rank 4 (4,392)', 86.3, 'teal', '86.3%'), ('LoRA rank 8 (8,784)', 86.3, 'teal', '86.3%')], 100, bar_h=30, gap=14)
    g.append(sv)
    g.append(banner('A FRACTION OF THE PARAMETERS', 'On this tiny network full fine-tuning still wins; on large language models LoRA usually comes much closer because layers are far wider than the rank needed.', 'teal', y=y + 10, h=100))
    return svg(''.join(g))


def m2_choose():
    return t_matrix([('Full fine-tuning', 'gray'), ('LoRA / QLoRA', 'teal')], [
        ('Trains', ['Every weight', 'Small adapters']),
        ('Hardware', ['Multi-GPU for large models', '✓ Often a single GPU']),
        ('Per task', ['A full model copy', '✓ Tens of MB']),
        ('Use when', ['Adapters plateau; lots of data', '✓ Default starting point'])],
        first_w=150, banner=('START WITH LORA', 'Raise rank or add target layers if quality falls short; reach for full fine-tuning last.', 'blue'))


# M03
def m3_routes():
    return t_flow([('SFT model', 'follows instructions', 'amber'), ('Preferences', 'chosen vs rejected', 'blue'), ('RLHF', 'reward model + RL', 'purple'), ('DPO', 'direct on pairs', 'teal'), ('Aligned model', 'evaluate broadly', 'green')],
                  details=[['Instruction tuning', 'on good examples'], ['People or AI', 'with guidelines'], ['Powerful, complex', 'Reward hacking risk'], ['One loop', 'β limits drift'], ['Chapter 7.6']],
                  banner=('ALIGNMENT IS FINE-TUNING FOR PREFERENCES', 'InstructGPT: a 1.3B aligned model was preferred over a 175B unaligned one. Bigger is not the same as helpful.', 'teal'))


def m3_dpo():
    g = [T(10, 22, 'DPO ON A TOY POLICY WITH FOUR ANSWER STYLES (β = 0.5) · 7.3 NOTEBOOK', 'th', 's', 'gray')]
    g.append(linechart(80, 50, 500, 280, ['0', '100', '300'], [('concise + cites policy', [0.20, 0.97, 1.00], 'green', False), ('long and hedging', [0.39, 0.01, 0.0], 'red', False)],
                       ymin=0, ymax=1, yticks=[0, 0.5, 1], ylabel='probability', xlabel='training steps →', legend=False))
    for k, (n, c) in enumerate([('concise + cites policy', 'green'), ('long and hedging', 'red')]):
        g.append(line(100, 70 + k * 20, 124, 70 + k * 20, c, sw=2.4))
        g.append(T(132, 74 + k * 20, n, 'tmx', 's', c))
    g.append(card(610, 50, 220, 280, 'purple', 'KL from reference', ['step 0: 0.00', 'step 100: 1.56', 'step 300: 1.70', '→ Larger β keeps it closer'], cls='ts'))
    return svg(''.join(g))


def m3_rlaif():
    return t_cards([
        ('HUMAN', 'Human feedback', ['Gold standard', '⚠ Slow and costly', '→ Guidelines, agreement checks'], 'blue'),
        ('AI', 'AI feedback (RLAIF)', ['Scales cheaply', 'Guided by a constitution', '⚠ Inherits model biases'], 'teal'),
        ('BLEND', 'Blend', ['AI labels at scale', 'People spot-check', '→ Measure agreement'], 'green')], cols=3)


# M04
def m4_dapt():
    return t_flow([('General model', '', 'gray'), ('Domain text', 'unlabeled', 'blue'), ('Replay', 'general data', 'blue'), ('Train gently', 'low LR', 'teal'), ('Evaluate both', 'domain + general', 'purple')],
                  details=[['Strong reasoning,', 'weak jargon'], ['Filings, notes,', 'tickets'], ['Keeps old skills', 'in use'], ['Few steps'], ['Gains can hide', 'losses']],
                  banner=('DAPT AND TAPT', 'Further pretraining on domain and task text improves specialist performance (Gururangan et al., 2020). For changing facts, retrieval is cheaper.', 'teal'))


def m4_forget():
    g = [T(10, 22, 'TRAIN ON DOMAIN A, THEN CONTINUE ON DOMAIN B · ACCURACY ON A · 7.4 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 230, 440, [('after A only', 99.3, 'green', '99.3%'), ('then B only', 0.0, 'red', '0.0%'), ('B + 5% replay', 64.2, 'amber', '64.2%'), ('B + 20% replay', 93.7, 'green', '93.7%')], 100, bar_h=32, gap=14)
    g.append(sv)
    g.append(banner('CATASTROPHIC FORGETTING', 'New-only training erased the old skill. Replay kept most of it at a small cost on B (97.0% vs 98.9%).', 'red', y=y + 10, h=90))
    return svg(''.join(g))


def m4_guard():
    return t_cards([
        ('REPLAY', 'Mix in old data', ['5–20% general or earlier data'], 'blue'), ('RATE', 'Train gently', ['Lower learning rate, fewer steps'], 'teal'),
        ('ADAPTERS', 'Leave the base alone', ['LoRA keeps base weights intact'], 'amber'), ('EVAL', 'Re-test old skills', ['General suite after every run'], 'purple')], cols=2)


# M05
def m5_three():
    return t_compare([
        dict(t='Quantization', s='fewer bits per weight', c='blue', items=['✓ 8-bit nearly lossless', '✓ 4-bit often close', '✗ Too few bits: collapse'], foot=('SAVES', 'memory, speed')),
        dict(t='Pruning', s='remove small weights', c='teal', items=['✓ 50% often free', '⚠ Structured for real speed', '✗ 95%: collapse'], foot=('SAVES', 'size, compute')),
        dict(t='Distillation', s='small student imitates teacher', c='amber', items=['✓ Soft targets carry more', '✓ Teacher labels unlabeled data', '⚠ Needs a training run'], foot=('SAVES', 'everything, at once'))])


def m5_results():
    return t_matrix([('Accuracy', 'green'), ('Note', 'gray')], [
        ('Teacher (301k params)', ['97.6%', '32-bit, 1,204 KB']),
        ('8-bit / 4-bit weights', ['97.6% / 97.8%', '4× / 8× smaller']),
        ('2-bit weights', ['✗ 10.0%', 'past the cliff']),
        ('Prune 50% / 80% / 95%', ['98.9% / 89.1% / 31.9%', 'cliff near 80%']),
        ('Student 124× smaller', ['92.2% → 97.4% distilled', '200 labels vs teacher-labeled data'])],
        first_w=210, banner=('EVERY METHOD HAS A CLIFF', 'Step down and measure on the full evaluation set, including rare cases. 7.5 notebook.', 'purple'))


def m5_pipeline():
    return t_flow([('Teacher', 'accurate, slow', 'amber'), ('Distill', 'soft targets', 'teal'), ('Prune', 'structured', 'teal'), ('Quantize', '8 or 4 bit', 'teal'), ('Evaluate', 'incl. rare cases', 'purple')],
                  details=[['Meets the bar'], ['Lots of unlabeled', 'data helps'], ['Fine-tune briefly', 'after'], ['GPTQ, AWQ, etc.'], ['Rare cases', 'fail first']],
                  banner=('COMBINE, THEN CHECK', 'A common recipe: distill into a smaller architecture, prune, then quantize, with evaluation after each step.', 'teal'))


# M06
def m6_three():
    return t_cards([
        ('TASK', 'Target task', ['The metric you trained for', 'Held-out data'], 'blue'),
        ('GENERAL', 'General capability', ['Broad benchmarks or your own suite', 'Catches regressions'], 'teal'),
        ('SAFETY', 'Safety and fairness', ['Refusals, harm, bias by group'], 'purple')], cols=3,
        banner=('ALL THREE, EVERY TIME', 'Plus confidence intervals and a contamination check. The evaluation record is what a model-risk review approves.', 'purple'))


def m6_narrow():
    g = [T(10, 22, 'A NARROW FINE-TUNE (TELL 3s FROM 8s) · 7.6 NOTEBOOK', 'th', 's', 'gray')]
    g.append(T(10, 58, 'Target task', 'tb'))
    sv, y = bars(10, 70, 200, 460, [('base', 95.3, 'gray', '95.3%'), ('fine-tuned', 100.0, 'green', '100.0%')], 100, bar_h=28, gap=12)
    g.append(sv)
    g.append(T(10, y + 16, 'General capability (all digits)', 'tb'))
    sv, y = bars(10, y + 28, 200, 460, [('base', 97.8, 'gray', '97.8%'), ('fine-tuned', 20.4, 'red', '20.4%')], 100, bar_h=28, gap=12)
    g.append(sv)
    g.append(banner('A NARROW WIN HID A BROAD LOSS', 'The target metric alone would have approved a broken model.', 'red', y=y + 10, h=80))
    return svg(''.join(g))


def m6_stats():
    return t_matrix([('Accuracy', 'gray'), ('95% interval', 'purple')], [
        ('50 test cases', ['16.0%', '6.0% – 26.0%']),
        ('200 test cases', ['22.0%', '16.5% – 28.0%']),
        ('540 test cases', ['20.4%', '17.0% – 23.7%']),
        ('Contamination check', ['1 of 3 test items', 'shares 4 eight-word runs with training'])],
        first_w=190, banner=('REPORT UNCERTAINTY, REMOVE LEAKS', 'Small sets give wide intervals; leaked test items inflate scores. 7.6 notebook.', 'purple'))


# M07
def m7_memory():
    g = [T(10, 22, 'TWELVE FINE-TUNES OF AN 8B MODEL (16-BIT) · 7.7 NOTEBOOK', 'th', 's', 'gray')]
    sv, y = bars(10, 60, 240, 420, [('1 fine-tune, merged', 16, 'gray', '16 GB'), ('4 merged copies', 64, 'amber', '64 GB'), ('12 merged copies', 192, 'red', '192 GB'), ('1 base + 12 adapters', 16.4, 'green', '16.4 GB')], 192, bar_h=30, gap=14)
    g.append(sv)
    g.append(banner('SHARE THE BASE', 'Each rank-16 adapter is about 34 MB. Multi-adapter serving (such as S-LoRA) fits many fine-tunes on one GPU; merging is fastest for a single tenant.', 'amber', y=y + 10, h=100))
    return svg(''.join(g))


def m7_rollout():
    return t_flow([('Approved', 'passed 7.6', 'amber'), ('Shadow', 'copies, no impact', 'teal'), ('Canary', 'small share', 'teal'), ('Healthy?', 'errors, drift', 'purple'), ('Ramp or roll back', 'one switch', 'green')],
                  details=[['Live traffic', 'still differs'], ['Compare offline'], ['Real users,', 'few of them'], ['Alarms per', 'version'], ['Keep previous', 'version ready']],
                  banner=('STAGE EVERY ROLLOUT', 'Shadow finds problems with zero exposure; canaries confirm with real users; alarms trigger rollback.', 'teal'))


def m7_canary():
    return t_matrix([('Detected after', 'teal'), ('Requests to the bad model', 'red')], [
        ('1% canary', ['about 133 minutes', '443']), ('5% canary', ['about 27 minutes', '450']), ('25% canary', ['about 6 minutes', '500'])],
        first_w=170, banner=('BIGGER CANARIES LEARN FASTER', 'Error rate 2% → 4% at 20,000 requests an hour: total exposure stays similar; detection time changes a lot. 7.7 notebook.', 'teal'))


# M08
def m8_recap():
    return t_cards([
        ('7.1', 'Knowledge vs behavior', 'Retrieve facts; tune behavior', 'blue'), ('7.2', 'Start with LoRA', 'A fraction of the weights', 'blue'),
        ('7.3', 'Align to preferences', 'DPO is simpler than RLHF', 'teal'), ('7.4', 'Adapt without forgetting', 'Replay, low rates, adapters', 'teal'),
        ('7.5', 'Compress with care', 'Every method has a cliff', 'purple'), ('7.6', 'Three checks', 'Task, general, safety', 'purple'),
        ('7.7', 'Stage the rollout', 'Adapters, canaries, rollback', 'amber')], cols=4, cls='ts')


def m8_project():
    return t_flow([('1 · Decide', 'knowledge or behavior?', 'blue'), ('2 · LoRA', 'small adapter', 'teal'), ('3 · Evaluate', 'three checks', 'purple'), ('4 · Compress', 'if needed', 'teal'), ('5 · Roll out', 'shadow, canary', 'amber')],
                  details=[['Write the test result'], ['Version data', 'and adapter'], ['Intervals,', 'contamination'], ['Re-evaluate'], ['Rollback plan']],
                  banner=('MINI PROJECT · ABOUT 4 HOURS', 'Fine-tune a small open model with LoRA for one narrow format task and write a one-page model card with all three evaluation layers and a rollout plan.', 'amber'))


def m8_next():
    return t_cards([
        ('PRACTICE', 'Finish every chapter', ['Run the seven Colab notebooks', 'Score 4 of 5 on each quiz'], 'teal'),
        ('NEXT', 'Phase 8: Agents', ['What agents are, how they reason, use tools and remember'], 'amber'),
        ('REFERENCE', 'Go deeper on the site', ['Each chapter’s folded section has the formal details and sources'], 'gray')], cols=3,
        banner=('YOU CAN NOW', 'Decide when to fine-tune, adapt models efficiently, align them to preferences, compress, evaluate and ship them safely.', 'green'))


MODULES = [
    dict(id=0, name='Start Here', c='gray', slides=[
        S(kind='title', notes="Phase 7 covers customizing models: when it is worth it, how to do it efficiently, how to align and compress, and how to evaluate and ship safely."),
        S(title='Phase 7 Map: 8 Modules', svg=m0_map, acc='gray', bullets=['One module per <b>chapter</b>', 'Each opens with an <b>overview</b>', 'Each closes with <b>top 5 anti-patterns</b>', 'Press <b>M</b> to jump'], notes="The arc runs from the decision to fine-tune through to a staged rollout."),
        S(title='How to Read the Diagrams', svg=m0_legend, acc='gray', bullets=['<b>Color</b> says what a box is', 'Purple = <b>risk</b>', 'Numbers from <b>notebooks</b>', 'Prices are <b>illustrative</b>'], notes="Small models stand in for large ones so every mechanic runs on a CPU."),
    ]),
    mod(1, 'When to Fine-Tune', 'blue', 'Decide', 'Is this a knowledge problem or a behavior problem?',
        tp(1, [('The test', 'knowledge vs behavior', 'blue'), ('Stale facts', 'fine-tuned weights', 'purple'), ('Payback', 'by volume', 'gray')]),
        ['Apply the <b>test</b>', 'Know why facts go <b>stale</b>', 'Try <b>cheaper</b> options first', 'Model the <b>payback</b>'], "Fine-tuning projects are expensive and slow to undo; this module helps avoid the wrong ones.",
        [S(title='Knowledge or Behavior?', svg=m1_test, acc='blue', bullets=['Facts → <b>retrieval</b>', 'Format, style → <b>fine-tune</b>', 'Prompt <b>first</b>', 'Then decide'], notes="The sharpest test: fine-tuning changes how a model responds more than what it knows."),
         S(title='Facts in Weights Go Stale', svg=m1_stale, acc='purple', bullets=['2025: <b>6 of 6</b>', '2026: <b>4 of 6</b>', 'Lookup: <b>6 of 6</b>', 'Retrain to <b>update</b>'], notes="From the 7.1 notebook's tiny fee-tier model."),
         S(title='When a Format Fine-Tune Pays', svg=m1_payback, acc='gray', bullets=['500/day: <b>never</b>', '5,000/day: <b>never</b>', '50,000/day: <b>1.5 months</b>', 'Volume <b>decides</b>'], notes="Illustrative prices; the shape of the comparison is the point.")],
        [('Fine-tuning facts that change', 'Answers cite last quarter’s policy', 'Keep changing facts in retrieval'), ('Skipping the prompt', 'A costly project a prompt could replace', 'Exhaust prompting with an eval set'),
         ('Ignoring volume', 'A fine-tune that never pays back', 'Model cost by volume first'), ('Too few examples', 'Inconsistent behavior after training', 'Collect hundreds to thousands of good examples'),
         ('No baseline', 'No proof the fine-tune helped', 'Measure the prompted baseline first')],
        ['Knowledge → <b>RAG</b>', 'Behavior → <b>tune</b>', '<b>Prompt</b> first', 'Model <b>payback</b>'], "Always record the prompted baseline; without it you cannot show the fine-tune helped."),
    mod(2, 'Full vs PEFT', 'blue', 'PEFT', 'How do you fine-tune efficiently, and when is full fine-tuning still worth it?',
        tp(2, [('How LoRA works', 'low-rank updates', 'blue'), ('Notebook results', 'ranks vs full', 'teal'), ('Choosing', 'a method', 'gray')]),
        ['Compare <b>full</b> and <b>PEFT</b>', 'Explain <b>LoRA</b>', 'Explain <b>QLoRA</b>', 'Choose a <b>method</b>'], "Almost nobody updates every weight of a large model in 2026.",
        [S(title='How LoRA Works', svg=m2_lora, acc='blue', bullets=['Freeze <b>W</b>', 'Learn <b>B·A</b>', 'Rank <b>r</b>', 'Merge or <b>keep</b>'], notes="B starts at zero, so training begins exactly from the base model."),
         S(title='LoRA versus Full Fine-Tuning', svg=m2_results, acc='teal', bullets=['Full: <b>98.1%</b>', 'Rank 4: <b>86.3%</b>', '<b>5%</b> of params', 'Big models: <b>closer</b>'], notes="From the 7.2 notebook. Be candid: on tiny networks the gap is larger than on LLMs."),
         S(title='Choosing a Method', svg=m2_choose, acc='blue', bullets=['Default: <b>LoRA</b>', 'Big model: <b>QLoRA</b>', 'Plateau: <b>full</b>', 'Version <b>adapters</b>'], notes="QLoRA (Dettmers et al., 2023) trains adapters on a 4-bit base.")],
        [('Full fine-tuning by default', 'Cluster costs and one copy per task', 'Start with LoRA or QLoRA'), ('Rank too low', 'Quality plateaus below target', 'Raise rank or target more layers'),
         ('Unversioned adapters', 'Unknown adapter served a request', 'Version adapters with base and data'), ('Wrong target layers', 'Little effect from training', 'Adapt attention and MLP projections'),
         ('No held-out set', 'Overfit adapters', 'Evaluate on held-out data every run')],
        ['<b>LoRA</b> first', 'Tune <b>rank</b>', '<b>Version</b> adapters', '<b>Hold out</b> data'], "Adapter versioning matters once there are a dozen in production."),
    mod(3, 'Alignment', 'teal', 'Alignment', 'How are models taught to behave the way people want?',
        tp(3, [('Two routes', 'RLHF and DPO', 'teal'), ('DPO in action', 'a toy policy', 'green'), ('Who labels', 'humans or AI', 'blue')]),
        ['Explain <b>instruction tuning</b>', 'Describe <b>RLHF</b>', 'Explain <b>DPO</b>', 'Weigh <b>RLAIF</b>'], "Alignment decides tone, refusals and honesty: what customers and clinicians actually experience.",
        [S(title='Two Routes from Preferences', svg=m3_routes, acc='teal', bullets=['<b>SFT</b> first', '<b>RLHF</b>: reward + RL', '<b>DPO</b>: direct', 'Then <b>evaluate</b>'], notes="InstructGPT's 1.3B aligned model was preferred over the 175B base."),
         S(title='DPO on a Toy Policy', svg=m3_dpo, acc='green', bullets=['Preferred: <b>0.20 → 1.00</b>', 'Hedging: <b>0.39 → 0</b>', 'KL: <b>1.70</b>', '<b>β</b> limits drift'], notes="From the 7.3 notebook: 100 preference pairs, no reward model."),
         S(title='Human or AI Feedback', svg=m3_rlaif, acc='blue', bullets=['Human: <b>gold</b>, slow', 'AI: <b>scales</b>', '<b>Constitution</b> guides', '<b>Spot-check</b>'], notes="Blending AI labels with human spot-checks is common practice.")],
        [('Inconsistent labels', 'Model learns the noise', 'Guidelines and agreement checks'), ('Optimizing too hard', 'Reward hacking or drift', 'KL penalty or β; broad evaluation'),
         ('Blind AI feedback', 'Labeler biases baked in', 'Spot-check against people'), ('Narrow preference data', 'Aligned only on easy cases', 'Cover hard and rare cases'),
         ('Alignment without safety tests', 'New refusal or harm patterns', 'Safety suite after every run')],
        ['Label <b>carefully</b>', 'Limit <b>drift</b>', '<b>Check</b> AI labels', 'Test <b>safety</b>'], "Reward hacking is the classic RLHF failure: the model learns to please the reward model, not people."),
    mod(4, 'Domain Adaptation', 'teal', 'Adaptation', 'How do you teach a model a domain without making it forget?',
        tp(4, [('DAPT and TAPT', 'continue pretraining', 'teal'), ('Forgetting', 'and replay', 'red'), ('Guards', 'four ways to protect skills', 'green')]),
        ['Explain <b>DAPT</b>', 'Explain <b>forgetting</b>', 'Use <b>replay</b>', 'Choose vs <b>retrieval</b>'], "Specialist language helps; losing general reasoning hurts.",
        [S(title='Continual Pretraining', svg=m4_dapt, acc='teal', bullets=['Domain <b>text</b>', 'Plus <b>replay</b>', 'Train <b>gently</b>', 'Evaluate <b>both</b>'], notes="Gururangan et al. (2020): domain- and task-adaptive pretraining both help."),
         S(title='Forgetting and Replay', svg=m4_forget, acc='red', bullets=['B only: <b>0.0%</b> on A', '5% replay: <b>64.2%</b>', '20% replay: <b>93.7%</b>', 'Small cost on <b>B</b>'], notes="From the 7.4 notebook; real LLMs forget less dramatically but the pressure is the same."),
         S(title='Four Ways to Protect Old Skills', svg=m4_guard, acc='green', bullets=['<b>Replay</b>', 'Lower <b>rates</b>', '<b>Adapters</b>', '<b>Re-test</b>'], notes="Adapters avoid forgetting by leaving base weights untouched.")],
        [('Evaluating only the new domain', 'General reasoning quietly lost', 'Evaluate old and new capabilities'), ('Pretraining to stay current', 'Repeated costly retraining', 'Use retrieval for changing facts'),
         ('No replay', 'Collapse of earlier skills', 'Mix in general data'), ('High learning rate', 'Fast, deep forgetting', 'Lower rates, fewer steps'),
         ('Uncurated domain text', 'Model learns errors and noise', 'Clean and deduplicate first')],
        ['<b>Replay</b>', 'Train <b>gently</b>', 'Evaluate <b>both</b>', 'Retrieve <b>facts</b>'], "Curating domain text is often the most valuable and most skipped step."),
    mod(5, 'Compression', 'purple', 'Compression', 'How do you make a model smaller and cheaper without breaking it?',
        tp(5, [('Three methods', 'quantize, prune, distill', 'blue'), ('Notebook results', 'where each breaks', 'purple'), ('A pipeline', 'combine and check', 'teal')]),
        ['Explain <b>quantization</b>', 'Explain <b>pruning</b>', 'Explain <b>distillation</b>', 'Find the <b>cliff</b>'], "Compression is how capable models reach constrained hardware and budgets.",
        [S(title='Three Ways to Shrink', svg=m5_three, acc='blue', bullets=['<b>Quantize</b>: bits', '<b>Prune</b>: weights', '<b>Distill</b>: model', 'Each has a <b>cliff</b>'], notes="Structured pruning is needed for real speed-ups on most hardware."),
         S(title='Where Each Method Breaks', svg=m5_results, acc='purple', bullets=['4-bit: <b>97.8%</b>', '2-bit: <b>10%</b>', 'Prune 95%: <b>31.9%</b>', 'Distilled: <b>97.4%</b>'], notes="From the 7.5 notebook's digit classifier."),
         S(title='A Compression Pipeline', svg=m5_pipeline, acc='teal', bullets=['<b>Distill</b>', '<b>Prune</b>', '<b>Quantize</b>', '<b>Evaluate</b> each step'], notes="Rare cases tend to fail first; include them in the evaluation set.")],
        [('Compressing without re-evaluating', 'Rare cases silently fail', 'Full eval after each step'), ('Unstructured pruning for speed', 'Smaller files, no faster', 'Structured pruning or supported sparsity'),
         ('Too few bits', 'Sudden accuracy collapse', 'Step down bit widths and measure'), ('Distilling on too little data', 'Student misses teacher behavior', 'Use plenty of unlabeled inputs'),
         ('Ignoring the KV cache', 'Memory still too high in serving', 'Quantize or shrink the cache too (4.5)')],
        ['Find the <b>cliff</b>', '<b>Structured</b> for speed', '<b>Distill</b> broadly', '<b>Re-evaluate</b>'], "Ask learners which of their models could be distilled into something much smaller."),
    mod(6, 'Evaluation', 'purple', 'Evaluation', 'How do you know a fine-tune actually improved things?',
        tp(6, [('Three checks', 'task, general, safety', 'purple'), ('A narrow win', 'and a broad loss', 'red'), ('Intervals and leaks', 'uncertainty, contamination', 'gray')]),
        ['Run <b>three</b> checks', 'Report <b>intervals</b>', 'Check <b>contamination</b>', 'Calibrate <b>judges</b>'], "The evaluation record is what a review approves; it must be complete.",
        [S(title='Three Checks Every Time', svg=m6_three, acc='purple', bullets=['<b>Task</b>', '<b>General</b>', '<b>Safety</b>', 'Plus <b>intervals</b>'], notes="MMLU and similar suites catch broad regressions."),
         S(title='A Narrow Win, a Broad Loss', svg=m6_narrow, acc='red', bullets=['Task: <b>100%</b>', 'General: <b>20.4%</b>', 'Was <b>97.8%</b>', 'Check <b>both</b>'], notes="From the 7.6 notebook. The target metric alone would have approved a broken model."),
         S(title='Intervals and Contamination', svg=m6_stats, acc='gray', bullets=['50 cases: <b>±10 pts</b>', '540: <b>±3 pts</b>', '<b>1 of 3</b> leaked', 'Keep tests <b>private</b>'], notes="Bootstrap intervals and an 8-gram overlap check, both in the notebook.")],
        [('Only the target metric', 'Regressions ship', 'Run all three checks'), ('Point scores on small sets', 'Noise-driven decisions', 'Report confidence intervals'),
         ('Test data in training', 'Inflated scores', 'Check overlap; keep tests private'), ('Uncalibrated judges', 'Biased automated scores', 'Calibrate against people'),
         ('No group breakdown', 'A population quietly worse off', 'Report metrics by group')],
        ['<b>Three</b> checks', '<b>Intervals</b>', 'No <b>leaks</b>', 'By <b>group</b>'], "Group breakdowns are essential in healthcare: an average can hide a worse result for one population."),
    mod(7, 'Deployment', 'amber', 'Deployment', 'How do you get a custom model into production safely?',
        tp(7, [('Serving many', 'adapters on one base', 'amber'), ('Staged rollout', 'shadow, canary, ramp', 'teal'), ('Canary size', 'speed of detection', 'purple')]),
        ['Choose <b>merged</b> vs <b>adapters</b>', 'Plan a <b>rollout</b>', 'Size a <b>canary</b>', 'Keep <b>rollback</b> ready'], "Staged rollouts turn failures into small, quickly reversed incidents.",
        [S(title='Serving Many Fine-Tunes', svg=m7_memory, acc='amber', bullets=['12 merged: <b>192 GB</b>', 'Shared base: <b>16.4 GB</b>', 'Adapter: <b>34 MB</b>', 'Merge for <b>one</b>'], notes="Multi-adapter serving systems such as S-LoRA batch requests across adapters."),
         S(title='A Staged Rollout', svg=m7_rollout, acc='teal', bullets=['<b>Shadow</b>', '<b>Canary</b>', '<b>Watch</b>', 'Ramp or <b>roll back</b>'], notes="Shadow traffic finds problems with zero user exposure."),
         S(title='How Big a Canary?', svg=m7_canary, acc='purple', bullets=['1%: <b>133 min</b>', '5%: <b>27 min</b>', '25%: <b>6 min</b>', 'Exposure <b>similar</b>'], notes="From the 7.7 notebook: bigger canaries mainly buy faster detection.")],
        [('Big-bang deploys', 'Every user hit at once', 'Shadow, canary, ramp with alarms'), ('One merged copy per tenant', 'Memory and cost explode', 'Shared base with adapters'),
         ('No version in logs', 'Untraceable incidents', 'Log base, adapter, prompt per request'), ('No drift monitoring', 'Slow decline unnoticed', 'Track inputs and quality by version'),
         ('Rollback untested', 'Slow recovery under pressure', 'Practice rollbacks')],
        ['<b>Stage</b> rollouts', '<b>Share</b> the base', '<b>Version</b> everything', 'Practice <b>rollback</b>'], "Practising rollback before you need it is cheap insurance."),
    dict(id=8, name='Wrap-up', c='gray', slides=[
        S(title='Phase 7 in One Slide', svg=m8_recap, acc='amber', bullets=['Seven chapters, <b>seven ideas</b>', 'Each has a <b>notebook</b>', 'Each has a <b>quiz</b>', 'Next: <b>agents</b>'], notes="Ask learners to explain one idea per chapter."),
        S(title='Mini Project: A Small Fine-Tune', svg=m8_project, acc='amber', bullets=['<b>Decide</b>', '<b>LoRA</b>', '<b>Evaluate</b>', '<b>Roll out</b>'], notes="The model card is the artifact a model-risk review would expect."),
        S(title='What’s Next', svg=m8_next, acc='green', bullets=['Finish <b>notebooks and quizzes</b>', 'Start <b>Phase 8</b>', 'Use <b>Go deeper</b>', 'Press <b>M</b> to revisit'], notes="Phase 8 moves from single model calls to agents that act."),
    ]),
]
MODULES_A, MODULES_B = MODULES, []

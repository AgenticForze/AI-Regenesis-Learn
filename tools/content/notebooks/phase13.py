import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-13/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/build-your-own-llm-and-slm/'


def intro(ch, slug, title, does, minutes, extra='Plain Python and NumPy: no API key.'):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 13 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. {extra} All figures are illustrative teaching numbers.""")


md = lambda t: ('md', t)
code = lambda t: ('code', t)
which = sys.argv[1:] or [f'13.{i}' for i in range(1, 15)]
TORCH = 'Uses **PyTorch** on CPU (preinstalled in Colab); no GPU or API key needed.'

CORPUS = '''FIN = """The borrower shall repay the principal and accrued interest in monthly installments.
Interest accrues daily on the outstanding principal balance at the stated annual percentage rate.
A late fee applies if an installment is not received within fifteen days of the due date.
The lender may accelerate the loan upon an event of default, including non-payment or insolvency.
Collateral securing the loan includes all receivables, inventory and equipment of the borrower.
The borrower must maintain a debt service coverage ratio of at least one point two five.
Prepayment of principal is permitted without penalty after the first anniversary of the loan.
The annual percentage rate is fixed for the term and disclosed in the truth in lending statement.
Any amendment to this agreement must be in writing and signed by both parties.
The guarantor unconditionally guarantees payment of all obligations of the borrower.
Statements are issued monthly and show principal, interest, fees and the remaining balance.
A customer may dispute a transaction within sixty days of the statement date.
The bank will investigate the dispute and provide a provisional credit where required.
Wire transfers above ten thousand dollars require additional verification by the operations team.
Know your customer checks must be completed before an account is opened.
Suspicious activity must be reported to the compliance officer without delay.
"""
'''

GPT = '''import torch, torch.nn as nn, torch.nn.functional as F, math, time
torch.manual_seed(0)

class Block(nn.Module):
    def __init__(self, d, h):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(d, h, batch_first=True)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
    def forward(self, x):
        T = x.size(1)
        mask = torch.triu(torch.ones(T, T, dtype=torch.bool), 1)
        a = self.ln1(x)
        x = x + self.attn(a, a, a, attn_mask=mask, need_weights=False)[0]
        return x + self.mlp(self.ln2(x))

class TinyGPT(nn.Module):
    def __init__(self, vocab, d=64, h=4, layers=2, ctx=64):
        super().__init__()
        self.ctx = ctx
        self.tok, self.pos = nn.Embedding(vocab, d), nn.Embedding(ctx, d)
        self.blocks = nn.Sequential(*[Block(d, h) for _ in range(layers)])
        self.ln, self.head = nn.LayerNorm(d), nn.Linear(d, vocab)
    def forward(self, idx):
        x = self.tok(idx) + self.pos(torch.arange(idx.size(1)))
        return self.head(self.ln(self.blocks(x)))

def batches(data, ctx, bs):
    ix = torch.randint(len(data) - ctx - 1, (bs,))
    x = torch.stack([data[i:i + ctx] for i in ix]); y = torch.stack([data[i + 1:i + ctx + 1] for i in ix])
    return x, y

def train(model, data, steps=300, lr=3e-3, bs=32, warmup=30, log_every=100, val=None):
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.1)
    for s in range(1, steps + 1):
        f = s / warmup if s < warmup else 0.5 * (1 + math.cos(math.pi * (s - warmup) / (steps - warmup)))
        for g in opt.param_groups: g['lr'] = lr * max(f, 0.05)
        x, y = batches(data, model.ctx, bs)
        loss = F.cross_entropy(model(x).flatten(0, 1), y.flatten())
        opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
        if s % log_every == 0 or s == 1: print(f'step {s:>4}  loss {loss.item():.3f}' + (f'   held-out ppl {perplexity(model, val):.1f}' if val is not None else ''))
    return model

@torch.no_grad()
def perplexity(model, data):
    model.eval(); losses = []
    for i in range(0, len(data) - model.ctx - 1, model.ctx):
        x = data[i:i + model.ctx][None]; y = data[i + 1:i + model.ctx + 1][None]
        losses.append(F.cross_entropy(model(x).flatten(0, 1), y.flatten()).item())
    model.train(); return math.exp(sum(losses) / len(losses))
'''

if '13.1' in which:
    build(OUT + '13-1-build-vs-buy-calculator.ipynb', [
        intro('13.1', '13-1-why-build-your-own-model-build-vs-buy-vs-fine-tune', 'Build, buy or fine-tune?',
              ['Score a use case on the questions that decide build vs buy', 'Compare three-year costs of an API, a fine-tuned open model and a model trained from scratch', 'Find the volume where each option wins'], 15),
        md("## 1. The deciding questions\n\nTraining your own model is justified only when several of these are true at once."),
        code('''questions = {
  'Data cannot leave our environment, even to a private cloud endpoint': True,
  'We have a large, unique domain corpus (tens of billions of tokens)': False,
  'Open models fail on our domain even after fine-tuning and RAG': False,
  'We need a very small model for edge or extreme volume': True,
  'We have ML infrastructure and a team to maintain a model for years': False,
}
yes = sum(questions.values())
for q, a in questions.items(): print(('YES ' if a else 'no  ') + q)
print(f'\\n{yes}/5 yes ->', 'consider pretraining' if yes >= 4 else 'fine-tune or distill an open model' if yes >= 2 else 'use an API or hosted model')'''),
        md("## 2. Three-year cost of three options\n\nIllustrative numbers. Change them to match your quotes."),
        code('''def three_year(option, requests_per_day):
    tokens = requests_per_day * 365 * 3 * 1500           # 1,500 tokens per request
    if option == 'API (frontier model)':
        return tokens / 1e6 * 4.0                          # 4.00 per million tokens, blended
    if option == 'Fine-tuned open 8B, self-hosted':
        gpus = max(1, math.ceil(requests_per_day / 400_000))
        return 60_000 + gpus * 2.5 * 24 * 365 * 3 + 300_000   # tuning, GPU-hours, 1 engineer-year spread
    if option == 'Pretrained 1B SLM from scratch':
        gpus = max(1, math.ceil(requests_per_day / 1_500_000))
        return 900_000 + gpus * 2.5 * 24 * 365 * 3 + 1_200_000  # pretraining compute + data, team
import math
for v in [10_000, 100_000, 1_000_000, 5_000_000]:
    row = {o: three_year(o, v) for o in ['API (frontier model)', 'Fine-tuned open 8B, self-hosted', 'Pretrained 1B SLM from scratch']}
    best = min(row, key=row.get)
    print(f'{v:>9,}/day  ' + '  '.join(f'{o.split(" ")[0]} {c/1e6:6.2f}m' for o, c in row.items()) + f'   cheapest: {best}')'''),
        md("At ten thousand requests a day the API is cheapest by far. Somewhere below a hundred thousand a day, a self-hosted fine-tuned open model becomes cheaper, and stays cheapest. Pretraining from scratch never wins on cost here: its case rests on control, privacy or a capability open models lack, not price."),
        md("## Try it yourself\n\n1. Drop the API price to 1.00 per million tokens. Where does the crossover move?\n2. Set every question in section 1 to `True` for a use case you know. Is pretraining really the answer?"),
    ])

if '13.2' in which:
    build(OUT + '13-2-pretraining-data-pipeline.ipynb', [
        intro('13.2', '13-2-pretraining-data-pipelines', 'A miniature pretraining data pipeline',
              ['Extract and normalize text', 'Remove exact and near duplicates with MinHash', 'Apply quality filters and scrub personal data', 'Report how much each stage removed'], 15),
        md("## 1. Raw documents\n\nA tiny crawl: some good text, some duplicates, boilerplate, spam and personal data."),
        code('''import re, hashlib, random
raw = [
 "Interest accrues daily on the outstanding principal balance at the stated rate.",
 "Interest accrues daily on the outstanding principal balance at the stated rate.",
 "Interest accrues daily on the outstanding principal balance at the stated annual rate.",
 "Click here!!! Win $$$ now!!! Best loans best loans best loans",
 "Home | About | Contact | Login | Privacy",
 "A customer may dispute a transaction within sixty days of the statement date.",
 "Contact John Smith at john.smith@example.com or 555-123-4567 about the loan.",
 "Know your customer checks must be completed before an account is opened.",
 "ok",
 "The lender may accelerate the loan upon an event of default, including non-payment.",
 "The lender may accelerate the loan upon an event of default including non payment.",
]
print(len(raw), 'raw documents')'''),
        md("## 2. Normalize and exact-dedupe\n\nHash normalized text; keep the first copy."),
        code('''def norm(t): return re.sub(r'\\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', t.lower())).strip()
seen, stage1 = set(), []
for d in raw:
    h = hashlib.sha1(norm(d).encode()).hexdigest()
    if h not in seen: seen.add(h); stage1.append(d)
print(len(raw) - len(stage1), 'exact duplicates removed ->', len(stage1))'''),
        md("## 3. Near-duplicate removal with MinHash\n\nMinHash estimates the overlap (Jaccard similarity) of word shingles cheaply, which is how web-scale pipelines find near copies."),
        code('''def shingles(t, k=3):
    w = norm(t).split(); return {' '.join(w[i:i+k]) for i in range(max(1, len(w) - k + 1))}
random.seed(0); SEEDS = [random.getrandbits(32) for _ in range(64)]
def minhash(t): return [min(int(hashlib.md5(f'{s}{x}'.encode()).hexdigest()[:8], 16) for x in shingles(t)) for s in SEEDS]
def sim(a, b): return sum(x == y for x, y in zip(a, b)) / len(a)
sigs, stage2 = [], []
for d in stage1:
    m = minhash(d)
    if all(sim(m, s) < 0.5 for s in sigs): sigs.append(m); stage2.append(d)
    else: print('near-duplicate dropped:', d[:60])
print(len(stage2), 'left')'''),
        md("## 4. Quality filters and personal-data scrubbing\n\nSimple rules like these remove a large share of junk; production pipelines add model-based quality classifiers."),
        code('''def quality(t):
    w = t.split()
    if len(w) < 5: return 'too short'
    if sum(c in '!$|' for c in t) / len(t) > 0.05: return 'symbols/boilerplate'
    if len(set(w)) / len(w) < 0.6: return 'repetitive'
    return None
PII = [(r'[\\w.]+@[\\w.]+', '<EMAIL>'), (r'\\b\\d{3}-\\d{3}-\\d{4}\\b', '<PHONE>'), (r'\\b[A-Z][a-z]+ [A-Z][a-z]+\\b(?= at)', '<NAME>')]
clean = []
for d in stage2:
    why = quality(d)
    if why: print(f'filtered ({why}):', d[:50]); continue
    for pat, rep in PII: d = re.sub(pat, rep, d)
    clean.append(d)
print(); [print(' ', d) for d in clean]
print(f'\\nkept {len(clean)} of {len(raw)} documents ({len(clean)/len(raw):.0%})')'''),
        md("## Try it yourself\n\n1. Lower the near-duplicate threshold from 0.5 to 0.3. What else gets dropped?\n2. Add a rule that keeps only English text, and a document in another language to test it.\n3. Record, for each kept document, its source and licence: you will need that provenance later."),
    ])

if '13.3' in which:
    build(OUT + '13-3-train-a-tokenizer.ipynb', [
        intro('13.3', '13-3-tokenizer-design-and-training-for-a-new-model', 'Train a BPE tokenizer for a domain',
              ['Train a byte-level BPE tokenizer with Hugging Face `tokenizers`', 'Compare a general tokenizer with a domain tokenizer', 'Measure fertility (tokens per word) and see why it matters for cost and context'], 15, 'Uses the **tokenizers** library, version 0.2x (installed in the first cell); no API key.'),
        code('%pip install -q "tokenizers>=0.21,<1"  # 1.0 removed training; 0.2x still trains BPE'),
        code(CORPUS + '''GEN = """The weather was warm and the children played in the park until sunset.
She read a book about the history of the city and its old buildings.
They cooked dinner together and talked about their plans for the summer.
The team won the match after a long and difficult second half.
Music filled the room as friends arrived for the celebration.
"""
print(len(FIN.split()), 'finance words;', len(GEN.split()), 'general words')'''),
        md("## 1. Train two tokenizers with the same vocabulary size\n\nOne on general text, one on general plus finance text."),
        code('''from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders
def train_bpe(text, vocab=500):
    tok = Tokenizer(models.BPE())
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    tok.decoder = decoders.ByteLevel()
    tok.train_from_iterator([text] * 5, trainers.BpeTrainer(vocab_size=vocab, special_tokens=['<|endoftext|>'], show_progress=False,
                                                       initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
    return tok
general = train_bpe(GEN)
domain = train_bpe(GEN + FIN)
print('vocab sizes:', general.get_vocab_size(), domain.get_vocab_size())'''),
        md("## 2. Fertility: tokens per word on finance text\n\nFewer tokens per word means cheaper training and inference, and more text fits in the context window."),
        code('''test = "The borrower must repay principal and accrued interest; the guarantor guarantees all obligations."
for name, tok in [('general', general), ('domain', domain)]:
    ids = tok.encode(test).ids
    print(f'{name:<8} {len(ids):>3} tokens  fertility {len(ids)/len(test.split()):.2f}')
    print('         ', [tok.id_to_token(i).replace('Ġ', '_') for i in ids][:18])'''),
        md("## 3. Round-trip check\n\nA tokenizer must decode back to exactly the original text, including spaces and symbols."),
        code('''s = "APR 7.25% · $10,000 wire — verify!"
print(domain.decode(domain.encode(s).ids) == s, repr(domain.decode(domain.encode(s).ids)))'''),
        md("Byte-level BPE can encode any string, so nothing is ever unknown; rare text simply costs more tokens."),
        md("## Try it yourself\n\n1. Raise the vocabulary to 1,000. How does fertility change, and what does a bigger vocabulary cost in the model?\n2. Add digits-splitting: many tokenizers split numbers into single digits for better arithmetic. Try `pre_tokenizers.Digits(individual_digits=True)` in a `Sequence`."),
    ])

if '13.4' in which:
    build(OUT + '13-4-dense-vs-moe.ipynb', [
        intro('13.4', '13-4-model-architecture-design-choices-dense-vs-moe', 'Dense vs mixture-of-experts',
              ['Count total and active parameters for a dense and an MoE layer', 'Build a top-k router in PyTorch and watch load balancing', 'See what MoE saves (compute) and what it does not (memory)'], 15, TORCH),
        md("## 1. Parameter arithmetic\n\nAn MoE layer replaces one feed-forward network with E experts; each token uses only k of them."),
        code('''def ffn_params(d, mult=4): return 2 * d * d * mult
d = 4096
dense = ffn_params(d)
E, k = 64, 4
moe_total = E * ffn_params(d, mult=1) + d * E          # smaller experts + router
moe_active = k * ffn_params(d, mult=1) + d * E
print(f'dense FFN:  {dense/1e6:,.0f}M params, all active')
print(f'MoE FFN:    {moe_total/1e6:,.0f}M total, {moe_active/1e6:,.0f}M active per token ({moe_active/moe_total:.0%})')'''),
        md("Per token, the MoE layer does about as much arithmetic as the dense one, but stores about **sixteen times** the parameters (more knowledge capacity). All experts must still sit in memory."),
        md("## 2. A top-k router\n\nThe router scores each token against every expert and sends it to the best k."),
        code('''import torch, torch.nn as nn, torch.nn.functional as F
torch.manual_seed(0)
class MoE(nn.Module):
    def __init__(self, d=32, E=8, k=2):
        super().__init__()
        self.k = k; self.router = nn.Linear(d, E, bias=False)
        self.experts = nn.ModuleList(nn.Sequential(nn.Linear(d, 2 * d), nn.GELU(), nn.Linear(2 * d, d)) for _ in range(E))
    def forward(self, x):
        probs = F.softmax(self.router(x), -1)
        w, idx = probs.topk(self.k, -1)
        out = torch.zeros_like(x)
        for slot in range(self.k):
            for e in range(len(self.experts)):
                m = idx[:, slot] == e
                if m.any(): out[m] += w[m, slot, None] * self.experts[e](x[m])
        # load-balancing loss: fraction of tokens per expert x mean router prob per expert
        frac = F.one_hot(idx[:, 0], len(self.experts)).float().mean(0)
        aux = len(self.experts) * (frac * probs.mean(0)).sum()
        return out, idx, aux
moe = MoE(); x = torch.randn(512, 32)
_, idx, aux = moe(x)
print('tokens per expert (first choice):', torch.bincount(idx[:, 0], minlength=8).tolist(), f' aux loss {aux.item():.2f}')'''),
        md("## 3. Train a few steps with and without the balancing loss\n\nWithout it, routers often collapse onto a few experts, wasting the rest."),
        code('''def run(balance, steps=200):
    torch.manual_seed(1); m = MoE(); opt = torch.optim.Adam(m.parameters(), 1e-2)
    X = torch.randn(1024, 32); target = torch.tanh(X @ torch.randn(32, 32))
    with torch.no_grad(): m.router.weight[0] += 2.0          # a biased start, as happens in practice
    for _ in range(steps):
        out, idx, aux = m(X); loss = F.mse_loss(out, target) + (0.05 * aux if balance else 0)
        opt.zero_grad(); loss.backward(); opt.step()
    counts = torch.bincount(idx[:, 0], minlength=8)
    return counts.tolist(), (counts.max() / counts.float().mean()).item()
for b in [False, True]:
    c, r = run(b); print(f'balance loss {"on " if b else "off"}: {c}  max/mean {r:.1f}')'''),
        md("## Try it yourself\n\n1. Change `k` to 1 (switch routing). What happens to balance?\n2. Compute the memory needed to serve a 400B-total, 13B-active MoE in 8-bit weights. Compare with a 13B dense model."),
    ])

if '13.5' in which:
    build(OUT + '13-5-distributed-training-memory.ipynb', [
        intro('13.5', '13-5-distributed-training-infrastructure', 'How much GPU memory does training need?',
              ['Count memory for weights, gradients and optimizer states', 'Compare data parallel with ZeRO stages and FSDP', 'Estimate the pipeline-parallel bubble'], 15),
        md("## 1. Memory per parameter with mixed precision and Adam\n\nBF16 weights (2 bytes) and gradients (2), plus FP32 master weights and two Adam moments (4 + 4 + 4) = **16 bytes per parameter**, before activations."),
        code('''def per_gpu_gb(params_b, gpus, stage):
    p = params_b * 1e9
    w, g, o = 2 * p, 2 * p, 12 * p
    if stage >= 1: o /= gpus
    if stage >= 2: g /= gpus
    if stage >= 3: w /= gpus
    return (w + g + o) / 1e9
for model in [1, 8, 70]:
    print(f'{model}B model on 64 GPUs: ' + '  '.join(f'{n} {per_gpu_gb(model, 64, s):7.1f} GB' for s, n in
          [(0, 'DP'), (1, 'ZeRO-1'), (2, 'ZeRO-2'), (3, 'ZeRO-3/FSDP')]))'''),
        md("A 70B model needs over a terabyte of state with plain data parallelism, far beyond one 80 GB GPU. Sharding the state (ZeRO-3 or FSDP) brings it to about 17.5 GB per GPU, leaving room for activations."),
        md("## 2. Pipeline parallelism and its bubble\n\nSplitting layers across `p` stages leaves GPUs idle while the pipeline fills and drains. More micro-batches `m` shrink the bubble."),
        code('''def bubble(p, m): return (p - 1) / (m + p - 1)
for m in [4, 8, 32, 128]:
    print(f'4 stages, {m:>3} micro-batches: {bubble(4, m):5.1%} idle')'''),
        md("## 3. A 3D layout\n\nLarge runs combine data, tensor and pipeline parallelism. The product must equal the number of GPUs."),
        code('''gpus = 1024
for tp, pp in [(8, 1), (8, 4), (8, 8)]:
    dp = gpus // (tp * pp)
    print(f'tensor {tp} x pipeline {pp} x data {dp} = {tp*pp*dp} GPUs')'''),
        md("Tensor parallelism stays inside a node (fast links); pipeline and data parallelism span nodes."),
        md("## Try it yourself\n\n1. How many 80 GB GPUs does a 70B model need, at minimum, just to hold its training state with ZeRO-3?\n2. Add activation memory: roughly `tokens_per_gpu × layers × hidden × 34 bytes` without checkpointing. Try 8,192 tokens, 80 layers, hidden 8,192."),
    ])

if '13.6' in which:
    build(OUT + '13-6-compute-budget-and-tiny-pretraining.ipynb', [
        intro('13.6', '13-6-the-pretraining-run-curriculum-hyperparameters-compute-budgeting', 'Budget a run, then pretrain a tiny model',
              ['Estimate compute with 6 × parameters × tokens', 'Pick a compute-optimal size and token count', 'Pretrain a tiny GPT with warmup and cosine decay, and read the loss curve'], 20, TORCH),
        md("## 1. Compute budget\n\nTraining compute ≈ **6 × N × D** FLOPs (N parameters, D tokens). Compute-optimal training (the Chinchilla result) uses about **20 tokens per parameter**; many modern small models train far longer to be cheaper at inference."),
        code('''def gpu_hours(n_params, tokens, gpu_tflops=400, mfu=0.4):
    return 6 * n_params * tokens / (gpu_tflops * 1e12 * mfu) / 3600
for n, ratio in [(1e9, 20), (1e9, 1000), (8e9, 20), (8e9, 2000)]:
    d = n * ratio; h = gpu_hours(n, d)
    print(f'{n/1e9:>3.0f}B params x {d/1e12:5.2f}T tokens ({ratio:>4}/param): {h:>10,.0f} GPU-hours  ~{h*2.5:>12,.0f} at 2.50/hr')'''),
        md("## 2. Pretrain a tiny model\n\nA two-layer GPT on characters of finance text. Same ingredients as a real run: next-token loss, AdamW, warmup then cosine decay, gradient clipping."),
        code(CORPUS + GPT + '''chars = sorted(set(FIN)); stoi = {c: i for i, c in enumerate(chars)}
data = torch.tensor([stoi[c] for c in FIN])
split = int(0.9 * len(data)); train_data, val_data = data[:split], data[split:]
model = TinyGPT(len(chars), ctx=48)
print(f'{sum(p.numel() for p in model.parameters()):,} parameters, {len(train_data):,} training characters')
t = time.time(); train(model, train_data, steps=400, val=val_data); print(f'{time.time()-t:.0f}s; a uniform guess has perplexity {len(chars)}')'''),
        md("## 3. Sample from it"),
        code('''@torch.no_grad()
def sample(model, prompt, n=120, temp=0.8):
    idx = torch.tensor([[stoi[c] for c in prompt]])
    for _ in range(n):
        logits = model(idx[:, -model.ctx:])[:, -1] / temp
        idx = torch.cat([idx, torch.multinomial(F.softmax(logits, -1), 1)], 1)
    return ''.join(chars[i] for i in idx[0])
print(sample(model, 'The borrower '))'''),
        md("Training loss keeps falling, but held-out perplexity bottoms out and then rises: with about a thousand characters the model starts memorizing instead of generalizing. That is why real runs use trillions of tokens, and why you always watch a held-out set."),
        md("## Try it yourself\n\n1. Remove the warmup (`warmup=1`) and raise `lr` to `1e-2`. Is training stable?\n2. Double `layers` and compare validation perplexity. Is the model now too big for this much data?"),
    ])

if '13.7' in which:
    build(OUT + '13-7-synthetic-data-and-decontamination.ipynb', [
        intro('13.7', '13-7-synthetic-data-generation-and-data-distillation', 'Synthetic data you can trust',
              ['Generate synthetic training examples from templates and seed facts', 'Filter them with checks a verifier can run', 'Deduplicate and decontaminate against an evaluation set'], 15),
        md("## 1. Generate\n\nIn practice a strong *teacher* model writes the examples. Here templates stand in for it, so the pipeline steps are visible."),
        code('''import random, re, itertools
random.seed(3)
facts = [('late fee', 'fifteen days'), ('dispute window', 'sixty days'), ('wire verification threshold', 'ten thousand dollars'),
         ('prepayment penalty', 'none after the first anniversary'), ('minimum DSCR', '1.25')]
templates = ['What is the {k}?', 'Remind me of the {k}.', 'How long is the {k}?', 'Tell me the {k} please.']
synthetic = []
for (k, v), t in itertools.product(facts, templates):
    q = t.format(k=k)
    a = f'The {k} is {v}.' if random.random() > 0.25 else f'The {k} is ninety days.'   # some teacher errors
    synthetic.append((q, a))
print(len(synthetic), 'examples, e.g.', synthetic[0])'''),
        md("## 2. Verify\n\nKeep only examples a checker can confirm against the source facts. Unverifiable synthetic data teaches errors at scale."),
        code('''truth = dict(facts)
def verified(q, a):
    k = next(k for k in truth if k in q)
    return truth[k] in a
kept = [(q, a) for q, a in synthetic if verified(q, a)]
print(f'kept {len(kept)} of {len(synthetic)}; dropped {len(synthetic)-len(kept)} wrong answers')'''),
        md("## 3. Deduplicate and decontaminate\n\nRemove near-identical questions, and anything overlapping the **evaluation set**, or your scores will be inflated."),
        code('''eval_set = ['What is the dispute window?', 'How many days until a late fee applies?']
def ngrams(s, n=4):
    w = re.sub(r'[^a-z ]', '', s.lower()).split(); return {tuple(w[i:i+n]) for i in range(len(w) - n + 1)}
eval_ngrams = set().union(*(ngrams(e) for e in eval_set))
final, seen = [], set()
for q, a in kept:
    key = tuple(sorted(ngrams(q)))
    if ngrams(q) & eval_ngrams: print('contaminated, removed:', q); continue
    if key in seen: continue
    seen.add(key); final.append((q, a))
print(f'\\nfinal {len(final)} examples')'''),
        md("## Try it yourself\n\n1. Raise the teacher error rate to 0.5. How much survives verification?\n2. Add a diversity check: count distinct templates per fact, and require at least three."),
    ])

if '13.8' in which:
    build(OUT + '13-8-post-training-dpo-and-model-card.ipynb', [
        intro('13.8', '13-8-post-training-your-base-model-sft-rlhf-dpo-recap-and-model-cards', 'Post-training: DPO by hand, then a model card',
              ['Compute the DPO loss for preference pairs', 'See how the loss pushes the model toward chosen answers', 'Write a model card from structured facts'], 15, TORCH),
        md("## 1. The DPO loss\n\nDirect Preference Optimization compares how much more the policy prefers the *chosen* answer than the reference model does, against the same for the *rejected* answer."),
        code('''import torch, torch.nn.functional as F
def dpo_loss(pi_c, pi_r, ref_c, ref_r, beta=0.1):
    margin = beta * ((pi_c - ref_c) - (pi_r - ref_r))
    return -F.logsigmoid(margin).mean(), margin
# log-probabilities of whole answers under policy and reference (illustrative)
ref_c, ref_r = torch.tensor([-12.0, -20.0, -15.0]), torch.tensor([-11.0, -18.0, -16.0])
for step, shift in enumerate([0.0, 2.0, 5.0]):
    pi_c, pi_r = ref_c + shift, ref_r - shift
    loss, m = dpo_loss(pi_c, pi_r, ref_c, ref_r)
    print(f'policy shift {shift:>3}: loss {loss.item():.3f}  margins {[round(x, 2) for x in m.tolist()]}')'''),
        md("At shift 0 the policy equals the reference and the loss is log 2 ≈ 0.693. As the policy raises chosen answers and lowers rejected ones, the loss falls. `beta` controls how far it may move from the reference."),
        md("## 2. Train a tiny policy with DPO\n\nA 3-way choice for one prompt: the policy learns to prefer the compliant answer."),
        code('''torch.manual_seed(0)
answers = ['Refer the customer to the official fee schedule.', 'Guess the fee.', 'Say fees never apply.']
ref_logits = torch.zeros(3)
policy = torch.nn.Parameter(torch.zeros(3)); opt = torch.optim.Adam([policy], 0.1)
pairs = [(0, 1), (0, 2)]
for _ in range(100):
    lp, rlp = F.log_softmax(policy, 0), F.log_softmax(ref_logits, 0)
    loss = sum(dpo_loss(lp[c][None], lp[r][None], rlp[c][None], rlp[r][None], beta=0.5)[0] for c, r in pairs)
    opt.zero_grad(); loss.backward(); opt.step()
for a, p in zip(answers, F.softmax(policy, 0).tolist()): print(f'{p:.2f}  {a}')'''),
        md("## 3. A model card\n\nShip every model with a card: what it is for, what it was trained on, how it was evaluated, and its limits."),
        code('''card = dict(name='acme-fin-slm-1b', base='trained from scratch', params='1.1B', context='8,192',
            data='Licensed financial filings, internal policies (deduplicated, PII-scrubbed), permissive web text',
            post_training='SFT on 40k verified instructions; DPO on 8k compliance preference pairs',
            intended_use='Internal summarization and classification of banking documents',
            out_of_scope='Credit decisions, investment advice, customer-facing use without review',
            evals='Domain QA 78%, refusal on out-of-scope 96%, toxicity < 0.1%; per-segment results in appendix',
            limits='English only; knowledge cutoff 2026-09; may state wrong figures, always verify against source',
            owner='Model Risk & AI Platform team')
print(f"# Model card: {card['name']}\\n")
for k, v in card.items():
    if k != 'name': print(f"**{k.replace('_', ' ').capitalize()}:** {v}")'''),
        md("## Try it yourself\n\n1. Set `beta` to 0.05 and 2.0 in section 2. Which moves the policy further from the reference?\n2. Add a *fairness* line to the card, and a *version history* entry."),
    ])

if '13.9' in which:
    build(OUT + '13-9-evaluating-a-base-model.ipynb', [
        intro('13.9', '13-9-evaluating-a-newly-trained-base-model', 'Evaluate a base model',
              ['Measure perplexity on held-out text', 'Score multiple-choice questions by log-likelihood, the way base-model benchmarks do', 'Check a benchmark for contamination'], 20, TORCH),
        code(CORPUS + GPT + '''chars = sorted(set(FIN)); stoi = {c: i for i, c in enumerate(chars)}
data = torch.tensor([stoi[c] for c in FIN]); split = int(0.9 * len(data))
small = train(TinyGPT(len(chars), ctx=48, layers=1, d=32), data[:split], steps=250, log_every=250)
bigger = train(TinyGPT(len(chars), ctx=48, layers=2, d=64), data[:split], steps=250, log_every=250)'''),
        md("## 1. Perplexity\n\nLower is better, but only comparable between models that share a tokenizer and test text."),
        code('''for name, m in [('small', small), ('bigger', bigger)]:
    print(f'{name:<7} train ppl {perplexity(m, data[:split]):5.2f}   held-out ppl {perplexity(m, data[split:]):5.2f}')'''),
        md("## 2. Multiple choice by log-likelihood\n\nBase models are not chat models, so benchmarks score each option by how likely the model finds it, and pick the highest."),
        code('''@torch.no_grad()
def loglik(m, prompt, option):
    ids = torch.tensor([stoi[c] for c in (prompt + option) if c in stoi])[-m.ctx - 1:]
    logp = F.log_softmax(m(ids[None, :-1]), -1)[0]
    n = len(option); tgt = ids[1:]
    return logp[-n:].gather(1, tgt[-n:, None]).sum().item() / n
questions = [('A late fee applies if an installment is not received within ', ['fifteen days', 'ninety years', 'blue cheese'], 0),
             ('The guarantor unconditionally guarantees ', ['payment', 'weather', 'music'], 0),
             ('Know your customer checks must be completed before an ', ['account', 'concert', 'garden'], 0)]
for name, m in [('small', small), ('bigger', bigger)]:
    correct = sum(max(range(3), key=lambda i: loglik(m, q, opts[i])) == a for q, opts, a in questions)
    print(f'{name:<7} {correct}/3 correct')'''),
        md("## 3. Contamination check\n\nThese questions were copied from the training text, so high scores prove memory, not ability. Check n-gram overlap between benchmark and training data before trusting any score."),
        code('''def ngrams(s, n=8): return {s[i:i+n] for i in range(len(s) - n + 1)}
train_ng = ngrams(FIN[:split])
for q, opts, a in questions:
    overlap = len(ngrams(q + opts[a]) & train_ng) / max(1, len(ngrams(q + opts[a])))
    print(f'{overlap:5.0%} overlap  {q[:45]}...')'''),
        md("## Try it yourself\n\n1. Write three questions whose answers are *not* in the training text. How do the models do?\n2. Plot (or print) held-out perplexity every 50 steps to spot when the bigger model starts to overfit."),
    ])

if '13.10' in which:
    build(OUT + '13-10-inference-optimization.ipynb', [
        intro('13.10', '13-10-inference-optimization-and-speculative-decoding', 'Make inference faster and cheaper',
              ['Measure what a KV cache saves', 'Quantize weights to 8 and 4 bits and measure the error', 'Simulate speculative decoding and compute the speedup'], 15, TORCH),
        md("## 1. KV cache\n\nWithout a cache, each new token recomputes attention inputs for the whole prefix. With one, it computes only the newest token."),
        code('''import torch, time, math
torch.manual_seed(0)
d, T = 256, 400
Wk, Wv = torch.randn(d, d), torch.randn(d, d)
xs = torch.randn(T, d)
t = time.time()
for i in range(1, T): k = xs[:i] @ Wk; v = xs[:i] @ Wv
no_cache = time.time() - t
t = time.time(); K, V = [], []
for i in range(1, T): K.append(xs[i-1] @ Wk); V.append(xs[i-1] @ Wv)
cache = time.time() - t
print(f'no cache {no_cache*1000:.0f} ms, with cache {cache*1000:.0f} ms ({no_cache/cache:.0f}x)')
layers, heads_kv, head_dim, ctx = 32, 8, 128, 32_000
print(f'KV cache for one 32k-token sequence, 8B-class model: {2*layers*heads_kv*head_dim*ctx*2/1e9:.1f} GB in BF16')'''),
        md("## 2. Quantization\n\nStore weights in fewer bits with a scale per group. Memory falls 2–4x; error rises as bits fall."),
        code('''W = torch.randn(1024, 1024) * 0.02
def quant(W, bits, group=128):
    Wg = W.reshape(-1, group); qmax = 2 ** (bits - 1) - 1
    scale = Wg.abs().amax(1, keepdim=True) / qmax
    return (torch.round(Wg / scale).clamp(-qmax - 1, qmax) * scale).reshape(W.shape)
x = torch.randn(1024)
for bits in [8, 4, 3]:
    err = ((W @ x) - (quant(W, bits) @ x)).norm() / (W @ x).norm()
    print(f'{bits}-bit: {16/bits:.1f}x smaller than BF16, output error {err:.2%}')'''),
        md("## 3. Speculative decoding\n\nA cheap draft proposes `k` tokens; the target model checks them all in one pass and keeps the accepted prefix. The output distribution is unchanged."),
        code('''import random
def expected_tokens(alpha, k): return (1 - alpha ** (k + 1)) / (1 - alpha)
def speedup(alpha, k, c=0.05):    # c = draft cost relative to the target
    return expected_tokens(alpha, k) / (k * c + 1)
for alpha in [0.6, 0.8, 0.9]:
    best = max(range(1, 9), key=lambda k: speedup(alpha, k))
    print(f'acceptance {alpha:.0%}: best k={best}, {expected_tokens(alpha, best):.2f} tokens per target pass, speedup {speedup(alpha, best):.2f}x')
random.seed(0)
def simulate(alpha, k, rounds=2000):
    toks = 0
    for _ in range(rounds):
        acc = 0
        while acc < k and random.random() < alpha: acc += 1
        toks += acc + 1
    return toks / rounds
print(f'simulated at 80%, k=4: {simulate(0.8, 4):.2f} tokens per pass (formula {expected_tokens(0.8, 4):.2f})')'''),
        md("## Try it yourself\n\n1. Change the draft cost `c` to 0.3 (a separate draft model rather than a small head). How does the best `k` change?\n2. Use group size 32 instead of 128 for 4-bit quantization. Is the error lower? What does it cost?"),
    ])

if '13.11' in which:
    build(OUT + '13-11-slm-or-llm-router.ipynb', [
        intro('13.11', '13-11-small-language-models-slms-what-why-and-when', 'When is a small model enough?',
              ['Compare cost and latency of a small and a large model on a workload', 'Route requests: small model first, escalate when unsure', 'Find the confidence threshold that balances quality and cost'], 15),
        md("## 1. A workload with easy and hard requests\n\nEach request has a difficulty. The small model is right on easy ones and less sure on hard ones."),
        code('''import random
random.seed(0)
reqs = [random.betavariate(2, 5) for _ in range(5000)]          # most requests are easy
def small(d): return random.random() > d * 0.9, 1 - d * 0.8   # (correct?, confidence)
def large(d): return random.random() > d * 0.25, 0.95
COST = {'small': 0.0002, 'large': 0.006}; LAT = {'small': 0.15, 'large': 1.2}
def run(policy, thr=0.7):
    ok = cost = lat = esc = 0
    for d in reqs:
        if policy == 'large': c, _ = large(d); cost += COST['large']; lat += LAT['large']
        else:
            c, conf = small(d); cost += COST['small']; lat += LAT['small']
            if policy == 'route' and conf < thr:
                c, _ = large(d); cost += COST['large']; lat += LAT['large']; esc += 1
        ok += c
    n = len(reqs); return ok / n, cost / n * 1000, lat / n, esc / n
for p in ['small', 'large', 'route']:
    acc, cost, lat, esc = run(p)
    print(f'{p:<6} accuracy {acc:.1%}  cost per 1k {cost:.2f}  avg latency {lat:.2f}s  escalated {esc:.0%}')'''),
        md("## 2. Tune the threshold"),
        code('''for thr in [0.5, 0.6, 0.7, 0.8, 0.9]:
    acc, cost, lat, esc = run('route', thr)
    print(f'threshold {thr}: accuracy {acc:.1%}  cost per 1k {cost:.2f}  escalated {esc:.0%}')'''),
        md("Routing gets close to the large model's accuracy at a fraction of its cost, because most requests are easy. The threshold is a business decision: how much accuracy is each saved dollar worth?"),
        md("## Try it yourself\n\n1. Make the workload harder: `betavariate(5, 2)`. Is a small model still worth it?\n2. Add a rule that always escalates requests mentioning money movement, whatever the confidence."),
    ])

if '13.12' in which:
    build(OUT + '13-12-distill-prune-quantize.ipynb', [
        intro('13.12', '13-12-building-slms-distillation-pruning-edge-deployment', 'Distill, prune and quantize a model',
              ['Train a large teacher, then distill a small student using the teacher’s soft labels on unlabeled data', 'Prune by weight magnitude and see why big models prune better', 'Quantize the student to 8 bits and compare size and accuracy'], 20, TORCH),
        code('''import torch, torch.nn as nn, torch.nn.functional as F, io, copy, warnings
warnings.filterwarnings('ignore'); torch.manual_seed(0)
# a synthetic 10-class task, like routing a document to one of 10 queues
X = torch.randn(26000, 40); Wt = torch.randn(40, 10); y = (X @ Wt + 0.5 * torch.randn(26000, 10)).argmax(1)
X_teacher, y_teacher = X[:20000], y[:20000]          # the teacher had lots of labeled data
X_few, y_few = X[20000:20500], y[20000:20500]          # the student task has only 500 labels...
X_unlab = X[20500:25000]                               # ...plus 4,500 unlabeled examples
Xte, yte = X[25000:], y[25000:]
def mlp(h): return nn.Sequential(nn.Linear(40, h), nn.ReLU(), nn.Linear(h, h), nn.ReLU(), nn.Linear(h, 10))
def fit(m, Xs, loss_fn, epochs=40, bs=250):
    opt = torch.optim.Adam(m.parameters(), 3e-3)
    for _ in range(epochs):
        for i in range(0, len(Xs), bs): loss = loss_fn(m, i, i + bs); opt.zero_grad(); loss.backward(); opt.step()
    return m
acc = lambda m: (m(Xte).argmax(1) == yte).float().mean().item()
size = lambda m: sum(p.numel() for p in m.parameters())
teacher = fit(mlp(256), X_teacher, lambda m, i, j: F.cross_entropy(m(X_teacher[i:j]), y_teacher[i:j]), epochs=15)
print(f'teacher: {size(teacher):,} params, accuracy {acc(teacher):.1%}')'''),
        md("## 1. Distillation\n\nThe student learns from the teacher’s full probability distribution (soft labels at temperature T). Because the teacher can label *unlabeled* data, the student sees far more examples than the 500 labeled ones."),
        code('''T = 2.0
with torch.no_grad(): soft = F.softmax(teacher(X_unlab) / T, -1)
torch.manual_seed(1)
scratch = fit(mlp(16), X_few, lambda m, i, j: F.cross_entropy(m(X_few[i:j]), y_few[i:j]))
torch.manual_seed(1)
student = fit(mlp(16), X_unlab, lambda m, i, j: F.kl_div(F.log_softmax(m(X_unlab[i:j]) / T, -1), soft[i:j], reduction='batchmean') * T * T)
print(f'student, 500 labels only:          {size(scratch):,} params, accuracy {acc(scratch):.1%}')
print(f'student, distilled from teacher:   {size(student):,} params, accuracy {acc(student):.1%}')'''),
        md("## 2. Magnitude pruning\n\nZero the smallest weights. Large, over-parameterized models tolerate it far better than small ones."),
        code('''def prune(m, frac):
    p = copy.deepcopy(m)
    with torch.no_grad():
        for mod in p:
            if isinstance(mod, nn.Linear):
                thr = mod.weight.abs().flatten().kthvalue(max(1, int(frac * mod.weight.numel()))).values
                mod.weight[mod.weight.abs() < thr] = 0
    return p
for frac in [0.5, 0.7, 0.9]:
    print(f'pruned {frac:.0%}: teacher {acc(prune(teacher, frac)):.1%}   student {acc(prune(student, frac)):.1%}')'''),
        md("## 3. Dynamic 8-bit quantization"),
        code('''q = torch.ao.quantization.quantize_dynamic(student, {nn.Linear}, dtype=torch.qint8)
def nbytes(m):
    b = io.BytesIO(); torch.save(m.state_dict(), b); return b.getbuffer().nbytes
print(f'student FP32 {nbytes(student)/1024:.0f} KB, int8 {nbytes(q)/1024:.0f} KB, accuracy {acc(q):.1%}')
print(f'teacher {nbytes(teacher)/1024:.0f} KB -> the final student is {nbytes(teacher)/nbytes(q):.0f}x smaller')'''),
        md("For tiny models, file overhead limits what 8-bit saves; on billion-parameter models it is close to 4x versus FP32 (2x versus BF16). PyTorch is moving this API to the `torchao` library; the idea is the same."),
        md("## Try it yourself\n\n1. Give the scratch student all 5,000 inputs *with* labels. How close does it get to the distilled one?\n2. Fine-tune the 70%-pruned teacher for a few epochs (keeping zeros at zero) and see how much accuracy returns."),
    ])

if '13.13' in which:
    build(OUT + '13-13-llm-vs-slm-matrix.ipynb', [
        intro('13.13', '13-13-llm-vs-slm-comparison-table', 'LLM vs SLM: a decision matrix',
              ['Load the comparison matrix as a table', 'Filter by your hard requirements', 'Score the options with your own weights'], 10),
        code('''import pandas as pd
m = pd.DataFrame([
  ['Frontier LLM (API)',        'very high', 'high',   'slow',   'provider cloud',  'no',  'broad reasoning, long context, agents'],
  ['Open LLM 70B+ (self-host)', 'high',      'medium', 'medium', 'your cloud',      'yes', 'private, complex tasks'],
  ['SLM 1–8B (self-host)',      'medium',    'low',    'fast',   'your cloud/edge', 'yes', 'classification, extraction, routing, high volume'],
  ['SLM on device (1–4B, 4-bit)','medium-low','very low','fast', 'device',          'yes', 'offline, private, latency-critical'],
], columns=['option', 'quality', 'cost', 'latency', 'runs where', 'weights you control', 'best for'])
pd.set_option('display.max_colwidth', 60); m'''),
        md("## Filter on must-haves"),
        code('''must = {'weights you control': 'yes'}
print(m[(m[list(must)] == pd.Series(must)).all(axis=1)]['option'].tolist())
print(m[m['latency'] == 'fast']['option'].tolist())'''),
        md("## Score with weights"),
        code('''levels = {'very low': 4, 'low': 3, 'medium-low': 2.5, 'medium': 2, 'high': 1, 'very high': 4, 'slow': 1, 'fast': 3}
def score(r, w):
    q = {'very high': 4, 'high': 3, 'medium': 2, 'medium-low': 1.5}[r['quality']]
    return w['quality'] * q + w['cost'] * levels[r['cost']] + w['latency'] * levels[r['latency']]
for team, w in {'Research desk': dict(quality=0.7, cost=0.15, latency=0.15), 'Call-center routing': dict(quality=0.3, cost=0.4, latency=0.3)}.items():
    s = m.apply(lambda r: score(r, w), axis=1)
    print(f'{team:<20} -> {m.loc[s.idxmax(), "option"]}  ({s.max():.2f})')'''),
        md("## Try it yourself\n\nAdd a row for a fine-tuned 8B SLM with `quality` = `high` on your domain, and re-run the scores."),
    ])

if '13.14' in which:
    build(OUT + '13-14-end-to-end-domain-slm.ipynb', [
        intro('13.14', '13-14-case-study-blueprint-standing-up-a-small-domain-specific-model-end-to-end', 'A domain model, end to end (in miniature)',
              ['Clean and split a domain corpus', 'Train a tokenizer and a tiny model', 'Evaluate it, decide whether it ships, and write its card'], 25, 'Uses **PyTorch** and **tokenizers** on CPU; no API key.'),
        code('%pip install -q "tokenizers>=0.21,<1"  # 1.0 removed training; 0.2x still trains BPE'),
        code(CORPUS + GPT),
        md("## 1. Data: clean, dedupe, split\n\nHold out whole documents (lines here), not random characters, so the test is honest."),
        code('''lines = list(dict.fromkeys(l.strip() for l in FIN.splitlines() if len(l.split()) >= 5))
test_lines, train_lines = lines[::6], [l for i, l in enumerate(lines) if i % 6]
print(len(train_lines), 'training lines,', len(test_lines), 'held-out lines')'''),
        md("## 2. Tokenizer"),
        code('''from tokenizers import Tokenizer, models, trainers, pre_tokenizers, decoders
tok = Tokenizer(models.BPE()); tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False); tok.decoder = decoders.ByteLevel()
tok.train_from_iterator(train_lines * 3, trainers.BpeTrainer(vocab_size=260, show_progress=False, initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
enc = lambda ls: torch.tensor([i for l in ls for i in tok.encode(l + ' ').ids])
tr, te = enc(train_lines), enc(test_lines)
print(f'vocab {tok.get_vocab_size()}, {len(tr):,} training tokens, {len(te):,} held-out tokens')'''),
        md("## 3. Pretrain"),
        code('''model = TinyGPT(tok.get_vocab_size(), ctx=24, d=64, layers=2)
train(model, tr, steps=300, bs=16, log_every=150)
ppl = perplexity(model, te); base = tok.get_vocab_size()
print(f'held-out perplexity {ppl:.1f} (a uniform guess would be {base})')'''),
        md("## 4. Ship gate\n\nAgree the bar before training. Here: held-out perplexity well below uniform, and no training lines regurgitated verbatim."),
        code('''@torch.no_grad()
def generate(prompt, n=30):
    ids = torch.tensor([tok.encode(prompt).ids])
    for _ in range(n): ids = torch.cat([ids, model(ids[:, -model.ctx:])[:, -1].argmax(-1, keepdim=True)], 1)
    return tok.decode(ids[0].tolist())
out = generate('The borrower')
memorized = any(l[:40] in out for l in train_lines)
gates = {'perplexity < 25% of uniform': ppl < 0.25 * base, 'no verbatim training text': not memorized}
print('sample:', out); [print(('PASS ' if v else 'FAIL ') + k) for k, v in gates.items()]
print('Decision:', 'gates pass: move on to task evals' if all(gates.values()) else 'STOP: more data or regularization')'''),
        md("Both gates pass, yet the sample is barely English. A gate is only as good as its checks: perplexity against a uniform guess is a low bar. A real ship gate adds task evaluations (13.9, 18.1) and a human read of samples, and those would stop this model."),
        md("## 5. Card"),
        code('''print(f"""# acme-loans-tiny
Data: {len(train_lines)} cleaned, deduplicated lines of loan terms; {len(test_lines)} held out by document
Tokenizer: byte-level BPE, vocab {base}
Model: {sum(p.numel() for p in model.parameters()):,} parameters, 2 layers, context 24
Eval: held-out perplexity {ppl:.1f}; memorization check {'failed' if memorized else 'passed'}
Status: teaching example, not for use""")'''),
        md("## Try it yourself\n\n1. Add dropout or train fewer steps. Can you pass the memorization gate?\n2. Paste a few pages of your own (non-confidential) domain text into `FIN` and re-run everything."),
    ])

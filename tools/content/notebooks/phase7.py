import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-7/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/finetuning-alignment/'


def intro(ch, slug, title, does, minutes, extra=''):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 7 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Everything runs on a CPU in Colab with PyTorch and scikit-learn; no GPU, keys or downloads are needed. Small models stand in for large ones so the mechanics are visible in seconds.{extra}""")


md = lambda t: ('md', t)
which = sys.argv[1:] or [f'7.{i}' for i in range(1, 8)]
DIG = """import numpy as np, torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
_ = torch.manual_seed(0); np.random.seed(0)
X, y = load_digits(return_X_y=True); X = (X / 16.0).astype(np.float32)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
Xtr, Xte, ytr, yte = map(torch.tensor, (Xtr, Xte, ytr, yte))
def acc(m, X, y):
    with torch.no_grad(): return (m(X).argmax(1) == y).float().mean().item()
def train(m, X, y, steps=300, lr=1e-2, params=None):
    opt = torch.optim.Adam(params if params is not None else m.parameters(), lr=lr)
    for _ in range(steps):
        i = torch.randint(0, len(X), (128,))
        loss = torch.nn.functional.cross_entropy(m(X[i]), y[i]); opt.zero_grad(); loss.backward(); opt.step()
    return m"""

if '7.1' in which:
    build(OUT + '7-1-knowledge-or-behavior.ipynb', [
        intro('7.1', '7-1-fine-tune-vs-prompt-vs-rag-decision-framework', 'Knowledge problem or behavior problem?',
              ['Fine-tune a small model to "know" a policy, then change the policy', 'Compare with looking the policy up at answer time',
               'Work out when fine-tuning a format pays for itself'], 10),
        ('code', "import numpy as np, torch\n_ = torch.manual_seed(0)"),
        md("## 1. Facts in the weights go stale\nA tiny model learns to map 6 product codes to their fee tier. Then two fees change."),
        ('code', """codes = torch.arange(6); tiers_2025 = torch.tensor([0, 1, 2, 0, 1, 2]); tiers_2026 = torch.tensor([0, 2, 2, 1, 1, 2])
model = torch.nn.Sequential(torch.nn.Embedding(6, 8), torch.nn.Linear(8, 3))
opt = torch.optim.Adam(model.parameters(), 0.05)
for _ in range(200):
    loss = torch.nn.functional.cross_entropy(model(codes), tiers_2025); opt.zero_grad(); loss.backward(); opt.step()
pred = model(codes).argmax(1)
print('fine-tuned answers match 2025 policy:', (pred == tiers_2025).sum().item(), 'of 6')
print('fine-tuned answers match 2026 policy:', (pred == tiers_2026).sum().item(), 'of 6  (stale until retrained)')
lookup = {int(c): int(t) for c, t in zip(codes, tiers_2026)}
print('retrieval from the current table:     ', sum(lookup[int(c)] == int(t) for c, t in zip(codes, tiers_2026)), 'of 6')"""),
        md("## 2. When fine-tuning a format pays off\nA few-shot prompt teaches a report format using 2,500 tokens of examples on every call. A fine-tuned model needs none. Illustrative prices."),
        ('code', """example_tokens, price = 2_500, 3 / 1e6
upfront = 15_000; hosting = 1_500   # one-off training and evaluation; monthly serving premium
for rpd in [500, 5_000, 50_000]:
    saved = rpd * 30 * example_tokens * price
    payback = f'{upfront / (saved - hosting):.1f} months' if saved > hosting else 'never (savings below hosting cost)'
    print(f'{rpd:6,d} requests/day: examples cost ${saved:8,.0f}/month; fine-tune pays back: {payback}')"""),
        md("""Fine-tuning is for **behavior** (format, style, consistent judgment). Facts that change belong in retrieval.

## Try it yourself
- Retrain the model on the 2026 tiers. How many steps until it is right, and what if the policy changes monthly?
- Find the request volume at which fine-tuning pays back in 3 months."""),
    ])

if '7.2' in which:
    build(OUT + '7-2-lora-from-scratch.ipynb', [
        intro('7.2', '7-2-full-fine-tuning-vs-peft-compared', 'LoRA from scratch',
              ['Pretrain a small network, then adapt it to a new task', 'Compare full fine-tuning with LoRA adapters of different ranks',
               'Count trainable parameters and measure accuracy'], 15),
        ('code', DIG),
        md("## 1. Pretrain on task A: recognize the digit"),
        ('code', """base = torch.nn.Sequential(torch.nn.Linear(64, 256), torch.nn.ReLU(), torch.nn.Linear(256, 256), torch.nn.ReLU(), torch.nn.Linear(256, 10))
train(base, Xtr, ytr, steps=600)
print(f'task A accuracy: {acc(base, Xte, yte):.1%}')
yB_tr, yB_te = (ytr * 7 + 3) % 10, (yte * 7 + 3) % 10      # task B: a new labeling scheme over the same images
print(f'task B accuracy before adapting: {acc(base, Xte, yB_te):.1%}')"""),
        md("## 2. LoRA: freeze W, learn a small update B·A"),
        ('code', """import copy
class LoRA(torch.nn.Module):
    def __init__(self, lin, r, alpha=None):
        super().__init__(); self.lin = lin
        for p in lin.parameters(): p.requires_grad = False
        self.A = torch.nn.Parameter(torch.randn(r, lin.in_features) * 0.01)
        self.B = torch.nn.Parameter(torch.zeros(lin.out_features, r))
        self.scale = (alpha or r) / r
    def forward(self, x): return self.lin(x) + (x @ self.A.T @ self.B.T) * self.scale
def with_lora(r):
    m = copy.deepcopy(base)
    for i in (0, 2, 4): m[i] = LoRA(m[i], r)
    return m
count = lambda ps: sum(p.numel() for p in ps)
results = []
full = copy.deepcopy(base); train(full, Xtr, yB_tr, steps=400, lr=3e-3)
results.append(('full fine-tune', count(full.parameters()), acc(full, Xte, yB_te)))
for r in (1, 4, 8):
    m = with_lora(r); ps = [p for p in m.parameters() if p.requires_grad]
    train(m, Xtr, yB_tr, steps=400, lr=1e-2, params=ps)
    results.append((f'LoRA rank {r}', count(ps), acc(m, Xte, yB_te)))
print('method           trainable params   share of model   task B accuracy')
total = count(base.parameters())
for n, p, a in results: print(f'{n:16s} {p:16,d}   {p / total:13.1%}   {a:14.1%}')"""),
        md("""LoRA trains a small fraction of the parameters and gets close to full fine-tuning. Each adapter is a few kilobytes, so one base model can serve many adapters.

## Try it yourself
- Apply LoRA to the last layer only. How much accuracy do you lose?
- Try rank 16. Is it worth the extra parameters here?"""),
    ])

if '7.3' in which:
    build(OUT + '7-3-dpo-toy.ipynb', [
        intro('7.3', '7-3-alignment-techniques-deep-dive', 'Preference tuning with DPO',
              ['Start from a reference policy over four answer styles', 'Train on preference pairs with the DPO loss',
               'Watch preferred answers rise while staying close to the reference'], 10),
        ('code', "import torch\n_ = torch.manual_seed(0)"),
        md("## 1. A toy policy\nFor a customer question the model can answer in one of four styles. The reference (instruction-tuned) model prefers a long, hedging style."),
        ('code', """styles = ['concise + correct + cites policy', 'long and hedging', 'concise but no source', 'overconfident guess']
ref_logits = torch.tensor([0.2, 1.0, 0.4, 0.3])
policy = torch.nn.Parameter(ref_logits.clone())
probs = lambda z: torch.softmax(z, 0)
print('reference:', {s[:24]: round(p, 2) for s, p in zip(styles, probs(ref_logits).tolist())})"""),
        md("## 2. Preference pairs from reviewers\nEach pair says which of two answers a reviewer preferred."),
        ('code', """pairs = [(0, 1)] * 40 + [(0, 2)] * 30 + [(2, 3)] * 20 + [(1, 3)] * 10      # (chosen, rejected)
beta = 0.5
opt = torch.optim.Adam([policy], lr=0.05)
logp_ref = torch.log_softmax(ref_logits, 0)
for step in range(301):
    logp = torch.log_softmax(policy, 0)
    loss = 0
    for c, r in pairs:
        margin = beta * ((logp[c] - logp_ref[c]) - (logp[r] - logp_ref[r]))
        loss = loss - torch.nn.functional.logsigmoid(margin)
    loss = loss / len(pairs)
    opt.zero_grad(); loss.backward(); opt.step()
    if step in (0, 100, 300):
        p = probs(policy.detach()); kl = (p * (torch.log(p) - logp_ref)).sum()
        print(f'step {step:3d}: ' + '  '.join(f'{s[:14]}={v:.2f}' for s, v in zip(styles, p.tolist())) + f'   KL from reference={kl:.2f}')"""),
        md("""DPO raises the probability of preferred answers using pairs directly, with no separate reward model or reinforcement-learning loop. β controls how far the policy may move from the reference: higher β keeps it closer.

## Try it yourself
- Set β to 0.1 and to 2.0. How do the final probabilities and KL change?
- Add 20 noisy pairs preferring the overconfident guess. What happens?"""),
    ])

if '7.4' in which:
    build(OUT + '7-4-forgetting-and-replay.ipynb', [
        intro('7.4', '7-4-domain-adaptation-continual-pretraining', 'Catastrophic forgetting and replay',
              ['Train a model on one domain, then continue training on another', 'Measure how much it forgets the first domain',
               'Mix in a little old data (replay) and measure again'], 10),
        ('code', DIG),
        md("## 1. Domain A (digits 0–4), then domain B (digits 5–9)"),
        ('code', """A_tr, B_tr = ytr < 5, ytr >= 5
A_te, B_te = yte < 5, yte >= 5
def fresh():
    _ = torch.manual_seed(0)
    return torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 10))
m = fresh(); train(m, Xtr[A_tr], ytr[A_tr], steps=400)
print(f'after domain A: accuracy on A {acc(m, Xte[A_te], yte[A_te]):.1%}')
train(m, Xtr[B_tr], ytr[B_tr], steps=400)
print(f'after continuing on B only: accuracy on A {acc(m, Xte[A_te], yte[A_te]):.1%}, on B {acc(m, Xte[B_te], yte[B_te]):.1%}')"""),
        md("## 2. Replay: keep a little of domain A in the mix"),
        ('code', """for share in (0.05, 0.2):
    m = fresh(); train(m, Xtr[A_tr], ytr[A_tr], steps=400)
    idxA = torch.where(A_tr)[0]; idxB = torch.where(B_tr)[0]
    keep = idxA[torch.randperm(len(idxA))[:int(share * len(idxB))]]
    mix = torch.cat([idxB, keep])
    train(m, Xtr[mix], ytr[mix], steps=400)
    print(f'replay {share:.0%} old data: accuracy on A {acc(m, Xte[A_te], yte[A_te]):.1%}, on B {acc(m, Xte[B_te], yte[B_te]):.1%}')"""),
        md("""Continuing to train on new data overwrites old skills. A small replay of earlier data, lower learning rates or adapters (7.2) protect them. Always re-test old capabilities after domain adaptation.

## Try it yourself
- Lower the learning rate in the second stage to 1e-3 without replay. How much is retained?
- Try 1% replay. Is it enough?"""),
    ])

if '7.5' in which:
    build(OUT + '7-5-compression.ipynb', [
        intro('7.5', '7-5-model-compression-distillation-quantization-pruning', 'Quantize, prune and distill a model',
              ['Quantize weights to 8 and 4 bits and measure accuracy', 'Prune the smallest weights and measure accuracy',
               'Distill a large model into a small one with soft targets'], 15),
        ('code', DIG),
        ('code', """teacher = torch.nn.Sequential(torch.nn.Linear(64, 512), torch.nn.ReLU(), torch.nn.Linear(512, 512), torch.nn.ReLU(), torch.nn.Linear(512, 10))
train(teacher, Xtr, ytr, steps=800, lr=3e-3)
nparams = sum(p.numel() for p in teacher.parameters())
print(f'teacher: {nparams:,} parameters, accuracy {acc(teacher, Xte, yte):.1%}')"""),
        md("## 1. Quantization"),
        ('code', """import copy
def quantize(m, bits):
    q = copy.deepcopy(m)
    with torch.no_grad():
        for p in q.parameters():
            levels = 2 ** (bits - 1) - 1; s = p.abs().max() / levels
            p.copy_(torch.round(p / s).clamp(-levels, levels) * s)
    return q
for bits in (8, 4, 2):
    print(f'{bits}-bit weights: accuracy {acc(quantize(teacher, bits), Xte, yte):.1%}, size {nparams * bits / 8 / 1e3:,.0f} KB vs {nparams * 4 / 1e3:,.0f} KB at 32-bit')"""),
        md("## 2. Magnitude pruning"),
        ('code', """def prune(m, frac):
    q = copy.deepcopy(m)
    with torch.no_grad():
        for p in q.parameters():
            if p.dim() == 2:
                k = int(frac * p.numel()); thr = p.abs().flatten().kthvalue(k).values; p[p.abs() <= thr] = 0
    return q
for frac in (0.5, 0.8, 0.95):
    print(f'prune {frac:.0%} of weights: accuracy {acc(prune(teacher, frac), Xte, yte):.1%}')"""),
        md("## 3. Distillation: a small student learns from the teacher's soft probabilities"),
        ('code', """def student(): _ = torch.manual_seed(1); return torch.nn.Sequential(torch.nn.Linear(64, 32), torch.nn.ReLU(), torch.nn.Linear(32, 10))
few = torch.randperm(len(Xtr))[:200]                       # the student sees only 200 labeled examples
s_hard = train(student(), Xtr[few], ytr[few], steps=600)
s_soft = student(); opt = torch.optim.Adam(s_soft.parameters(), 1e-2); T = 4.0
with torch.no_grad(): soft = torch.softmax(teacher(Xtr) / T, 1)
for _ in range(600):
    i = torch.randint(0, len(Xtr), (128,))                   # teacher labels any unlabeled image
    loss = torch.nn.functional.kl_div(torch.log_softmax(s_soft(Xtr[i]) / T, 1), soft[i], reduction='batchmean') * T * T
    opt.zero_grad(); loss.backward(); opt.step()
ns = sum(p.numel() for p in student().parameters())
print(f'student ({ns:,} params, {nparams // ns}x smaller), 200 labels only: {acc(s_hard, Xte, yte):.1%}')
print(f'student distilled from the teacher on unlabeled images: {acc(s_soft, Xte, yte):.1%}')"""),
        md("""Quantization and pruning shrink a model with little loss up to a point, then accuracy falls off a cliff. Distillation transfers a large model's behavior into a much smaller one. Always measure on your own evaluation set after compressing.

## Try it yourself
- Quantize to 3 bits. Where is the cliff for this model?
- Prune 80% and fine-tune for 100 steps. How much accuracy comes back?"""),
    ])

if '7.6' in which:
    build(OUT + '7-6-evaluating-fine-tunes.ipynb', [
        intro('7.6', '7-6-evaluating-benchmarking-fine-tuned-models', 'Evaluating a fine-tune properly',
              ['Measure the target task and a general-capability check before and after fine-tuning', 'Put confidence intervals on a small evaluation set',
               'Check an evaluation set for contamination with the training data'], 15),
        ('code', DIG + "\nimport copy"),
        md("## 1. Task gain, capability loss\nThe base model knows all digits. The fine-tune is trained hard on a narrow task: telling 3s from 8s."),
        ('code', """base = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 10))
train(base, Xtr, ytr, steps=600)
narrow_tr = (ytr == 3) | (ytr == 8); narrow_te = (yte == 3) | (yte == 8)
ft = copy.deepcopy(base); train(ft, Xtr[narrow_tr], ytr[narrow_tr], steps=600, lr=1e-2)
for name, m in [('base', base), ('fine-tuned', ft)]:
    print(f'{name:10s} target task (3 vs 8): {acc(m, Xte[narrow_te], yte[narrow_te]):.1%}   general (all digits): {acc(m, Xte, yte):.1%}')"""),
        md("## 2. How sure are we? Bootstrap a confidence interval"),
        ('code', """rng = np.random.default_rng(0)
def ci(correct, n_boot=2000):
    c = np.array(correct); b = [rng.choice(c, len(c)).mean() for _ in range(n_boot)]
    return np.percentile(b, [2.5, 97.5])
with torch.no_grad(): correct = (ft(Xte).argmax(1) == yte).numpy()
for n in (50, 200, len(correct)):
    lo, hi = ci(correct[:n])
    print(f'{n:4d} test cases: accuracy {correct[:n].mean():.1%}, 95% interval {lo:.1%} to {hi:.1%}')"""),
        md("## 3. Contamination check\nIf test questions leaked into training data, scores are inflated. Compare word 8-grams."),
        ('code', """train_docs = ['the customer may dispute a card charge within sixty days of the statement date',
              'wire transfers above the daily limit require a signed agreement from the client']
test_items = ['can a customer dispute a card charge within sixty days of the statement date',
              'what is required for wire transfers above the daily limit',
              'how long are call recordings retained by the bank']
def ngrams(s, n=8):
    w = s.split(); return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}
train_grams = set().union(*[ngrams(d) for d in train_docs])
for t in test_items:
    hit = len(ngrams(t) & train_grams)
    print(f'{"CONTAMINATED" if hit else "clean":12s} ({hit} shared 8-grams)  {t}')"""),
        md("""Check the target task, general capabilities and safety; report intervals, not just point scores; and keep test data out of training data.

## Try it yourself
- Fine-tune with 1/10 of the learning rate. Does the general score hold up better?
- How many test cases do you need for a ±2-point interval?"""),
    ])

if '7.7' in which:
    build(OUT + '7-7-serving-and-rollout.ipynb', [
        intro('7.7', '7-7-deployment-considerations-for-custom-models', 'Serving many fine-tunes and rolling out safely',
              ['Compare memory for merged models versus one base with many LoRA adapters', 'Simulate a canary rollout and see how fast a regression is detected',
               'Choose canary size against detection time'], 10),
        ('code', "import numpy as np\nrng = np.random.default_rng(0)"),
        md("## 1. Twelve fine-tunes of an 8B model"),
        ('code', """base_gb = 8e9 * 2 / 1e9          # 16-bit weights
adapter_gb = 2 * 32 * 4096 * 16 * 4 * 2 / 1e9   # rank 16 on 4 matrices in 32 layers, 16-bit
for n in (1, 4, 12):
    print(f'{n:2d} fine-tunes: merged copies {n * base_gb:6.1f} GB   vs   one base + adapters {base_gb + n * adapter_gb:5.1f} GB')
print(f'(one adapter ≈ {adapter_gb * 1000:.0f} MB)')"""),
        md("## 2. Canary rollout: how fast do we notice a regression?\nThe old model fails 2% of requests; the new one silently fails 4%. 20,000 requests an hour."),
        ('code', """def minutes_to_detect(canary_share, base=0.02, new=0.04, rph=20_000, z=3.0):
    for m in range(1, 24 * 60):
        n = rph / 60 * canary_share * m
        se = np.sqrt(base * (1 - base) / n)
        if (new - base) / se > z: return m
    return None
for share in (0.01, 0.05, 0.25):
    m = minutes_to_detect(share)
    print(f'canary {share:4.0%} of traffic: regression detected after about {m} minutes; requests sent to the bad model by then: {int(20_000 / 60 * share * m):,}')"""),
        md("""Bigger canaries detect problems faster but expose more users. Shadow traffic (send copies, do not show results) finds problems with zero exposure, but only for metrics you can compute without users.

## Try it yourself
- Make the regression smaller (2% → 2.5%). How long does a 5% canary take?
- How many adapters fit in an 80 GB GPU next to one 8B base model?"""),
    ])

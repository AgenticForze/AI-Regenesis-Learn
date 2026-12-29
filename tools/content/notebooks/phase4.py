import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-4/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/generative-ai-foundations/'


def intro(ch, slug, title, does, minutes, extra=''):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 4 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Everything used here comes with Google Colab; no GPU and no downloads are needed.{extra}""")


md = lambda t: ('md', t)
which = sys.argv[1:] or ['4.1', '4.2', '4.3', '4.4', '4.5', '4.6', '4.7']

RING = '''import numpy as np, torch
_ = torch.manual_seed(0); np.random.seed(0)
centers = np.array([[np.cos(a), np.sin(a)] for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)]) * 2.0
def sample_ring(n):
    idx = np.random.randint(0, 8, n)
    return (centers[idx] + 0.08 * np.random.randn(n, 2)).astype(np.float32), idx
def coverage(x):
    d = np.linalg.norm(x[:, None, :] - centers[None], axis=2)
    near = d.min(1) < 0.3
    modes = len(set(d.argmin(1)[near]))
    return modes, near.mean()
data, _ = sample_ring(4000)
print('8 clusters on a ring, 4,000 training points')'''

if '4.1' in which:
    build(OUT + '4-1-generative-vs-discriminative.ipynb', [
        intro('4.1', '4-1-what-is-generative-ai-generative-vs-discriminative-models', 'Generative versus discriminative',
              ['Train a discriminative classifier and a generative model on the same data', 'See that only the generative model can create new examples',
               'Measure mode collapse: a generator that covers too little of the data'], 10),
        ('code', "import numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.mixture import GaussianMixture\nnp.random.seed(0)"),
        md("## 1. Two kinds of customer\nEach point is a customer described by two numbers. Class 1 customers defaulted."),
        ('code', """n = 1000
X0 = np.random.randn(n, 2) * [1.0, 0.6] + [0, 0]
X1 = np.random.randn(n, 2) * [0.6, 1.0] + [2.5, 1.5]
X = np.vstack([X0, X1]); y = np.array([0] * n + [1] * n)
idx = np.random.permutation(2 * n); tr, te = idx[:1500], idx[1500:]
print('training points:', len(tr), ' test points:', len(te))"""),
        md("## 2. Discriminative: learn P(class | input)"),
        ('code', """clf = LogisticRegression().fit(X[tr], y[tr])
print(f'logistic regression test accuracy: {clf.score(X[te], y[te]):.1%}')
print('can it create a new customer? It has no method for that:', hasattr(clf, 'sample'))"""),
        md("## 3. Generative: learn what each class looks like, P(input | class)"),
        ('code', """gens = {c: GaussianMixture(1, random_state=0).fit(X[tr][y[tr] == c]) for c in (0, 1)}
prior = np.bincount(y[tr]) / len(tr)
def predict(Xq):
    scores = np.stack([gens[c].score_samples(Xq) + np.log(prior[c]) for c in (0, 1)], 1)
    return scores.argmax(1)
print(f'generative model (Bayes rule) test accuracy: {(predict(X[te]) == y[te]).mean():.1%}')
new, _ = gens[1].sample(5)
print('five brand-new synthetic class-1 customers:')
print(np.round(new, 2))"""),
        md("Both classify about equally well. Only the generative model can **sample** new examples, because it learned how the data itself is spread out."),
        md("## 4. Mode collapse\nReal class-1 data has two kinds of defaulter. A generator that only learned one of them produces convincing samples but misses half the population."),
        ('code', """A = np.random.randn(500, 2) * 0.3 + [3, 0]
B = np.random.randn(500, 2) * 0.3 + [0, 3]
real = np.vstack([A, B])
good = GaussianMixture(2, random_state=0).fit(real)
collapsed = GaussianMixture(1, random_state=0).fit(A)   # only ever saw one mode
def share_near_B(gen):
    s, _ = gen.sample(2000)
    return (np.linalg.norm(s - [0, 3], axis=1) < 1).mean()
print(f'real data near mode B:        {(np.linalg.norm(real - [0, 3], axis=1) < 1).mean():.0%}')
print(f'good generator near mode B:   {share_near_B(good):.0%}')
print(f'collapsed generator near B:   {share_near_B(collapsed):.0%}')"""),
        md("""Every sample from the collapsed generator looks realistic, so a quick look will not catch it. You have to measure **coverage**.

## Try it yourself
- Give the generative model 3 components per class. Does accuracy change?
- Train a fraud model on the collapsed synthetic data and test it on mode B. What happens?"""),
    ])

if '4.2' in which:
    build(OUT + '4-2-four-families-on-a-ring.ipynb', [
        intro('4.2', '4-2-generative-model-families-compared-llms-diffusion-gans-vaes', 'GAN, VAE and diffusion on the same data',
              ['Train a tiny GAN, VAE and diffusion model on 8 clusters', 'Measure how many clusters each one covers and how sharp its samples are',
               'Compare how many network calls each needs to make one sample'], 20),
        ('code', RING),
        ('code', """def mlp(i, o, h=128):
    return torch.nn.Sequential(torch.nn.Linear(i, h), torch.nn.ReLU(), torch.nn.Linear(h, h), torch.nn.ReLU(), torch.nn.Linear(h, o))
X = torch.tensor(data)
results = {}"""),
        md("## 1. GAN: a generator and a critic train against each other"),
        ('code', """torch.manual_seed(1)
G, D = mlp(2, 2), mlp(2, 1)
og, od = torch.optim.Adam(G.parameters(), 1e-3, betas=(0.5, 0.9)), torch.optim.Adam(D.parameters(), 1e-3, betas=(0.5, 0.9))
bce = torch.nn.BCEWithLogitsLoss()
for step in range(3000):
    real = X[torch.randint(0, len(X), (256,))]
    fake = G(torch.randn(256, 2))
    ld = bce(D(real), torch.ones(256, 1)) + bce(D(fake.detach()), torch.zeros(256, 1))
    od.zero_grad(); ld.backward(); od.step()
    lg = bce(D(fake), torch.ones(256, 1))
    og.zero_grad(); lg.backward(); og.step()
with torch.no_grad():
    s = G(torch.randn(2000, 2)).numpy()
results['GAN'] = (*coverage(s), 1)
print('GAN: clusters covered %d of 8, samples near a cluster %.0f%%' % (results['GAN'][0], 100 * results['GAN'][1]))"""),
        md("## 2. VAE: compress to a small code, then reconstruct"),
        ('code', """torch.manual_seed(1)
enc, dec = mlp(2, 4), mlp(2, 2)
opt = torch.optim.Adam(list(enc.parameters()) + list(dec.parameters()), 1e-3)
for step in range(4000):
    x = X[torch.randint(0, len(X), (256,))]
    mu, logv = enc(x).chunk(2, 1)
    z = mu + torch.randn_like(mu) * (0.5 * logv).exp()
    rec = ((dec(z) - x) ** 2).sum(1).mean()
    kl = (-0.5 * (1 + logv - mu ** 2 - logv.exp()).sum(1)).mean()
    loss = rec + 0.05 * kl
    opt.zero_grad(); loss.backward(); opt.step()
with torch.no_grad():
    s = dec(torch.randn(2000, 2)).numpy()
results['VAE'] = (*coverage(s), 1)
print('VAE: clusters covered %d of 8, samples near a cluster %.0f%%' % (results['VAE'][0], 100 * results['VAE'][1]))"""),
        md("## 3. Diffusion: learn to remove noise, step by step"),
        ('code', """torch.manual_seed(1)
T = 100
betas = torch.linspace(1e-4, 0.05, T); alphas = 1 - betas; abar = torch.cumprod(alphas, 0)
net = mlp(3, 2)
opt = torch.optim.Adam(net.parameters(), 1e-3)
for step in range(6000):
    x0 = X[torch.randint(0, len(X), (256,))]
    t = torch.randint(0, T, (256,))
    eps = torch.randn_like(x0)
    xt = abar[t].sqrt()[:, None] * x0 + (1 - abar[t]).sqrt()[:, None] * eps
    loss = ((net(torch.cat([xt, t[:, None] / T], 1)) - eps) ** 2).mean()
    opt.zero_grad(); loss.backward(); opt.step()
with torch.no_grad():
    x = torch.randn(2000, 2)
    for t in reversed(range(T)):
        e = net(torch.cat([x, torch.full((2000, 1), t / T)], 1))
        x = (x - betas[t] / (1 - abar[t]).sqrt() * e) / alphas[t].sqrt()
        if t > 0:
            x = x + betas[t].sqrt() * torch.randn_like(x)
s = x.numpy()
results['Diffusion'] = (*coverage(s), T)
print('Diffusion: clusters covered %d of 8, samples near a cluster %.0f%%' % (results['Diffusion'][0], 100 * results['Diffusion'][1]))"""),
        md("## 4. Side by side"),
        ('code', """print('family      clusters covered   samples near a cluster   network calls per sample')
for k, (m, q, calls) in results.items():
    print(f'{k:10s}  {m:8d} of 8      {q:16.0%}        {calls:10d}')"""),
        md("""On this easy, two-dimensional problem all three cover every cluster. The differences are in quality and speed: the GAN is sharp and needs one network call, the VAE spreads many samples between clusters (blur), and diffusion is sharp but needs 100 calls per sample. On real, high-dimensional data GANs are much harder to train and prone to mode collapse (chapter 4.1). That is the **generative trilemma**.

## Try it yourself
- Raise the GAN's learning rate to 1e-2. Does training become unstable or drop clusters?
- Sample the diffusion model with only 20 steps (and a matching schedule). What happens to quality?"""),
    ])

if '4.3' in which:
    build(OUT + '4-3-decoding-strategies.ipynb', [
        intro('4.3', '4-3-how-llms-generate-text-decoding-strategies', 'Greedy, temperature, top-k, top-p and speculative decoding',
              ['Apply each decoding rule to one next-token distribution', 'Generate with a small language model and measure repetition',
               'Simulate speculative decoding and count how many tokens each big-model call yields'], 15),
        ('code', "import numpy as np, collections, re\nrng = np.random.default_rng(0)"),
        md("## 1. One next-token distribution, five rules"),
        ('code', """tokens = ['approved', 'declined', 'pending', 'reviewed', 'escalated', 'frozen', 'paused', 'closed']
logits = np.array([3.0, 2.4, 1.6, 1.2, 0.5, 0.0, -0.5, -1.0])
def softmax(z, T=1.0):
    e = np.exp((z - z.max()) / T); return e / e.sum()
for T in (0.5, 1.0, 1.5):
    print(f'temperature {T}:', ' '.join(f'{t}={p:.2f}' for t, p in zip(tokens, softmax(logits, T)) if p > 0.01))
p = softmax(logits)
print('\\ngreedy picks:', tokens[p.argmax()])
k = 3
print(f'top-{k} keeps:', [tokens[i] for i in np.argsort(-p)[:k]])
order = np.argsort(-p); cum = np.cumsum(p[order])
keep = order[:np.searchsorted(cum, 0.9) + 1]
print('top-p (0.9) keeps:', [tokens[i] for i in keep], f'covering {p[keep].sum():.0%} of the probability')"""),
        md("## 2. A small language model\nA word-level model trained on short loan-officer notes: it predicts each word from the two before it."),
        ('code', """import random
random.seed(0)
subj = ['the customer', 'the applicant', 'the client']
verbs = ['asked about', 'applied for', 'was approved for', 'was declined for', 'called about']
objs = ['a mortgage', 'a car loan', 'a credit card', 'an overdraft', 'a personal loan']
ends = ['and the bank reviewed the file', 'and the officer called back', 'and the file was closed', 'and the request was escalated']
text = ' . '.join(f'{random.choice(subj)} {random.choice(verbs)} {random.choice(objs)} {random.choice(ends)}' for _ in range(3000)) + ' .'
w = text.split()
tri = collections.defaultdict(collections.Counter)
for a, b, c in zip(w, w[1:], w[2:]):
    tri[a, b][c] += 1

def generate(mode, n=40, T=1.0, top_p=0.9, seed=0):
    r = np.random.default_rng(seed)
    out = ['the', 'customer']
    for _ in range(n):
        cands = tri[out[-2], out[-1]]
        ws = list(cands); counts = np.array([cands[x] for x in ws], float)
        p = counts ** (1 / T); p /= p.sum()
        if mode == 'greedy':
            nxt = ws[int(p.argmax())]
        else:
            o = np.argsort(-p); keep = o[:np.searchsorted(np.cumsum(p[o]), top_p) + 1]
            q = p[keep] / p[keep].sum(); nxt = ws[keep[r.choice(len(keep), p=q)]]
        out.append(nxt)
    return ' '.join(out)

def distinct2(s):
    b = list(zip(s.split(), s.split()[1:])); return len(set(b)) / len(b)
g = generate('greedy'); s = generate('sample')
print('GREEDY: ', g[:200]); print(f'distinct word pairs: {distinct2(g):.0%}\\n')
print('TOP-P:  ', s[:200]); print(f'distinct word pairs: {distinct2(s):.0%}')"""),
        md("Greedy always takes the most likely continuation, so it falls into a loop. Sampling with top-p stays varied while skipping unlikely words."),
        md("## 3. Speculative decoding\nA small **draft** model proposes 4 tokens; the big **target** model checks them in one call and keeps the longest agreeing prefix. The output follows exactly the target model's distribution."),
        ('code', """def speculative(accept_rate, k=4, n_tokens=10000, seed=0):
    r = np.random.default_rng(seed); produced = calls = 0
    while produced < n_tokens:
        calls += 1
        accepted = 0
        while accepted < k and r.random() < accept_rate:
            accepted += 1
        produced += accepted + 1          # the target always adds one token of its own
    return produced / calls
for a in (0.5, 0.7, 0.9):
    print(f'draft agrees {a:.0%} of the time -> {speculative(a):.2f} tokens per big-model call (plain decoding: 1.00)')"""),
        md("""## Try it yourself
- Set the temperature to 0.3 in `generate('sample', T=0.3)`. Does it start to loop like greedy?
- Raise `k` to 8 in the speculative simulation. When does it stop helping?"""),
    ])

if '4.4' in which:
    build(OUT + '4-4-guided-diffusion.ipynb', [
        intro('4.4', '4-4-multimodal-generative-ai-text-to-image-text-to-video-speech', 'Conditioning and classifier-free guidance',
              ['Train a tiny diffusion model that takes a "prompt" (a cluster label)', 'Turn up classifier-free guidance and measure how often samples match the prompt',
               'Work out how many tokens a minute of generated speech needs'], 20),
        ('code', RING.replace("print('8 clusters on a ring, 4,000 training points')", "_, labels = sample_ring(1)\ndata, labels = sample_ring(6000)\nprint('8 clusters; the label is the prompt: which cluster we want')")),
        md("## 1. A conditional diffusion model\nDuring training the label is hidden 20% of the time, so the same network also learns an **unconditional** prediction. That is what classifier-free guidance needs."),
        ('code', """X = torch.tensor(data); Y = torch.tensor(labels)
T = 100
betas = torch.linspace(1e-4, 0.05, T); alphas = 1 - betas; abar = torch.cumprod(alphas, 0)
emb = torch.nn.Embedding(9, 16)                 # 8 prompts + 1 'no prompt'
net = torch.nn.Sequential(torch.nn.Linear(2 + 1 + 16, 128), torch.nn.ReLU(), torch.nn.Linear(128, 128), torch.nn.ReLU(), torch.nn.Linear(128, 2))
opt = torch.optim.Adam(list(net.parameters()) + list(emb.parameters()), 1e-3)
def eps_pred(x, t, c):
    return net(torch.cat([x, t, emb(c)], 1))
for step in range(8000):
    i = torch.randint(0, len(X), (256,))
    x0, c = X[i], Y[i].clone()
    c[torch.rand(256) < 0.2] = 8
    t = torch.randint(0, T, (256,)); eps = torch.randn_like(x0)
    xt = abar[t].sqrt()[:, None] * x0 + (1 - abar[t]).sqrt()[:, None] * eps
    loss = ((eps_pred(xt, t[:, None] / T, c) - eps) ** 2).mean()
    opt.zero_grad(); loss.backward(); opt.step()
print('trained; final loss', round(loss.item(), 3))"""),
        md("## 2. Turn up the guidance\nGuided noise estimate = unconditional + w × (conditional − unconditional)."),
        ('code', """def sample(prompt, w, n=1000):
    torch.manual_seed(0)
    x = torch.randn(n, 2); c = torch.full((n,), prompt); u = torch.full((n,), 8)
    with torch.no_grad():
        for t in reversed(range(T)):
            tt = torch.full((n, 1), t / T)
            e = eps_pred(x, tt, u) + w * (eps_pred(x, tt, c) - eps_pred(x, tt, u))
            x = (x - betas[t] / (1 - abar[t]).sqrt() * e) / alphas[t].sqrt()
            if t > 0: x = x + betas[t].sqrt() * torch.randn_like(x)
    return x.numpy()
print('guidance w   samples in the requested cluster')
for w in (0.0, 1.0, 3.0, 6.0):
    hits = np.mean([(np.linalg.norm(sample(p, w, 400) - centers[p], axis=1) < 0.4).mean() for p in range(8)])
    print(f'{w:9.1f}   {hits:20.0%}')"""),
        md("At w = 0 the prompt is ignored, so only about 1 in 8 samples land in the right cluster by chance. With guidance on, samples follow the prompt; this toy problem is easy, so w = 1 is already enough. Text-to-image models do the same thing with a text embedding instead of a cluster label; too much guidance makes images over-saturated and less varied."),
        md("## 3. How many tokens is a minute of speech?\nToken-based speech models compress audio with a neural codec into several streams of tokens per frame."),
        ('code', """for name, frames_per_s, codebooks in [('codec A (illustrative)', 75, 8), ('codec B (illustrative)', 50, 4), ('codec C (illustrative)', 12.5, 8)]:
    per_s = frames_per_s * codebooks
    print(f'{name}: {per_s:5.0f} tokens per second, {per_s * 60:7,.0f} per minute')"""),
        md("""A minute of speech can be tens of thousands of tokens, far more than a minute of text. That is why speech models use small, fast codecs and clever ways to predict several streams at once.

## Try it yourself
- Train without dropping the label (`< 0.0`). Does guidance still work?
- Try w = 12. Do the samples become too tight and lose variety?"""),
    ])

if '4.5' in which:
    build(OUT + '4-5-context-cost.ipynb', [
        intro('4.5', '4-5-context-windows-memory-limits-cost-latency-tradeoffs', 'What long context really costs',
              ['Time self-attention at growing lengths and see the quadratic curve', 'Compute KV-cache memory for a 7B-class model, with and without grouped-query attention',
               'Estimate the dollar cost of a long conversation'], 15),
        ('code', "import torch, time, numpy as np\n_ = torch.manual_seed(0)"),
        md("## 1. Attention time grows with the square of length"),
        ('code', """d = 64
def attn_time(n, reps=3):
    q = torch.randn(1, 8, n, d); k = torch.randn(1, 8, n, d); v = torch.randn(1, 8, n, d)
    torch.nn.functional.scaled_dot_product_attention(q, k, v)
    t = time.perf_counter()
    for _ in range(reps):
        torch.nn.functional.scaled_dot_product_attention(q, k, v)
    return (time.perf_counter() - t) / reps * 1000
base = None
print('tokens   ms per attention call   relative')
for n in [512, 1024, 2048, 4096]:
    ms = attn_time(n); base = base or ms
    print(f'{n:6d}   {ms:20.1f}   {ms / base:8.1f}x')"""),
        md("Each doubling of length roughly quadruples the work (timings on your machine will differ, and very short inputs are dominated by overheads)."),
        md("## 2. KV-cache memory\nDuring generation the model stores a key and a value for every past token, in every layer. A 7B-class shape: 32 layers, 32 query heads of size 128, 16-bit numbers."),
        ('code', """def kv_gb(tokens, layers=32, kv_heads=32, head_dim=128, bytes_=2, batch=1):
    return 2 * layers * kv_heads * head_dim * bytes_ * tokens * batch / 1e9
print('context    full multi-head   grouped-query (8 KV heads)')
for n in [4_000, 32_000, 128_000]:
    print(f'{n:7,d}   {kv_gb(n):12.1f} GB   {kv_gb(n, kv_heads=8):14.1f} GB')
print(f'\\nper token: {kv_gb(1) * 1e6:.0f} KB with full heads, {kv_gb(1, kv_heads=8) * 1e6:.0f} KB with 8 KV heads')
print('the 16-bit weights of a 7B model are about 14 GB, for comparison')"""),
        md("At 128,000 tokens the cache alone is larger than the model. Grouped-query attention shares each key/value head across several query heads and cuts it by 4x here."),
        md("## 3. The cost of a long conversation\nEach turn resends the whole history. Illustrative prices: $3 per million input tokens, $15 per million output tokens."),
        ('code', """price_in, price_out = 3 / 1e6, 15 / 1e6
system, user, reply = 2_000, 150, 300
history = system; total = 0
for turn in range(1, 31):
    history += user
    cost = history * price_in + reply * price_out
    total += cost; history += reply
    if turn in (1, 10, 20, 30):
        print(f'turn {turn:2d}: {history:6,d} tokens of context, this turn ${cost:.4f}, conversation so far ${total:.3f}')"""),
        md("""Turn 30 costs several times as much as turn 1 for the same short question. Summarizing old turns or retrieving only what is relevant (Phase 6) keeps this flat.

## Try it yourself
- Change the system prompt to 10,000 tokens. How much does the 30-turn total grow?
- In section 2, what batch of 16 users at 32,000 tokens needs?"""),
    ])

if '4.6' in which:
    build(OUT + '4-6-hallucination.ipynb', [
        intro('4.6', '4-6-hallucination-causes-types-mitigation-strategies-primer', 'Why models hallucinate, and how to catch some of it',
              ['Estimate the hallucination floor from how often facts appear in training data',
               'See why scoring rules that never reward "I don\u2019t know" encourage guessing',
               'Use self-consistency (agreement across samples) to flag likely hallucinations'], 15),
        ('code', "import numpy as np, collections\nrng = np.random.default_rng(0)"),
        md("## 1. The floor: facts seen only once\nImagine 100,000 mentions in training data of facts drawn from 200,000 possible ones (say, which branch each customer opened an account at). A few facts are mentioned constantly; most rarely. Kalai and Vempala's argument: a calibrated model will be wrong at least about as often as the share of mentions that are one-offs."),
        ('code', """N = 200_000
weights = 1 / np.arange(1, N + 1) ** 1.0
facts = rng.choice(N, 100_000, p=weights / weights.sum())
counts = collections.Counter(facts)
singletons = sum(1 for c in counts.values() if c == 1)
print(f'distinct facts mentioned: {len(counts):,}')
print(f'facts mentioned exactly once: {singletons:,}')
print(f'share of mentions that are one-offs (Good-Turing): {singletons / len(facts):.1%}')"""),
        md("Roughly that share of questions about such facts will be answered wrongly, however accurate the data. Better data lowers it; it does not remove it."),
        md("## 2. The incentive: guessing beats honesty under right/wrong grading"),
        ('code', """p_correct_guess = 0.25   # the model is unsure: a 1-in-4 chance its guess is right
for name, right, wrong, abstain in [('right = 1, wrong = 0, "I don\\'t know" = 0', 1, 0, 0), ('right = 1, wrong = -1, "I don\\'t know" = 0', 1, -1, 0)]:
    guess = p_correct_guess * right + (1 - p_correct_guess) * wrong
    print(f'{name}:  expected score if it guesses {guess:+.2f}, if it abstains {abstain:+.2f}  -> {"guess" if guess > abstain else "abstain"}')"""),
        md("Most benchmarks use the first rule, so models learn to guess confidently. Penalizing wrong answers makes honest abstention the better strategy."),
        md("## 3. Self-consistency: ask several times and compare\nA simulated model answers 200 questions, 5 samples each. For facts it knows, samples agree; for facts it does not, it guesses among plausible answers."),
        ('code', """n = 200
knows = rng.random(n) < 0.7
agree, correct = [], []
for k in knows:
    if k:
        ans = rng.choice(['A', 'B'], 5, p=[0.9, 0.1])            # usually the right answer A
    else:
        ans = rng.choice(['A', 'B', 'C', 'D', 'E'], 5)          # guessing
    top, cnt = collections.Counter(ans).most_common(1)[0]
    agree.append(cnt / 5); correct.append(top == 'A')
agree, correct = np.array(agree), np.array(correct)
flag = agree < 0.6
print(f'answers wrong overall: {(~correct).mean():.0%}')
print(f'flagged as low agreement: {flag.mean():.0%} of answers')
print(f'share of wrong answers that were flagged: {flag[~correct].mean():.0%}')
print(f'wrong among unflagged answers: {(~correct[~flag]).mean():.0%}')"""),
        md("""Agreement is a cheap signal with no ground truth needed. It catches many, not all, hallucinations: a model can be confidently and consistently wrong. Grounding in sources (Phase 6) and verification steps do the rest.

## Try it yourself
- Change the exponent from 1.0 to 1.5 (fewer rare facts). What happens to the floor?
- Lower the flag threshold to 0.4. What do you gain and lose?"""),
    ])

if '4.7' in which:
    build(OUT + '4-7-watermark-and-provenance.ipynb', [
        intro('4.7', '4-7-responsible-genai-content-safety-watermarking-provenance', 'Watermarking and provenance',
              ['Add a green-list watermark to generated tokens and detect it with a z-score', 'See how paraphrasing weakens the watermark',
               'Sign content and see how a signed record exposes tampering'], 15),
        ('code', "import numpy as np, hashlib, hmac\nrng = np.random.default_rng(0)\nV = 5000"),
        md("## 1. A green-list watermark\nAt each step, the previous token seeds a random split of the vocabulary into green (half) and red. The generator adds a small bonus δ to green tokens. A detector with the same key counts green tokens."),
        ('code', """def green(prev, gamma=0.5):
    r = np.random.default_rng(prev * 7919 + 17)        # the secret key would go here
    return r.random(V) < gamma
def generate(n, delta, seed):
    r = np.random.default_rng(seed); out = [int(r.integers(V))]
    for _ in range(n):
        logits = r.normal(0, 2, V)                       # stand-in for a model's next-token scores
        logits[green(out[-1])] += delta
        p = np.exp(logits - logits.max()); p /= p.sum()
        out.append(int(r.choice(V, p=p)))
    return out
def z_score(toks, gamma=0.5):
    g = sum(green(a)[b] for a, b in zip(toks, toks[1:])); n = len(toks) - 1
    return (g - gamma * n) / np.sqrt(n * gamma * (1 - gamma))
plain = [z_score(generate(200, 0.0, s)) for s in range(10)]
marked = [z_score(generate(200, 2.0, s)) for s in range(10)]
print(f'unwatermarked text: z = {np.mean(plain):+.1f} on average (max {np.max(plain):+.1f})')
print(f'watermarked text:   z = {np.mean(marked):+.1f} on average (min {np.min(marked):+.1f})')
print('flag as AI-generated when z > 4')"""),
        md("## 2. Paraphrasing weakens it\nReplace a share of tokens with random ones, as a paraphrase or edit would."),
        ('code', """t = generate(200, 2.0, 0)
for frac in (0.0, 0.2, 0.4, 0.6):
    zs = []
    for s in range(10):
        r = np.random.default_rng(100 + s); e = list(t)
        for i in r.choice(len(e), int(frac * len(e)), replace=False):
            e[i] = int(r.integers(V))
        zs.append(z_score(e))
    print(f'{frac:.0%} of tokens changed: z = {np.mean(zs):+.1f}  ({"detected" if np.mean(zs) > 4 else "missed"})')"""),
        md("## 3. Provenance: a signed record instead of a hidden signal\nC2PA attaches a signed manifest that says who made the content and how. Here, an HMAC stands in for a real digital signature."),
        ('code', """key = b'publisher-secret-key'
content = b'Quarterly report image, generated with model X, edited by the comms team'
sig = hmac.new(key, content, hashlib.sha256).hexdigest()
print('signature:', sig[:24], '...')
def verify(c, s):
    return hmac.compare_digest(hmac.new(key, c, hashlib.sha256).hexdigest(), s)
print('original verifies:', verify(content, sig))
print('edited copy verifies:', verify(content.replace(b'model X', b'a camera'), sig))
print('copy with the manifest stripped: nothing to verify, so origin is simply unknown')"""),
        md("""A watermark survives copying but weakens with edits. A signature proves origin and detects tampering, but disappears if someone strips the metadata. That is why the two are used together, with content-safety checks before anything is generated.

## Try it yourself
- Lower δ to 1.0. How long must the text be before z passes 4?
- Change γ to 0.25. What happens to the z-scores?"""),
    ])

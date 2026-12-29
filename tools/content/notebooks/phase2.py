import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-2/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/deep-learning-foundations/'


def intro(ch, slug, title, does, minutes, extra=''):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 2 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Everything used here comes with Google Colab; no GPU is needed.{extra}""")


md = lambda t: ('md', t)
which = sys.argv[1:] or ['2.1', '2.2', '2.3', '2.4', '2.5', '2.6', '2.7', '2.8']
SEED = "import torch, numpy as np\ntorch.manual_seed(0); np.random.seed(0)"

if '2.1' in which:
    build(OUT + '2-1-perceptron-vs-mlp.ipynb', [
        intro('2.1', '2-1-neural-networks-101', 'Why one neuron is not enough',
              ['Train a single perceptron on XOR and watch it fail', 'Add one hidden layer and watch it succeed',
               'Compare a straight-line model and a small network on curved data'], 10),
        ('code', SEED),
        md("## 1. XOR: four points no straight line can separate"),
        ('code', """X = torch.tensor([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
y = torch.tensor([[0.], [1.], [1.], [0.]])

def train(model, X, y, steps=3000, lr=0.1):
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = torch.nn.BCEWithLogitsLoss()
    for _ in range(steps):
        opt.zero_grad(); loss = loss_fn(model(X), y); loss.backward(); opt.step()
    acc = ((model(X) > 0).float() == y).float().mean().item()
    return loss.item(), acc

torch.manual_seed(0); perceptron = torch.nn.Linear(2, 1)             # one weighted sum + bias
torch.manual_seed(0); mlp = torch.nn.Sequential(torch.nn.Linear(2, 8), torch.nn.ReLU(), torch.nn.Linear(8, 1))
for name, m in [('single perceptron', perceptron), ('MLP, 1 hidden layer of 8', mlp)]:
    loss, acc = train(m, X, y)
    print(f"{name:26} accuracy {acc:.0%}   final loss {loss:.3f}")"""),
        md("## 2. Remove the nonlinearity\nStacking linear layers without an activation collapses into one linear layer. Same size network, no ReLU:"),
        ('code', """torch.manual_seed(0); linear_stack = torch.nn.Sequential(torch.nn.Linear(2, 8), torch.nn.Linear(8, 1))
loss, acc = train(linear_stack, X, y)
print(f"two linear layers, no activation: accuracy {acc:.0%}")"""),
        md("## 3. Curved data: two interleaving moons"),
        ('code', """from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
Xm, ym = make_moons(1000, noise=0.2, random_state=0)
Xtr, Xte, ytr, yte = train_test_split(Xm, ym, test_size=0.3, random_state=0)
T = lambda a: torch.tensor(a, dtype=torch.float32)
Xtr, Xte, ytr, yte = T(Xtr), T(Xte), T(ytr).unsqueeze(1), T(yte).unsqueeze(1)
for name, m in [('logistic regression (no hidden layer)', torch.nn.Linear(2, 1)),
                ('MLP 2 → 16 → 16 → 1', torch.nn.Sequential(torch.nn.Linear(2, 16), torch.nn.ReLU(), torch.nn.Linear(16, 16), torch.nn.ReLU(), torch.nn.Linear(16, 1)))]:
    train(m, Xtr, ytr, steps=2000, lr=0.01)
    acc = ((m(Xte) > 0).float() == yte).float().mean().item()
    print(f"{name:38} test accuracy {acc:.1%}")"""),
        md("""## What to notice
- A single perceptron cannot get all four XOR points right: no straight line separates them.
- One hidden layer with a nonlinearity solves it. Remove the ReLU and the network is back to a straight line.
- On curved data, the small network clearly beats the straight-line model.

## Your turn
1. Change the hidden layer in part 1 from 8 units to 2. Does it still solve XOR every time? Try a few `torch.manual_seed` values.
2. Replace `ReLU` with `Sigmoid` in the moons network. Does accuracy change?"""),
    ])

if '2.2' in which:
    build(OUT + '2-2-backprop-and-optimizers.ipynb', [
        intro('2.2', '2-2-backpropagation-optimization', 'Backpropagation and optimizers',
              ['Compute one gradient by hand and check it against PyTorch', 'Train the same network with SGD, momentum and Adam',
               'See vanishing gradients in a deep sigmoid network, and how ReLU helps'], 15),
        ('code', SEED),
        md("## 1. One neuron, by hand\nprediction = sigmoid(w·x + b), loss = (prediction − y)². With x = 2, y = 1, w = 0.5, b = 0:"),
        ('code', """import math
x, y_true, w, b = 2.0, 1.0, 0.5, 0.0
z = w * x + b; p = 1 / (1 + math.exp(-z)); loss = (p - y_true) ** 2
# chain rule: dL/dw = dL/dp * dp/dz * dz/dw
dL_dp = 2 * (p - y_true); dp_dz = p * (1 - p); dz_dw = x
print(f"by hand: prediction {p:.4f}, loss {loss:.4f}, dL/dw = {dL_dp * dp_dz * dz_dw:.4f}")

wt = torch.tensor(0.5, requires_grad=True)
pt = torch.sigmoid(wt * x + b); lt = (pt - y_true) ** 2; lt.backward()
print(f"PyTorch autograd:                          dL/dw = {wt.grad.item():.4f}")"""),
        md("## 2. Three optimizers, one problem"),
        ('code', """from sklearn.datasets import make_moons
Xm, ym = make_moons(2000, noise=0.25, random_state=1)
X = torch.tensor(Xm, dtype=torch.float32); y = torch.tensor(ym, dtype=torch.float32).unsqueeze(1)
def net():
    torch.manual_seed(0)
    return torch.nn.Sequential(torch.nn.Linear(2, 32), torch.nn.ReLU(), torch.nn.Linear(32, 32), torch.nn.ReLU(), torch.nn.Linear(32, 1))
results = {}
for name, make in [('SGD lr=0.05', lambda p: torch.optim.SGD(p, lr=0.05)),
                   ('SGD + momentum 0.9', lambda p: torch.optim.SGD(p, lr=0.05, momentum=0.9)),
                   ('Adam lr=0.01', lambda p: torch.optim.Adam(p, lr=0.01))]:
    m = net(); opt = make(m.parameters()); lf = torch.nn.BCEWithLogitsLoss(); hist = []
    for step in range(300):
        opt.zero_grad(); loss = lf(m(X), y); loss.backward(); opt.step(); hist.append(loss.item())
    results[name] = hist
    print(f"{name:20} loss after 50 steps {hist[49]:.3f}   after 300 steps {hist[-1]:.3f}")"""),
        ('code', """import matplotlib.pyplot as plt
for k, v in results.items(): plt.plot(v, label=k)
plt.xlabel('step'); plt.ylabel('training loss'); plt.legend(); plt.title('Same network, three optimizers'); plt.show()"""),
        md("## 3. Vanishing gradients\nA 10-layer network. How big is the gradient reaching each layer, with sigmoid versus ReLU activations?"),
        ('code', """def grad_norms(act):
    torch.manual_seed(0)
    layers = []
    for i in range(10):
        layers += [torch.nn.Linear(32, 32), act()]
    m = torch.nn.Sequential(*layers, torch.nn.Linear(32, 1))
    xb = torch.randn(256, 32); loss = m(xb).pow(2).mean(); loss.backward()
    return [m[i].weight.grad.norm().item() for i in range(0, 20, 2)]
for name, act in [('sigmoid', torch.nn.Sigmoid), ('ReLU', torch.nn.ReLU)]:
    g = grad_norms(act)
    print(f"{name:8} gradient size, first layer {g[0]:.2e}  last layer {g[-1]:.2e}  ratio {g[-1] / g[0]:,.0f}×")"""),
        md("""## What to notice
- Backpropagation is just the chain rule: the hand calculation matches PyTorch exactly.
- On the same network, momentum and Adam reach a low loss much faster than plain SGD.
- With sigmoid, the gradient reaching the first layer is thousands of times smaller than at the last layer: early layers barely learn. ReLU keeps the gradients far more even.

## Your turn
1. Set Adam's learning rate to 1.0. What happens to the loss curve?
2. Add `torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0)` before `opt.step()`. When is clipping useful?"""),
    ])

if '2.3' in which:
    build(OUT + '2-3-cnn-vs-mlp-digits.ipynb', [
        intro('2.3', '2-3-convolutional-neural-networks', 'A small CNN versus an MLP on handwritten digits',
              ['Load 1,797 small images of handwritten digits', 'Train a fully connected network and a small CNN',
               'Compare accuracy and parameter counts', 'Shift the images by one pixel and see which model copes'], 15),
        ('code', SEED),
        ('code', """from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
d = load_digits()
X = torch.tensor(d.images / 16.0, dtype=torch.float32).unsqueeze(1)   # (N, 1, 8, 8)
y = torch.tensor(d.target)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
print(Xtr.shape[0], 'training images,', Xte.shape[0], 'test images, each 8 × 8 pixels')"""),
        ('code', """mlp = torch.nn.Sequential(torch.nn.Flatten(), torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 10))
cnn = torch.nn.Sequential(
    torch.nn.Conv2d(1, 16, 3, padding=1), torch.nn.ReLU(), torch.nn.MaxPool2d(2),     # 16 filters, 3×3, reused everywhere
    torch.nn.Conv2d(16, 32, 3, padding=1), torch.nn.ReLU(), torch.nn.MaxPool2d(2),
    torch.nn.Flatten(), torch.nn.Linear(32 * 2 * 2, 10))
count = lambda m: sum(p.numel() for p in m.parameters())
def fit(m, epochs=60):
    opt = torch.optim.Adam(m.parameters(), lr=0.005); lf = torch.nn.CrossEntropyLoss()
    for _ in range(epochs):
        for i in range(0, len(Xtr), 64):
            opt.zero_grad(); lf(m(Xtr[i:i + 64]), ytr[i:i + 64]).backward(); opt.step()
    return m
acc = lambda m, X_, y_: (m(X_).argmax(1) == y_).float().mean().item()
for name, m in [('MLP', mlp), ('CNN', cnn)]:
    fit(m)
    print(f"{name}: {count(m):>6,} parameters   test accuracy {acc(m, Xte, yte):.1%}")"""),
        md("## Shift every test image one pixel to the right\nA CNN reuses the same filters at every position, so it should be more tolerant of small shifts."),
        ('code', """shifted = torch.roll(Xte, shifts=1, dims=3); shifted[..., 0] = 0
for name, m in [('MLP', mlp), ('CNN', cnn)]:
    print(f"{name}: accuracy on shifted images {acc(m, shifted, yte):.1%}")"""),
        ('code', """import matplotlib.pyplot as plt
w = cnn[0].weight.detach()[:8, 0]
fig, ax = plt.subplots(1, 8, figsize=(10, 1.6))
for i in range(8): ax[i].imshow(w[i], cmap='gray'); ax[i].axis('off')
plt.suptitle('Eight learned 3×3 filters from the first layer'); plt.show()"""),
        md("""## What to notice
- The CNN matches or beats the MLP on clean images while sharing its filters across the whole image.
- When images shift by one pixel, the MLP drops more than the CNN: parameter sharing and pooling give tolerance to position.
- The first-layer filters are tiny edge and stroke detectors, learned, not designed.

## Your turn
1. Remove both `MaxPool2d` layers (and change the last Linear to `32 * 8 * 8`). What happens to parameters and to shift tolerance?
2. Shift by two pixels instead of one."""),
    ])

if '2.4' in which:
    build(OUT + '2-4-rnn-vs-lstm-memory.ipynb', [
        intro('2.4', '2-4-sequence-models-rnn-lstm-gru', 'How far back can it remember? RNN versus LSTM',
              ['Feed sequences of growing length into a plain RNN and an LSTM', 'Measure how much the very first input still affects the final state',
               'See the plain RNN\'s memory vanish, and the LSTM\'s survive'], 10),
        ('code', SEED),
        md("## The measurement\nFor each sequence length, we ask: if the first input changed a little, how much would the final hidden state change? That number is the gradient that training relies on to learn long-range patterns. We average over 20 randomly initialized networks."),
        ('code', """def influence(cell, length, trials=20):
    vals = []
    for t in range(trials):
        torch.manual_seed(t)
        rnn = cell(1, 32, batch_first=True)
        if cell is torch.nn.LSTM:                     # standard practice: start the forget gate open
            for name, p in rnn.named_parameters():
                if 'bias' in name: p.data[32:64] = 1.0
        x = torch.randn(1, length, 1, requires_grad=True)
        h, _ = rnn(x); h[0, -1].sum().backward()
        vals.append(x.grad[0, 0].abs().item())
    return sum(vals) / len(vals)
rows = []
for length in [5, 20, 50, 100]:
    r, l = influence(torch.nn.RNN, length), influence(torch.nn.LSTM, length)
    rows.append((length, r, l))
    print(f"length {length:3}:  plain RNN {r:.1e}   LSTM {l:.1e}")"""),
        ('code', """import matplotlib.pyplot as plt
L, R, M = zip(*rows)
plt.semilogy(L, R, 'o-', label='plain RNN'); plt.semilogy(L, M, 's-', label='LSTM')
plt.xlabel('sequence length'); plt.ylabel('influence of the first input (log scale)'); plt.legend()
plt.title('The plain RNN forgets exponentially fast'); plt.show()"""),
        md("""## What to notice
- For the plain RNN, the first input's influence shrinks by roughly a constant factor at every step: by 100 steps it is effectively zero. Training cannot learn what it cannot feel.
- The LSTM's cell state gives the signal a protected path, so its influence barely fades over the same distance.
- This is the vanishing-gradient problem from chapter 2.2, stretched across time instead of layers.

## Your turn
1. Add `torch.nn.GRU` to the comparison. Then read about how its update-gate initialization changes the result.
2. Remove the forget-gate line for the LSTM. How much does that one initialization choice matter?"""),
    ])

if '2.5' in which:
    build(OUT + '2-5-attention-by-hand.ipynb', [
        intro('2.5', '2-5-transformer-architecture', 'Self-attention by hand',
              ['Compute scaled dot-product attention for a three-word sentence', 'Add a causal mask so words cannot see the future',
               'Count the parameters in one Transformer block'], 15),
        ('code', "import numpy as np\nnp.set_printoptions(precision=2, suppress=True)"),
        md("## 1. Three words, each a 4-number vector\nIn a real model these come from learned embeddings; here we choose them so the pattern is easy to see."),
        ('code', """words = ['animal', 'tired', 'it']
X = 2.5 * np.array([[1.0, 0.2, 0.0, 0.5],    # animal
                    [0.1, 1.0, 0.3, 0.0],    # tired
                    [0.9, 0.3, 0.1, 0.6]])   # it   (similar to 'animal')
Wq = Wk = Wv = np.eye(4)               # identity projections, to keep the arithmetic visible
Q, K, V = X @ Wq, X @ Wk, X @ Wv
scores = Q @ K.T / np.sqrt(K.shape[1])  # how relevant is each word to each other word
def softmax(a): e = np.exp(a - a.max(axis=1, keepdims=True)); return e / e.sum(axis=1, keepdims=True)
A = softmax(scores)
print('attention weights (rows = word attending, columns = word attended to):')
for w, row in zip(words, A): print(f"  {w:7}", row[:3])
print('\\nnew representation of "it" =', (A @ V)[2])"""),
        md("## 2. A causal mask\nWhen generating text, a word may only look at itself and earlier words."),
        ('code', """mask = np.triu(np.ones((3, 3)), k=1) * -1e9
A_causal = softmax(scores + mask)
for w, row in zip(words, A_causal): print(f"  {w:7}", row)"""),
        md("## 3. One real Transformer block in PyTorch"),
        ('code', """import torch
block = torch.nn.TransformerEncoderLayer(d_model=512, nhead=8, dim_feedforward=2048, batch_first=True)
n = sum(p.numel() for p in block.parameters())
print(f"one block (d_model 512, 8 heads): {n:,} parameters")
x = torch.randn(1, 10, 512)            # one sequence of 10 tokens
print('input', tuple(x.shape), '→ output', tuple(block(x).shape), '(same shape: blocks stack)')"""),
        md("""## What to notice
- "it" spreads its attention almost evenly between itself and "animal", and nearly ignores "tired": attention is a soft lookup driven by vector similarity.
- The causal mask zeroes out attention to later words, which is what lets a decoder generate left to right.
- One block of the original Transformer's size already has about 3 million parameters; large models stack dozens of much wider blocks.

## Your turn
1. Make "it" more similar to "tired" and rerun. Which word does it attend to now?
2. Remove the division by √d. How do the attention weights change, and why does scaling matter for large vectors?"""),
    ])

if '2.6' in which:
    build(OUT + '2-6-transfer-learning-digits.ipynb', [
        intro('2.6', '2-6-transfer-learning-pretrain-then-adapt', 'Pretrain on a big task, adapt to a small one',
              ['Pretrain a small CNN to recognize all ten digits', 'Reuse it for a new task, "is this digit above 4?", with only 20 labels',
               'Compare raw pixels, training from scratch, frozen pretrained features and fine-tuning'], 15,
              '\n\nReal projects start from models pretrained on millions of images or documents. We simulate the same idea with data small enough to train in seconds.'),
        ('code', SEED),
        ('code', """from sklearn.datasets import load_digits
d = load_digits()
X = torch.tensor(d.images / 16.0, dtype=torch.float32).unsqueeze(1); y = torch.tensor(d.target)
perm = torch.randperm(len(X), generator=torch.Generator().manual_seed(0))
Xs, ys = X[perm[:1000]], y[perm[:1000]]                 # source: 1,000 labeled digits, ten classes
Xt, yt = X[perm[1000:]], (y[perm[1000:]] > 4).long()    # target: a different, two-class task
print(f"source images: {len(Xs)}   target pool: {len(Xt)} (we will label only 20)")"""),
        ('code', """def backbone():
    return torch.nn.Sequential(torch.nn.Conv2d(1, 16, 3, padding=1), torch.nn.ReLU(), torch.nn.MaxPool2d(2),
                               torch.nn.Conv2d(16, 32, 3, padding=1), torch.nn.ReLU(), torch.nn.MaxPool2d(2), torch.nn.Flatten())
def train(params, model, X_, y_, epochs, lr):
    opt = torch.optim.Adam(params, lr=lr); lf = torch.nn.CrossEntropyLoss()
    for _ in range(epochs):
        for i in range(0, len(X_), 32):
            opt.zero_grad(); lf(model(X_[i:i + 32]), y_[i:i + 32]).backward(); opt.step()
torch.manual_seed(0)
pre = backbone(); source_model = torch.nn.Sequential(pre, torch.nn.Linear(128, 10))
train(source_model.parameters(), source_model, Xs, ys, 40, 0.005)
print('pretrained on ten-digit recognition')"""),
        ('code', """import copy, numpy as np
from sklearn.linear_model import LogisticRegression
with torch.no_grad(): feats = pre(Xt).numpy()          # frozen pretrained features
pixels = Xt.reshape(len(Xt), -1).numpy(); labels = yt.numpy()
scores = {k: [] for k in ['logistic regression on raw pixels', 'small CNN trained from scratch',
                          'logistic regression on pretrained features', 'fine-tune the whole network']}
for seed in range(5):                                    # average over 5 random choices of the 20 labels
    p = torch.randperm(len(Xt), generator=torch.Generator().manual_seed(seed)); few, test = p[:20], p[20:]
    fw, te = few.numpy(), test.numpy()
    scores['logistic regression on raw pixels'].append(LogisticRegression(max_iter=3000).fit(pixels[fw], labels[fw]).score(pixels[te], labels[te]))
    scores['logistic regression on pretrained features'].append(LogisticRegression(max_iter=3000).fit(feats[fw], labels[fw]).score(feats[te], labels[te]))
    torch.manual_seed(seed + 1)
    s = torch.nn.Sequential(backbone(), torch.nn.Linear(128, 2)); train(s.parameters(), s, Xt[few], yt[few], 60, 0.005)
    scores['small CNN trained from scratch'].append((s(Xt[test]).argmax(1) == yt[test]).float().mean().item())
    ft = torch.nn.Sequential(copy.deepcopy(pre), torch.nn.Linear(128, 2)); train(ft.parameters(), ft, Xt[few], yt[few], 60, 0.001)
    scores['fine-tune the whole network'].append((ft(Xt[test]).argmax(1) == yt[test]).float().mean().item())
for k, v in scores.items(): print(f"{k:44} {np.mean(v):.1%}")"""),
        md("""## What to notice
- With only 20 labels, a simple classifier on the **pretrained features** beats the same classifier on raw pixels by a wide margin: the features already capture what matters about digits.
- Fine-tuning the whole network on 20 examples does *worse* than freezing it: with tiny data, unfreezing lets the model overfit and lose what it learned. That is why feature extraction is the usual first step with very small datasets.
- With more target data, fine-tuning usually catches up and then wins.

## Your turn
1. Change 20 to 100 labels. Which strategy improves most?
2. Pretrain for only 2 epochs instead of 40. How much of the benefit disappears?"""),
    ])

if '2.7' in which:
    build(OUT + '2-7-autodiff-pytorch-and-jax.ipynb', [
        intro('2.7', '2-7-deep-learning-frameworks-compared', 'The same gradient in PyTorch and JAX',
              ['Differentiate one function by hand, in PyTorch and in JAX', 'Write the standard training loop in PyTorch',
               'Compile a function with JAX and time it'], 10),
        md("## 1. f(w) = (3w² + 2w − 5)², at w = 1.5"),
        ('code', """w0 = 1.5
inner = 3 * w0 ** 2 + 2 * w0 - 5
print('by hand:  df/dw =', 2 * inner * (6 * w0 + 2))

import torch
w = torch.tensor(w0, requires_grad=True)
f = (3 * w ** 2 + 2 * w - 5) ** 2; f.backward()
print('PyTorch:  df/dw =', w.grad.item())

import jax, jax.numpy as jnp
f_jax = lambda w: (3 * w ** 2 + 2 * w - 5) ** 2
print('JAX:      df/dw =', float(jax.grad(f_jax)(w0)))"""),
        md("## 2. The training loop every framework shares\nforward → loss → backward → optimizer step"),
        ('code', """torch.manual_seed(0)
X = torch.linspace(-1, 1, 200).unsqueeze(1); y = 3 * X + 0.5 + 0.1 * torch.randn_like(X)
model = torch.nn.Linear(1, 1); opt = torch.optim.SGD(model.parameters(), lr=0.1)
for step in range(200):
    pred = model(X)                         # forward
    loss = ((pred - y) ** 2).mean()         # loss
    opt.zero_grad(); loss.backward()        # backward (autodiff)
    opt.step()                              # update
print(f"learned w = {model.weight.item():.2f}, b = {model.bias.item():.2f}  (true 3.00, 0.50)")"""),
        md("## 3. JAX: transformations compose\n`jax.jit(jax.grad(f))` compiles the gradient function. The first call compiles; later calls are fast."),
        ('code', """import time
def loss(w, X, y): return jnp.mean((X @ w - y) ** 2)
Xj = jnp.ones((4000, 400)); yj = jnp.ones(4000); wj = jnp.zeros(400)
g_plain = jax.grad(loss); g_fast = jax.jit(jax.grad(loss))
g_fast(wj, Xj, yj).block_until_ready()                       # compile once
for name, g in [('grad, not compiled', g_plain), ('jit(grad), compiled', g_fast)]:
    t = time.perf_counter()
    for _ in range(50): g(wj, Xj, yj).block_until_ready()
    print(f"{name:22} {(time.perf_counter() - t) / 50 * 1000:.2f} ms per call")"""),
        md("""## What to notice
- All three give the same number: frameworks mechanize the chain rule, they do not approximate it.
- The four-line training loop is the same idea in every framework.
- JAX builds features like compilation from small composable transformations; PyTorch offers similar speed-ups through `torch.compile`.

## Your turn
1. Use `jax.grad(jax.grad(f_jax))` to get the second derivative. Check it by hand.
2. Wrap the PyTorch model with `torch.compile(model)`. Does anything change for such a tiny model?"""),
    ])

if '2.8' in which:
    build(OUT + '2-8-compute-and-cost.ipynb', [
        intro('2.8', '2-8-hardware-for-ai-gpus-tpus-compute-economics', 'Measure compute, estimate cost',
              ['Measure how many floating-point operations per second your machine does', 'See when an operation is limited by compute and when by memory',
               'Estimate the compute and memory a model needs, and what quantization saves'], 15,
              '\n\nOptional: in Colab choose **Runtime → Change runtime type → GPU** and rerun section 1 to compare.'),
        ('code', """import torch, time
dev = 'cuda' if torch.cuda.is_available() else 'cpu'
print('running on', dev)
def tflops(n, reps=5):
    a = torch.randn(n, n, device=dev); b = torch.randn(n, n, device=dev)
    a @ b
    if dev == 'cuda': torch.cuda.synchronize()
    t = time.perf_counter()
    for _ in range(reps): a @ b
    if dev == 'cuda': torch.cuda.synchronize()
    return 2 * n ** 3 * reps / (time.perf_counter() - t) / 1e12
for n in [256, 1024, 2048]:
    print(f"{n} × {n} matrix multiply: {tflops(n):.3f} TFLOP/s")"""),
        md("## 2. Compute-bound versus memory-bound\nA matrix multiply does a lot of arithmetic per byte loaded. Adding two vectors does almost none, so it is limited by memory speed."),
        ('code', """n = 2048
a = torch.randn(n, n, device=dev); b = torch.randn(n, n, device=dev)
t = time.perf_counter(); [a @ b for _ in range(3)]; mm = (time.perf_counter() - t) / 3
v = torch.randn(n * n, device=dev); w = torch.randn(n * n, device=dev)
t = time.perf_counter(); [v + w for _ in range(30)]; add = (time.perf_counter() - t) / 30
print(f"matmul: {2 * n ** 3 / mm / 1e9:8.1f} GFLOP/s  ({2 * n ** 3 / (3 * 4 * n * n):.0f} operations per number moved)")
print(f"add:    {n * n / add / 1e9:8.1f} GFLOP/s  (1 operation per 3 numbers moved)")"""),
        md("## 3. Back-of-the-envelope model economics\nA common rule of thumb: training takes about **6 × parameters × training tokens** operations; generating one token takes about **2 × parameters**."),
        ('code', """params = 7e9; tokens = 2e12
train_flops = 6 * params * tokens
gpu_flops = 400e12 * 0.4              # a modern GPU at 400 TFLOP/s, 40% utilization (illustrative)
print(f"training: {train_flops:.1e} FLOPs ≈ {train_flops / gpu_flops / 3600 / 24:,.0f} GPU-days")
print(f"inference: {2 * params:.1e} FLOPs per generated token")
for bits, name in [(16, 'fp16/bf16'), (8, 'int8'), (4, '4-bit')]:
    print(f"weights in {name:9}: {params * bits / 8 / 1e9:5.1f} GB")"""),
        md("""## What to notice
- Bigger matrix multiplies use the hardware more efficiently: there is more arithmetic per byte moved.
- Element-wise operations are limited by memory bandwidth, not arithmetic. Small-batch inference often behaves like this.
- Quantizing 16-bit weights to 4-bit cuts memory by 4×, which is often the difference between needing one GPU or several.

## Your turn
1. Change `params` to 70e9. How many GPU-days for training, and how much memory for 4-bit weights?
2. Serving 1 million requests a day at 500 generated tokens each: how many FLOPs per day? Compare with the training total."""),
    ])

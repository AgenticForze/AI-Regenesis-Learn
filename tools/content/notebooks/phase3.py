import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-3/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/nlp-llm-foundations/'


def intro(ch, slug, title, does, minutes, extra=''):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 3 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Everything used here comes with Google Colab; no GPU and no downloads are needed.{extra}""")


md = lambda t: ('md', t)
which = sys.argv[1:] or ['3.1', '3.2', '3.3', '3.4', '3.5', '3.6', '3.7']

CORPUS = r'''import random
random.seed(0)
money_subj = ['the customer', 'my sister', 'the client', 'a small business', 'the student']
money_act = ['deposited money at the bank', 'opened an account at the bank', 'asked the bank for a loan',
             'paid the mortgage through the bank', 'withdrew cash from the bank', 'moved savings into the account',
             'applied for a loan with the lender', 'paid interest on the loan']
river_subj = ['the fisherman', 'a heron', 'the children', 'our dog', 'the hikers']
river_act = ['sat on the grassy bank of the river', 'walked along the muddy bank', 'waited by the river bank',
             'climbed the steep bank above the water', 'rested on the bank near the stream', 'waded into the cold river',
             'watched the water from the bank', 'fished in the stream near the shore']
health_subj = ['the doctor', 'the nurse', 'a surgeon', 'the pharmacist', 'the physician']
health_act = ['examined the patient', 'prescribed a drug for the infection', 'checked the patient chart',
              'reviewed the blood test', 'treated the patient in the clinic', 'gave the patient a dose of medicine']
sentences = []
for _ in range(4000):
    s, a = random.choice([(money_subj, money_act), (river_subj, river_act), (health_subj, health_act)])
    sentences.append(random.choice(s) + ' ' + random.choice(a))
print(len(sentences), 'sentences, for example:')
for s in sentences[:4]:
    print(' -', s)'''

if '3.1' in which:
    build(OUT + '3-1-tokens-and-embeddings.ipynb', [
        intro('3.1', '3-1-nlp-fundamentals-tokenization-embeddings-vector-semantics', 'From words to vectors',
              ['Turn sentences into tokens and integer IDs', 'See why integer IDs and one-hot vectors carry no meaning',
               'Build word vectors from co-occurrence counts and measure similarity with cosine'], 15),
        md("## 1. A small corpus\nA few thousand short sentences about banking, rivers and healthcare. Real systems use billions of words; the ideas are the same."),
        ('code', CORPUS),
        md("## 2. Tokenize and look up IDs"),
        ('code', """import re
def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())

vocab = {'<unk>': 0}
for s in sentences:
    for t in tokenize(s):
        vocab.setdefault(t, len(vocab))
print('vocabulary size:', len(vocab))

def encode(text):
    return [vocab.get(t, 0) for t in tokenize(text)]

text = 'The customer asked the bank for an overdraft'
print(tokenize(text))
print(encode(text))
print('unknown words become ID 0:', [t for t in tokenize(text) if t not in vocab])"""),
        md("## 3. IDs and one-hot vectors carry no meaning\nID 7 is not 'closer' to ID 8 than to ID 40. One-hot vectors make every pair of different words equally unrelated."),
        ('code', """import numpy as np
V = len(vocab)
def onehot(w):
    v = np.zeros(V); v[vocab[w]] = 1; return v
def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
for a, b in [('loan', 'mortgage'), ('loan', 'heron'), ('doctor', 'nurse')]:
    print(f'one-hot cosine({a}, {b}) = {cos(onehot(a), onehot(b)):.2f}')"""),
        md("## 4. Learn vectors from context\nCount which content words appear in the same sentence (skipping little words such as *the* and *at*), reweight the counts (PPMI) and compress them to 10 numbers per word (SVD). Words used in similar contexts get similar vectors."),
        ('code', """stop = {'the', 'a', 'at', 'for', 'of', 'on', 'in', 'into', 'from', 'with', 'by', 'near', 'my', 'our', 'an', 'above', 'along', 'through', 'to'}
C = np.zeros((V, V))
for s in sentences:
    ids = [i for i, t in zip(encode(s), tokenize(s)) if t not in stop]
    for i in ids:
        for j in ids:
            if i != j:
                C[i, j] += 1
total = C.sum()
pw = C.sum(1, keepdims=True) / total
pc = C.sum(0, keepdims=True) / total
with np.errstate(divide='ignore', invalid='ignore'):
    pmi = np.log((C / total) / (pw @ pc))
ppmi = np.nan_to_num(np.maximum(pmi, 0))
U, S, _ = np.linalg.svd(ppmi)
E = U[:, :10] * S[:10]
vec = lambda w: E[vocab[w]]
for a, b in [('loan', 'mortgage'), ('loan', 'heron'), ('doctor', 'nurse'), ('doctor', 'river')]:
    print(f'learned cosine({a}, {b}) = {cos(vec(a), vec(b)):.2f}')"""),
        md("## 5. Nearest neighbours"),
        ('code', """inv = {i: w for w, i in vocab.items()}
def neighbours(w, k=4):
    sims = [(cos(vec(w), E[i]), inv[i]) for i in range(1, V) if inv[i] != w and inv[i] not in stop and np.linalg.norm(E[i]) > 0]
    return [f'{x} {s:.2f}' for s, x in sorted(sims, reverse=True)[:k]]
for w in ['loan', 'doctor', 'river']:
    print(w, '->', neighbours(w))"""),
        md("""## 6. Try it yourself
- Change the window from 3 to 1. Do the neighbours get more grammatical and less topical?
- Add sentences that use **bank** in a new sense. Notice that **bank** still gets only one vector: chapter 3.2 fixes that."""),
    ])

if '3.2' in which:
    build(OUT + '3-2-static-vs-contextual.ipynb', [
        intro('3.2', '3-2-word2vec-to-contextual-embeddings-bert-era-shift', 'One vector per word, or one per use?',
              ['Train Word2Vec (skip-gram) embeddings from scratch', 'See that a static vector for "bank" mixes two meanings',
               'Train a tiny Transformer encoder and see "bank" get different vectors in different sentences'], 20),
        ('code', "import torch, numpy as np\n_ = torch.manual_seed(0); np.random.seed(0)"),
        ('code', CORPUS),
        ('code', """import re
tok = lambda s: re.findall(r"[a-z]+", s.lower())
vocab = {'<pad>': 0, '<mask>': 1}
for s in sentences:
    for t in tok(s):
        vocab.setdefault(t, len(vocab))
inv = {i: w for w, i in vocab.items()}
V = len(vocab)
seqs = [[vocab[t] for t in tok(s)] for s in sentences]
print('vocabulary', V)"""),
        md("## 1. Word2Vec skip-gram\nPredict each word's neighbours. To get good at this, the model must give words with similar neighbours similar vectors."),
        ('code', """stop = {vocab[w] for w in ['the', 'a', 'at', 'for', 'of', 'on', 'in', 'into', 'from', 'with', 'by', 'near', 'my', 'our', 'above', 'along', 'through']}
content = [[t for t in s if t not in stop] for s in seqs]
pairs = [(s[i], s[j]) for s in content for i in range(len(s)) for j in range(max(0, i - 4), min(len(s), i + 5)) if i != j]
pairs = torch.tensor(pairs)
counts = torch.bincount(pairs[:, 1], minlength=V).float() ** 0.75
emb_in = torch.nn.Embedding(V, 32); emb_out = torch.nn.Embedding(V, 32)
opt = torch.optim.Adam(list(emb_in.parameters()) + list(emb_out.parameters()), lr=0.01)
for epoch in range(6):
    perm = torch.randperm(len(pairs))
    for k in range(0, len(pairs), 1024):
        b = pairs[perm[k:k + 1024]]
        neg = torch.multinomial(counts, len(b) * 5, replacement=True).view(len(b), 5)
        c = emb_in(b[:, 0])
        pos = (c * emb_out(b[:, 1])).sum(1)
        ng = torch.bmm(emb_out(neg), c.unsqueeze(2)).squeeze(2)
        loss = -(torch.nn.functional.logsigmoid(pos).mean() + torch.nn.functional.logsigmoid(-ng).sum(1).mean())
        opt.zero_grad(); loss.backward(); opt.step()
    print('epoch', epoch + 1, 'loss', round(loss.item(), 3))
W = torch.nn.functional.normalize(emb_in.weight.detach(), dim=1)
def sim(a, b):
    return float(W[vocab[a]] @ W[vocab[b]])
print()
def neighbours(w, k=6):
    sims = W @ W[vocab[w]]
    return [inv[i] for i in sims.argsort(descending=True).tolist() if inv[i] != w and i not in stop and i > 1][:k]
for w in ['loan', 'river', 'bank']:
    print(f'{w:6s} nearest: {neighbours(w)}')"""),
        md("**bank**'s nearest neighbours mix money words (*withdrew*, *deposited*, *loan*) with river words (*sat*, *stream*): its single vector has to serve both meanings."),
        md("## 2. A tiny contextual encoder\nTrain a two-layer Transformer encoder with masked-word prediction (BERT's objective, chapter 3.3). Then read out the vector it computes for **bank** in each sentence, and test whether that vector tells us which meaning is used."),
        ('code', """L = max(len(s) for s in seqs)
data = torch.tensor([s + [0] * (L - len(s)) for s in seqs])

class Encoder(torch.nn.Module):
    def __init__(self, d=64):
        super().__init__()
        self.tok = torch.nn.Embedding(V, d); self.pos = torch.nn.Embedding(L, d)
        layer = torch.nn.TransformerEncoderLayer(d, 4, 128, dropout=0.0, batch_first=True)
        self.enc = torch.nn.TransformerEncoder(layer, 2, enable_nested_tensor=False)
        self.out = torch.nn.Linear(d, V)
    def forward(self, x):
        h = self.tok(x) + self.pos(torch.arange(x.shape[1]))
        return self.enc(h, src_key_padding_mask=(x == 0))

model = Encoder()
opt = torch.optim.Adam(model.parameters(), lr=2e-3)
for step in range(600):
    b = data[torch.randint(0, len(data), (128,))]
    m = (torch.rand(b.shape) < 0.15) & (b != 0)
    x = b.masked_fill(m, 1)
    logits = model.out(model(x))
    loss = torch.nn.functional.cross_entropy(logits[m], b[m])
    opt.zero_grad(); loss.backward(); opt.step()
    if (step + 1) % 200 == 0:
        print('step', step + 1, 'masked-word loss', round(loss.item(), 3))"""),
        ('code', """model.eval()
from sklearn.linear_model import LogisticRegression
money_templates = {'deposited money at the bank', 'opened an account at the bank', 'asked the bank for a loan', 'paid the mortgage through the bank', 'withdrew cash from the bank'}
X, y, tpl = [], [], []
with torch.no_grad():
    for s in sorted(set(sentences)):
        ids = [vocab[t] for t in tok(s)]
        if vocab['bank'] not in ids:
            continue
        h = model(torch.tensor([ids]))[0, ids.index(vocab['bank'])]
        act = next(a for a in money_act + river_act if s.endswith(a))
        X.append(h.numpy()); y.append(int(act in money_templates)); tpl.append(act)
X, y = np.array(X), np.array(y)
templates = sorted(set(tpl))
test_t = set(templates[::2])                       # hold out whole sentence patterns
tr = np.array([t not in test_t for t in tpl]); te = ~tr
probe = LogisticRegression(max_iter=2000).fit(X[tr], y[tr])
print(f'{len(X)} sentences contain "bank" ({y.sum()} money, {len(y) - y.sum()} river)')
print(f'contextual "bank" vectors -> meaning, on unseen sentence patterns: {probe.score(X[te], y[te]):.0%}')
p = y[te].mean()
print(f'static Word2Vec "bank" vector -> meaning: at best {max(p, 1 - p):.0%}, by giving every sentence the same answer (the vector never changes)')"""),
        md("""A simple classifier can read the meaning of **bank** off the contextual vector, even for sentence patterns it never saw. From the static vector it can only guess, because the vector is the same every time.

## Try it yourself
- Write your own sentence with **bank** and ask `probe.predict` which meaning it reads.
- Train the encoder for only 100 steps. How much of the separation survives?"""),
    ])

if '3.3' in which:
    build(OUT + '3-3-three-objectives.ipynb', [
        intro('3.3', '3-3-language-modeling-objectives-causal-masked-seq2seq', 'Causal, masked and seq2seq objectives',
              ['Build the attention masks for each objective', 'Count how many training targets each objective gets from the same text',
               'Train the same small Transformer two ways and compare filling a blank versus continuing a sentence'], 20),
        ('code', "import torch, numpy as np, re, random\ntorch.manual_seed(0); random.seed(0)"),
        md("## 1. What each objective is allowed to see"),
        ('code', """n = 6
causal = torch.tril(torch.ones(n, n, dtype=torch.int))
full = torch.ones(n, n, dtype=torch.int)
print('causal: row i may attend to columns 0..i')
print(causal.numpy())
print('masked (bidirectional): every row sees every column')
print(full.numpy())"""),
        md("## 2. A corpus where the right-hand context matters\nThe subject (who did it) can only be guessed from what they did, which comes **after** it."),
        ('code', """roles = {'doctor': ['examined the patient', 'prescribed a drug', 'read the scan'],
         'banker': ['approved the loan', 'checked the account', 'reviewed the mortgage'],
         'engineer': ['repaired the network', 'restarted the router', 'replaced the cable']}
sentences = []
for _ in range(3000):
    r = random.choice(list(roles))
    sentences.append(f'the {r} {random.choice(roles[r])} today')
tok = lambda s: s.split()
vocab = {'<pad>': 0, '<mask>': 1}
for s in sentences:
    for t in tok(s):
        vocab.setdefault(t, len(vocab))
inv = {i: w for w, i in vocab.items()}
V = len(vocab)
L = max(len(tok(s)) for s in sentences)
data = torch.tensor([[vocab[t] for t in tok(s)] + [0] * (L - len(tok(s))) for s in sentences])
print(sentences[:3])
tokens = int((data != 0).sum())
print(f'training targets from {tokens:,} tokens: causal {int((data[:, 1:] != 0).sum()):,}, masked (15%) about {int(0.15 * tokens):,}')"""),
        md("## 3. Train the same model with each objective"),
        ('code', """class LM(torch.nn.Module):
    def __init__(self, d=64):
        super().__init__()
        self.tok = torch.nn.Embedding(V, d); self.pos = torch.nn.Embedding(L, d)
        layer = torch.nn.TransformerEncoderLayer(d, 4, 128, dropout=0.0, batch_first=True)
        self.enc = torch.nn.TransformerEncoder(layer, 2); self.out = torch.nn.Linear(d, V)
    def forward(self, x, causal=False):
        mask = torch.nn.Transformer.generate_square_subsequent_mask(x.shape[1]) if causal else None
        return self.out(self.enc(self.tok(x) + self.pos(torch.arange(x.shape[1])), mask=mask))

def train(kind, steps=500):
    torch.manual_seed(0)
    m = LM(); opt = torch.optim.Adam(m.parameters(), lr=2e-3)
    for _ in range(steps):
        b = data[torch.randint(0, len(data), (128,))]
        if kind == 'causal':
            logits = m(b[:, :-1], causal=True)
            loss = torch.nn.functional.cross_entropy(logits.reshape(-1, V), b[:, 1:].reshape(-1), ignore_index=0)
        else:
            mk = (torch.rand(b.shape) < 0.15) & (b != 0)
            logits = m(b.masked_fill(mk, 1))
            loss = torch.nn.functional.cross_entropy(logits[mk], b[mk])
        opt.zero_grad(); loss.backward(); opt.step()
    return m.eval()
causal_lm, masked_lm = train('causal'), train('masked')
print('trained both')"""),
        md("## 4. Task A: fill in the blank \"the ___ approved the loan today\""),
        ('code', """test = random.sample(sentences, 300)
def fill_accuracy(m, kind):
    ok = 0
    with torch.no_grad():
        for s in test:
            ids = [vocab[t] for t in tok(s)]
            if kind == 'masked':
                x = torch.tensor([ids[:1] + [1] + ids[2:]])
                pred = m(x)[0, 1].argmax().item()
            else:  # causal can only use the left context: 'the'
                pred = m(torch.tensor([ids[:1]]), causal=True)[0, -1].argmax().item()
            ok += pred == ids[1]
    return ok / len(test)
print(f'masked model fills the subject correctly: {fill_accuracy(masked_lm, "masked"):.0%}')
print(f'causal model, which cannot look right:    {fill_accuracy(causal_lm, "causal"):.0%}  (chance is 33%)')"""),
        md("## 5. Task B: continue \"the banker\""),
        ('code', """def generate(m, prompt, n=4):
    ids = [vocab[t] for t in prompt.split()]
    with torch.no_grad():
        for _ in range(n):
            ids.append(m(torch.tensor([ids]), causal=True)[0, -1].argmax().item())
    return ' '.join(inv[i] for i in ids)
for p in ['the banker', 'the doctor', 'the engineer']:
    print('causal model:', generate(causal_lm, p))"""),
        md("""The masked model sees both sides, so it fills blanks well but has no built-in way to write left to right. The causal model writes naturally but cannot use words that come later. A **seq2seq** model combines the two: a bidirectional encoder reads the whole input, and a causal decoder writes the output.

## Try it yourself
- Lower the masking rate to 5%. How does training speed change?
- Ask the causal model to continue "the doctor examined". Is it consistent with the subject?"""),
    ])

if '3.4' in which:
    build(OUT + '3-4-three-families.ipynb', [
        intro('3.4', '3-4-evolution-of-llms-gpt-bert-t5-families-compared', 'Encoder, decoder, encoder-decoder',
              ['Count the parameters of BERT-base, GPT-2 small and T5-base from their published shapes',
               'Build each family in PyTorch and check the counts', 'See which family can generate text and which cannot'], 10),
        ('code', "import torch\n_ = torch.manual_seed(0)"),
        md("## 1. Parameters from published shapes\nEach Transformer layer has attention (4 × d × d) and a feed-forward network (2 × d × d_ff), plus small biases and norms. Embeddings add vocabulary × d."),
        ('code', """def layer(d, ff, cross=False):
    attn = 4 * d * d + 4 * d
    ffn = 2 * d * ff + d + ff
    norms = (3 if cross else 2) * 2 * d
    return attn * (2 if cross else 1) + ffn + norms

configs = {
    'BERT-base (encoder-only)': dict(vocab=30522, d=768, ff=3072, enc=12, dec=0, pos=512),
    'GPT-2 small (decoder-only)': dict(vocab=50257, d=768, ff=3072, enc=0, dec=12, pos=1024),
    'T5-base (encoder-decoder)': dict(vocab=32128, d=768, ff=3072, enc=12, dec=12, pos=0),
}
for name, c in configs.items():
    emb = c['vocab'] * c['d'] + c['pos'] * c['d']
    enc = c['enc'] * layer(c['d'], c['ff'])
    dec = c['dec'] * layer(c['d'], c['ff'], cross=(c['enc'] > 0))
    print(f'{name:28s} embeddings {emb / 1e6:5.1f}M  encoder {enc / 1e6:5.1f}M  decoder {dec / 1e6:5.1f}M  total ≈ {(emb + enc + dec) / 1e6:4.0f}M')"""),
        md("Published sizes are about 110M, 124M and 220M. The small differences come from details such as BERT's pooler and T5's relative position biases."),
        md("## 2. Build each family and count"),
        ('code', """d, ff = 768, 3072
enc = torch.nn.TransformerEncoder(torch.nn.TransformerEncoderLayer(d, 12, ff, batch_first=True), 12)
dec = torch.nn.TransformerDecoder(torch.nn.TransformerDecoderLayer(d, 12, ff, batch_first=True), 12)
count = lambda m: sum(p.numel() for p in m.parameters()) / 1e6
print(f'12 encoder layers: {count(enc):.1f}M')
print(f'12 decoder layers with cross-attention: {count(dec):.1f}M')
print(f'BERT-base ≈ embeddings 24M + encoder {count(enc):.0f}M')
print(f'T5-base   ≈ embeddings 25M + encoder {count(enc):.0f}M + decoder {count(dec):.0f}M')"""),
        md("## 3. Who can generate?\nOnly a model with a causal decoder writes left to right. An encoder-only model outputs one vector per input token, which a task head turns into labels."),
        ('code', """x = torch.randn(1, 10, d)
print('encoder output shape:', tuple(enc(x).shape), '-> one vector per input token, for classification or tagging')
mask = torch.nn.Transformer.generate_square_subsequent_mask(10)
print('decoder output shape:', tuple(dec(x, memory=x, tgt_mask=mask).shape), '-> next-token scores at every position, for generation')"""),
        md("""## Try it yourself
- Change BERT to BERT-large (d=1024, ff=4096, 24 layers). Do you get about 340M?
- Work out GPT-3 (d=12288, ff=49152, 96 layers, vocab 50257). Do you get about 175B?"""),
    ])

if '3.5' in which:
    build(OUT + '3-5-bpe-from-scratch.ipynb', [
        intro('3.5', '3-5-tokenizers-deep-dive-bpe-wordpiece-sentencepiece', 'Build a BPE tokenizer from scratch',
              ['Learn byte-pair-encoding merges from a small corpus', 'Watch vocabulary size trade off against sequence length',
               'See why rare words and other languages cost more tokens'], 15),
        md("## 1. Training text"),
        ('code', """import re, collections
text = '''the customer opened a new account and asked about the overdraft limit on the account
the bank approved the loan and the customer paid the first payment on the loan
interest on the loan is paid monthly and the payment is taken from the account
the patient was treated by the doctor and the nurse checked the patient again
the doctor prescribed a treatment and the patient started the treatment today
the network engineer restarted the router and the network came back online
customers reported slow network speeds and the engineer replaced the router
''' * 20
words = collections.Counter(re.findall(r'[a-z]+', text))
print(len(words), 'distinct words,', sum(words.values()), 'words in total')"""),
        md("## 2. Learn merges\nStart from characters. Repeatedly glue together the most frequent adjacent pair."),
        ('code', """def learn_bpe(words, n_merges):
    vocab = {tuple(w) + ('</w>',): c for w, c in words.items()}
    merges = []
    for _ in range(n_merges):
        pairs = collections.Counter()
        for w, c in vocab.items():
            for a, b in zip(w, w[1:]):
                pairs[a, b] += c
        if not pairs:
            break
        best = max(pairs, key=pairs.get)
        merges.append(best)
        new = {}
        for w, c in vocab.items():
            out, i = [], 0
            while i < len(w):
                if i < len(w) - 1 and (w[i], w[i + 1]) == best:
                    out.append(w[i] + w[i + 1]); i += 2
                else:
                    out.append(w[i]); i += 1
            new[tuple(out)] = c
        vocab = new
    return merges

def encode(word, merges):
    w = list(word) + ['</w>']
    for a, b in merges:
        i, out = 0, []
        while i < len(w):
            if i < len(w) - 1 and w[i] == a and w[i + 1] == b:
                out.append(a + b); i += 2
            else:
                out.append(w[i]); i += 1
        w = out
    return w

merges = learn_bpe(words, 120)
print('first 10 merges:', [a + b for a, b in merges[:10]])"""),
        md("## 3. Common words become one token; rare words are built from pieces"),
        ('code', """for w in ['the', 'account', 'payment', 'overdraft', 'repayments', 'cryptocurrency']:
    print(f'{w:15s} -> {encode(w, merges)}')"""),
        md("## 4. Vocabulary size versus sequence length"),
        ('code', """sample = re.findall(r'[a-z]+', text)[:300]
print('merges  vocab size  tokens per word')
for n in [0, 20, 60, 120, 250]:
    m = learn_bpe(words, n)
    toks = sum(len(encode(w, m)) for w in sample)
    vocab_size = len(set(ch for w in words for ch in w)) + 1 + len(m)
    print(f'{n:6d}  {vocab_size:10d}  {toks / len(sample):15.2f}')"""),
        md("## 5. Other languages pay more\nThis tokenizer learned only English. The same idea in Spanish and German splits into many more pieces."),
        ('code', """m = learn_bpe(words, 250)
for lang, s in [('English', 'the customer paid the loan'), ('Spanish', 'el cliente pago el prestamo'), ('German', 'der kunde bezahlte den kredit')]:
    ws = s.split()
    n = sum(len(encode(w, m)) for w in ws)
    print(f'{lang:8s} {n:2d} tokens for {len(ws)} words ({n / len(ws):.1f} per word)')"""),
        md("""More tokens means higher cost, more of the context window used, and often weaker quality. Production tokenizers train on many languages to reduce this gap.

## Try it yourself
- Add a few Spanish sentences to the training text and retrain. How much does the Spanish count drop?
- Print `merges[100:120]`. Are the late merges whole words?"""),
    ])

if '3.6' in which:
    build(OUT + '3-6-scaling-laws.ipynb', [
        intro('3.6', '3-6-scaling-laws-emergent-abilities', 'Scaling laws and the emergence illusion',
              ['Use the published Chinchilla formula to predict loss from model size and data',
               'Find the compute-optimal model size for a budget', 'See how an all-or-nothing metric makes smooth progress look sudden'], 15),
        ('code', "import numpy as np"),
        md("## 1. The Chinchilla loss formula\nHoffmann et al. (2022) fitted loss as a constant plus one term that shrinks with parameters N and one that shrinks with training tokens D."),
        ('code', """E, A, B, alpha, beta = 1.69, 406.4, 410.7, 0.34, 0.28
loss = lambda N, D: E + A / N ** alpha + B / D ** beta
flops = lambda N, D: 6 * N * D
for name, N, D in [('Gopher', 280e9, 300e9), ('Chinchilla', 70e9, 1.4e12)]:
    print(f'{name:10s} N = {N / 1e9:4.0f}B  D = {D / 1e12:.1f}T tokens  compute = {flops(N, D):.2e}  predicted loss = {loss(N, D):.3f}')"""),
        md("Similar compute, a model four times smaller trained on almost five times more data, and a lower predicted loss."),
        md("## 2. The best split for a budget"),
        ('code', """print('compute      best N     best D    tokens per parameter')
for C in [1e21, 1e22, 1e23, 1e24, 1e25]:
    Ns = np.logspace(8, 13, 2000)
    Ds = C / (6 * Ns)
    i = np.argmin(loss(Ns, Ds))
    print(f'{C:.0e}   {Ns[i] / 1e9:7.1f}B  {Ds[i] / 1e9:8.0f}B  {Ds[i] / Ns[i]:10.0f}')"""),
        md("Both N and D grow with the budget. This fit puts the best ratio at roughly 50 to 120 tokens per parameter; the paper's other two methods give about 20, which is the rule of thumb most people quote. Many 2026 models train far past this ratio on purpose, because a smaller model is cheaper to **serve** (chapter 2.8)."),
        md("## 3. Emergence or measurement?\nSuppose a model's chance of getting **each digit** of a 5-digit sum right improves smoothly with scale. Score it with exact match, where all 5 digits must be right."),
        ('code', """scales = np.logspace(20, 25, 11)
per_digit = 1 / (1 + np.exp(-2.2 * (np.log10(scales) - 22.5)))
print('compute    per-digit accuracy   exact match (all 5 digits)')
for c, p in zip(scales, per_digit):
    print(f'{c:.0e}   {p:17.0%}   {p ** 5:24.1%}')"""),
        md("""The per-digit curve rises steadily. Exact match stays near zero and then shoots up, which looks like a sudden new ability. Same model, different ruler.

## Try it yourself
- Change the answer length from 5 digits to 10. Does the jump look even more sudden?
- In section 2, what model size does the formula suggest for 1e26 operations?"""),
    ])

if '3.7' in which:
    build(OUT + '3-7-choosing-a-base-model.ipynb', [
        intro('3.7', '3-7-2026-model-landscape-open-vs-closed-size-classes-choosing-a-base-model', 'Choosing a base model',
              ['Turn hard requirements into filters', 'Compare monthly API cost with self-hosting at different volumes',
               'Estimate the GPU memory each size class needs'], 15,
              '\n\n**Note:** prices and model details here are illustrative placeholders. Replace them with current quotes before making a decision.'),
        md("## 1. Candidates by class\nEach row is a type of option, not a specific product."),
        ('code', """candidates = [
    dict(name='Closed frontier API', open_weights=False, params_b=None, quality=95, price_per_m=10.0),
    dict(name='Closed mid-size API', open_weights=False, params_b=None, quality=85, price_per_m=1.0),
    dict(name='Open frontier MoE (self-host)', open_weights=True, params_b=1000, quality=90, price_per_m=None),
    dict(name='Open mid-size (self-host)', open_weights=True, params_b=70, quality=80, price_per_m=None),
    dict(name='Open small (self-host)', open_weights=True, params_b=8, quality=65, price_per_m=None),
]"""),
        md("## 2. Hard requirements first\nA bank's data may not leave its own environment, and the task needs a quality score of at least 75 on its own evaluation set."),
        ('code', """must_self_host, min_quality = True, 75
for c in candidates:
    reasons = []
    if must_self_host and not c['open_weights']:
        reasons.append('cannot self-host')
    if c['quality'] < min_quality:
        reasons.append(f"quality {c['quality']} < {min_quality}")
    print(f"{c['name']:30s} {'OK' if not reasons else 'out: ' + ', '.join(reasons)}")"""),
        md("## 3. Memory to host the weights"),
        ('code', """for c in candidates:
    if c['params_b']:
        row = ', '.join(f'{bits}-bit {c["params_b"] * bits / 8:6.0f} GB' for bits in (16, 8, 4))
        print(f"{c['name']:30s} {row}")
print('(weights only; serving also needs memory for the KV cache, chapter 4.5)')"""),
        md("## 4. API cost versus self-hosting by volume\nAssumptions: 1,500 tokens per request; a self-hosted mid-size model on a GPU server at an assumed $30,000 per month all-in."),
        ('code', """tokens_per_req, server_month = 1500, 30000
print('requests/day   frontier API   mid-size API   self-host mid-size')
for rpd in [1_000, 10_000, 100_000, 1_000_000]:
    m_tokens = rpd * 30 * tokens_per_req / 1e6
    print(f'{rpd:12,d}   ${m_tokens * 10:12,.0f}   ${m_tokens * 1:12,.0f}   ${server_month:16,.0f}')
breakeven = server_month / (30 * tokens_per_req / 1e6 * 1.0)
print(f'\\nself-hosting beats the mid-size API above about {breakeven:,.0f} requests per day')"""),
        md("""At low volume an API is far cheaper; at high volume self-hosting can win, if your team can run it. Compliance can override cost entirely, as in section 2.

## Try it yourself
- Change `must_self_host` to `False`. Which option is cheapest at 10,000 requests per day?
- Halve the tokens per request. How does the break-even point move?"""),
    ])

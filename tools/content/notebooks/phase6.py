import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from nb import build

OUT = ROOT + '/notebooks/phase-6/'
SITE = 'https://agenticforze.github.io/AI-Regenesis-Learn/docs/rag-knowledge-systems/'


def intro(ch, slug, title, does, minutes, extra=''):
    items = '\n'.join(f'- {d}' for d in does)
    return ('md', f"""# {ch} Hands-on: {title}

Part of **Regenesis Learn** · Phase 6 · [Chapter {ch}]({SITE}{slug})

**What you'll do**
{items}

**Time:** about {minutes} minutes. Run each cell in order with **Shift + Enter**. Everything runs offline in Colab with scikit-learn and NumPy; no GPU, keys or downloads are needed.{extra}""")


md = lambda t: ('md', t)
which = sys.argv[1:] or [f'6.{i}' for i in range(1, 11)]

KB = r'''import numpy as np, re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
rng = np.random.default_rng(0)
docs = {
 'card-fees-2026': 'Foreign transaction fee on debit cards is 2.5 percent from March 2026. Before that it was 3 percent.',
 'overdraft-policy': 'Overdraft fees are capped at 3 per month. Customers can opt out of overdraft coverage at any branch.',
 'mortgage-rates': 'The standard 30-year fixed mortgage rate is 6.1 percent for loans approved this quarter.',
 'wire-limits': 'Online wire transfers are limited to 25000 dollars per day unless the client signs a higher limit agreement.',
 'kyc-refresh': 'High-risk clients must complete a KYC refresh every 12 months. Standard clients every 36 months.',
 'dispute-window': 'Card disputes must be filed within 60 days of the statement date on which the charge appeared.',
 'savings-apy': 'The premium savings account pays 4.0 percent APY on balances above 10000 dollars.',
 'branch-hours': 'Branches open 9am to 5pm on weekdays and 9am to 1pm on Saturdays. Closed on Sundays.',
 'fraud-alerts': 'Customers receive a text alert for card purchases over 500 dollars or from a new country.',
 'loan-hardship': 'Borrowers facing hardship can request a payment pause of up to 3 months once per loan.',
 'sanctions-screening': 'Every outgoing international wire is screened against sanctions lists before release.',
 'data-retention': 'Customer call recordings are retained for 7 years to meet record-keeping rules.',
}
ids = list(docs)
texts = [docs[i] for i in ids]'''

if '6.1' in which:
    build(OUT + '6-1-why-rag.ipynb', [
        intro('6.1', '6-1-why-rag-limits-of-parametric-knowledge', 'Frozen memory versus retrieval',
              ['Ask questions of a "model" whose knowledge was frozen at training time', 'Answer the same questions by retrieving from current documents, with sources',
               'Count stale answers, missing answers and answers you can trace'], 10),
        ('code', KB),
        md("## 1. A model's memory, frozen last year\nIts \"knowledge\" is what was true when training data was collected. Some policies changed since, and some private ones it never saw."),
        ('code', """parametric = {'foreign transaction fee': '3 percent', 'overdraft fees cap': '5 per month', 'wire limit': '25000 dollars per day',
              'dispute window': '60 days', 'mortgage rate': '6.8 percent'}
questions = [('What is the foreign transaction fee on debit cards?', 'foreign transaction fee', '2.5 percent'),
             ('How many overdraft fees can be charged per month?', 'overdraft fees cap', '3 per month'),
             ('What is the daily online wire limit?', 'wire limit', '25000 dollars per day'),
             ('How long do customers have to dispute a card charge?', 'dispute window', '60 days'),
             ('What is the 30-year fixed mortgage rate?', 'mortgage rate', '6.1 percent'),
             ('How often must high-risk clients refresh KYC?', 'kyc', '12 months'),
             ('How long are call recordings kept?', 'retention', '7 years'),
             ('What APY does premium savings pay?', 'apy', '4.0 percent')]
right = stale = missing = 0
for q, key, truth in questions:
    ans = parametric.get(key)
    if ans is None: missing += 1; verdict = 'no knowledge (would guess)'
    elif ans == truth: right += 1; verdict = 'right'
    else: stale += 1; verdict = f'STALE: says {ans}'
    print(f'{q[:52]:52s} {verdict}')
print(f'\\nright {right}, stale {stale}, missing {missing} of {len(questions)}; sources cited: 0')"""),
        md("## 2. Retrieval: look it up in today's documents"),
        ('code', """vec = TfidfVectorizer(stop_words='english').fit(texts)
D = vec.transform(texts)
def retrieve(q, k=1):
    s = (D @ vec.transform([q]).T).toarray().ravel()
    return [ids[i] for i in np.argsort(-s)[:k]]
right = 0
for q, key, truth in questions:
    src = retrieve(q)[0]
    ok = truth in docs[src]; right += ok
    print(f'{q[:52]:52s} {"right" if ok else "WRONG"}  [source: {src}]')
print(f'\\nright {right} of {len(questions)}; every answer carries its source')"""),
        md("""Updating the documents updates the answers, the next day, with no retraining. Each answer points to a source someone can check.

## Try it yourself
- Change the overdraft cap in `docs` to 2 per month and re-run section 2.
- Ask a question none of the documents answer. What should the system do?"""),
    ])

if '6.2' in which:
    build(OUT + '6-2-vector-search.ipynb', [
        intro('6.2', '6-2-embeddings-vector-search-foundations', 'Embeddings, exact search and approximate search',
              ['Build dense vectors for 20,000 short documents', 'Compare exact search with an IVF approximate index',
               'Measure the recall you give up for the speed you gain'], 15),
        ('code', "import numpy as np, time\nrng = np.random.default_rng(0)"),
        md("## 1. 20,000 vectors with structure\nReal embeddings cluster by topic. These synthetic 128-dimensional vectors do too."),
        ('code', """N, d, topics = 20_000, 128, 200
centers = rng.normal(0, 1, (topics, d))
X = centers[rng.integers(0, topics, N)] + 0.6 * rng.normal(0, 1, (N, d))
X /= np.linalg.norm(X, axis=1, keepdims=True)
Q = centers[rng.integers(0, topics, 200)] + 0.6 * rng.normal(0, 1, (200, d)); Q /= np.linalg.norm(Q, axis=1, keepdims=True)
print(X.shape, 'vectors; 200 queries')"""),
        md("## 2. Exact search: compare with everything"),
        ('code', """t = time.perf_counter()
S = Q @ X.T
exact = np.argsort(-S, axis=1)[:, :10]
t_exact = (time.perf_counter() - t) / len(Q) * 1000
print(f'exact top-10: {t_exact:.2f} ms per query, {N:,} comparisons each')"""),
        md("## 3. IVF: group vectors into cells, search only the nearest cells"),
        ('code', """from sklearn.cluster import KMeans
nlist = 256
km = KMeans(nlist, n_init=1, random_state=0).fit(X[::4])
assign = km.predict(X)
cells = [np.where(assign == c)[0] for c in range(nlist)]
def ivf_search(q, nprobe):
    near = np.argsort(-(km.cluster_centers_ @ q))[:nprobe]
    cand = np.concatenate([cells[c] for c in near])
    s = X[cand] @ q
    return cand[np.argsort(-s)[:10]], len(cand)
print('nprobe   recall@10   vectors compared   ms per query')
for nprobe in (1, 4, 16, 64):
    t = time.perf_counter(); rec = []; comp = []
    for i, q in enumerate(Q):
        got, n = ivf_search(q, nprobe)
        rec.append(len(set(got) & set(exact[i])) / 10); comp.append(n)
    ms = (time.perf_counter() - t) / len(Q) * 1000
    print(f'{nprobe:6d}   {np.mean(rec):9.1%}   {np.mean(comp):16,.0f}   {ms:12.2f}')"""),
        md("""Probing more cells finds more of the true neighbors but compares more vectors. Production indexes (HNSW, IVF-PQ) make the same trade with better constants. Tune it against **your** recall target.

## Try it yourself
- Increase the noise from 0.6 to 1.0 (less clustered data). How does recall at nprobe = 4 change?
- Halve `nlist`. What happens to speed and recall?"""),
    ])

if '6.3' in which:
    build(OUT + '6-3-vector-db-sizing.ipynb', [
        intro('6.3', '6-3-vector-databases-compared', 'Sizing and filtering in a vector database',
              ['Estimate memory for 10 million vectors at different precisions', 'Compress vectors with product quantization and measure the recall cost',
               'See why filtering after search can return too few results'], 15),
        ('code', "import numpy as np\nrng = np.random.default_rng(0)"),
        md("## 1. Memory at scale"),
        ('code', """n, d = 10_000_000, 1024
for name, bytes_per in [('float32', 4 * d), ('float16', 2 * d), ('int8', d), ('PQ, 64 bytes', 64)]:
    print(f'{name:12s} {n * bytes_per / 1e9:8.1f} GB for the raw vectors')
print('(HNSW graph links add roughly 2 × M × 4 bytes per vector; M = 16 adds about 1.3 GB)')"""),
        md("## 2. Product quantization: compress, then measure recall"),
        ('code', """from sklearn.cluster import KMeans
N, d, m, k = 5000, 64, 8, 256
centers = rng.normal(0, 1, (50, d))
X = centers[rng.integers(0, 50, N)] + 0.5 * rng.normal(0, 1, (N, d))
Q = centers[rng.integers(0, 50, 100)] + 0.5 * rng.normal(0, 1, (100, d))
sub = d // m
books = [KMeans(k, n_init=1, random_state=0).fit(X[:, j * sub:(j + 1) * sub]) for j in range(m)]
codes = np.stack([books[j].predict(X[:, j * sub:(j + 1) * sub]) for j in range(m)], 1)
recon = np.hstack([books[j].cluster_centers_[codes[:, j]] for j in range(m)])
true = np.argsort(((Q[:, None] - X[None]) ** 2).sum(-1), 1)[:, :10]
approx = np.argsort(((Q[:, None] - recon[None]) ** 2).sum(-1), 1)[:, :10]
rec = np.mean([len(set(a) & set(t)) / 10 for a, t in zip(approx, true)])
print(f'{d * 4} bytes per vector → {m} bytes ({d * 4 // m}× smaller); recall@10 = {rec:.0%}')
approx50 = np.argsort(((Q[:, None] - recon[None]) ** 2).sum(-1), 1)[:, :50]
fixed = [c[np.argsort(((X[c] - q) ** 2).sum(1))][:10] for c, q in zip(approx50, Q)]
print(f're-scoring the top 50 with full vectors: recall@10 = {np.mean([len(set(f) & set(t)) / 10 for f, t in zip(fixed, true)]):.0%}')"""),
        md("## 3. Pre-filter versus post-filter\n100,000 documents; only 2% belong to client A. A user from client A asks for the 10 best matches."),
        ('code', """N = 100_000
client = np.where(rng.random(N) < 0.02, 'A', 'other')
scores = rng.random(N)
top100 = np.argsort(-scores)[:100]
post = [i for i in top100 if client[i] == 'A'][:10]
pre = np.argsort(-np.where(client == 'A', scores, -1))[:10]
print(f'post-filter (search 100, then keep client A): {len(post)} results')
print(f'pre-filter (search only client A): {len(pre)} results')"""),
        md("""Filtering after a fixed-size search can return almost nothing for small tenants. Filter inside the search, or keep separate indexes when isolation is a hard requirement.

## Try it yourself
- Use m = 16 sub-vectors. How do size and recall change?
- Make client A 0.5% of the data. How many post-filter results remain?"""),
    ])

if '6.4' in which:
    build(OUT + '6-4-hybrid-retrieval.ipynb', [
        intro('6.4', '6-4-rag-architecture-deep-dive', 'Chunking, keyword, dense and hybrid retrieval',
              ['Chunk a policy document two ways and see what a bad split loses', 'Retrieve with keywords (BM25), dense vectors and both fused',
               'Measure hit rate on exact-term and paraphrased questions'], 15),
        ('code', KB + """
extra = {
 'atm-fees': 'Out-of-network ATM withdrawals cost 3 dollars each, refunded for premium account holders.',
 'joint-accounts': 'Joint account holders each have full access and are jointly liable for any overdraft.',
 'student-accounts': 'Student checking has no monthly fee until the holder turns 25.',
 'credit-limit': 'Credit limit increases are reviewed automatically every 6 months based on payment history.',
}
docs.update(extra); ids = list(docs); texts = [docs[i] for i in ids]"""),
        md("## 1. Chunking: keep related facts together"),
        ('code', """policy = ('Section 4.2 Early repayment. Borrowers may repay the loan in full at any time. '
          'A fee of 2 percent applies if repayment happens within the first 24 months. '
          'Section 4.3 Late payment. A late fee of 25 dollars applies after 15 days.')
def fixed_chunks(text, n=12):
    w = text.split(); return [' '.join(w[i:i + n]) for i in range(0, len(w), n)]
def section_chunks(text):
    return [s.strip() for s in re.split(r'(?=Section \\d)', text) if s.strip()]
for name, ch in [('fixed 12-word chunks', fixed_chunks(policy)), ('section-aware chunks', section_chunks(policy))]:
    print(name)
    for c in ch: print('   |', c)"""),
        md("The fixed split separates \"2 percent\" from the 24-month condition. A question about early repayment may retrieve a chunk that states the fee without its condition."),
        md("## 2. Three retrievers"),
        ('code', """def tok(s):
    return [w[:-1] if len(w) > 3 and w.endswith('s') else w for w in re.findall(r'[a-z0-9]+', s.lower())]
toks = [tok(t) for t in texts]; avgdl = np.mean([len(t) for t in toks])
dfc = {}
for t in toks:
    for w in set(t): dfc[w] = dfc.get(w, 0) + 1
def bm25(q, k1=1.5, b=0.75):
    s = np.zeros(len(texts))
    for w in tok(q):
        if w not in dfc: continue
        idf = np.log(1 + (len(texts) - dfc[w] + 0.5) / (dfc[w] + 0.5))
        for i, t in enumerate(toks):
            f = t.count(w); s[i] += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * len(t) / avgdl))
    return s
syn = 'fee charge cost price | limit cap maximum | dispute challenge contest | branch office visit | savings deposit interest apy | refresh update review | abroad overseas foreign international | pause hold defer | kept stored store retained retain | call phone recording | open hour day | purchase charge transaction'
groups = [g.split() for g in syn.split('|')]
def expand(s): return ' '.join(tok(s)) + ' ' + ' '.join(w for g in groups if any(x in tok(s) for x in g) for w in g)
vec = TfidfVectorizer().fit([expand(t) for t in texts])
D = vec.transform([expand(t) for t in texts])
svd = TruncatedSVD(12, random_state=0).fit(D)
E = svd.transform(D); E /= np.linalg.norm(E, axis=1, keepdims=True)
def dense(q):
    v = svd.transform(vec.transform([expand(q)]))[0]; return E @ (v / np.linalg.norm(v))
def rrf(*score_lists, k=60):
    out = np.zeros(len(texts))
    for s in score_lists:
        for r, i in enumerate(np.argsort(-s)): out[i] += 1 / (k + r + 1)
    return out
print('dense vectors use a tiny synonym list to mimic what real embedding models learn')"""),
        md("## 3. Exact-term and paraphrased questions"),
        ('code', """tests = [('KYC refresh period for high-risk clients', 'kyc-refresh', 'exact'),
         ('APY on premium savings', 'savings-apy', 'exact'),
         ('Out-of-network ATM withdrawals', 'atm-fees', 'exact'),
         ('sanctions screening of international wires', 'sanctions-screening', 'exact'),
         ('What does it cost to pay abroad?', 'card-fees-2026', 'paraphrase'),
         ('Can I defer repayments when money is tight?', 'loan-hardship', 'paraphrase'),
         ('How long do you store my phone calls?', 'data-retention', 'paraphrase'),
         ('Which days can I visit an office?', 'branch-hours', 'paraphrase'),
         ('How do I contest a purchase?', 'dispute-window', 'paraphrase'),
         ('What interest does the top deposit product give?', 'savings-apy', 'paraphrase')]
print('retriever   exact-term hit@3   paraphrase hit@3')
for name, f in [('keyword', bm25), ('dense', dense), ('hybrid', lambda q: rrf(bm25(q), dense(q)))]:
    res = {'exact': [], 'paraphrase': []}
    for q, gold, kind in tests:
        res[kind].append(gold in [ids[i] for i in np.argsort(-f(q))[:3]])
    print(f'{name:9s}   {np.mean(res["exact"]):16.0%}   {np.mean(res["paraphrase"]):16.0%}')"""),
        md("""Keywords miss paraphrases that share no words with the document. On this tiny corpus the dense retriever does best on its own; on real corpora full of product codes, IDs and names, dense models also miss exact terms, which is why fusing both (reciprocal rank fusion) is the safer default.

## Try it yourself
- Remove the synonym list from `expand`. What happens to dense retrieval on paraphrases?
- Write a question that uses an account code. Which retriever finds it?"""),
    ])

if '6.5' in which:
    build(OUT + '6-5-advanced-rag.ipynb', [
        intro('6.5', '6-5-advanced-rag-patterns', 'Query rewriting, reranking and corrective retrieval',
              ['Rewrite a vague question into several searches and fuse the results', 'Rerank a wide candidate list with a slower, better scorer',
               'Refuse to answer when retrieval confidence is low'], 15),
        ('code', "import numpy as np\nrng = np.random.default_rng(0)"),
        md("## 1. A simulated retrieval world\n1,000 queries, each with one relevant document among 5,000. The fast first-stage retriever is noisy; a slower reranker is more accurate but too slow to run on everything."),
        ('code', """Nq, Nd = 1000, 5000
def first_stage(noise=1.0):
    s = rng.normal(0, 1, (Nq, Nd)); s[np.arange(Nq), np.arange(Nq)] += 2.6   # doc i is relevant to query i
    return s + rng.normal(0, noise, (Nq, Nd))
def rank_of_gold(s):
    return (s > s[np.arange(Nq), np.arange(Nq)][:, None]).sum(1)
def mrr(r): return np.mean(1 / (r + 1))
base = first_stage()
r = rank_of_gold(base)
print(f'single query: hit@5 {np.mean(r < 5):.0%}, MRR {mrr(r):.2f}')"""),
        md("## 2. Multi-query: rewrite, search several times, fuse"),
        ('code', """variants = [first_stage() for _ in range(3)]          # three rewrites of each question
fused = np.zeros((Nq, Nd))
for v in [base] + variants:
    order = np.argsort(-v, 1); ranks = np.empty_like(order); ranks[np.arange(Nq)[:, None], order] = np.arange(Nd)
    fused += 1 / (60 + ranks + 1)
r = rank_of_gold(fused)
print(f'4 phrasings fused: hit@5 {np.mean(r < 5):.0%}, MRR {mrr(r):.2f}')"""),
        md("## 3. Rerank the top 50 with a better scorer"),
        ('code', """top = np.argsort(-fused, 1)[:, :50]
better = rng.normal(0, 1, (Nq, 50)) + 4.0 * (top == np.arange(Nq)[:, None])
new = np.take_along_axis(top, np.argsort(-better, 1), 1)
in_top50 = (top == np.arange(Nq)[:, None]).any(1)
pos = np.where(new == np.arange(Nq)[:, None], np.arange(50)[None], 99).min(1)
print(f'gold in top 50 candidates: {in_top50.mean():.0%} (reranking cannot fix the rest)')
print(f'after reranking: hit@5 {np.mean(pos < 5):.0%}, MRR {np.mean(np.where(pos < 50, 1 / (pos + 1), 0)):.2f}')"""),
        md("## 4. Corrective retrieval: answer only when confident"),
        ('code', """conf = np.take_along_axis(better, np.argsort(-better, 1), 1)[:, 0]
correct = pos == 0
for thr in (0.0, 2.0, 3.0):
    ans = conf > thr
    print(f'threshold {thr}: answers {ans.mean():.0%} of questions, correct when answering {correct[ans].mean():.0%}, others go to search or a person')"""),
        md("""Each stage fixes a different failure: rewriting fixes vague queries, reranking fixes poor ordering, and corrective checks stop confident answers from bad context.

## Try it yourself
- Rerank the top 10 instead of 50. What do you lose?
- Pick a threshold that answers 70% of questions. How accurate is it?"""),
    ])

if '6.6' in which:
    build(OUT + '6-6-knowledge-graph.ipynb', [
        intro('6.6', '6-6-knowledge-graphs-and-llms', 'Multi-hop questions: chunks versus a graph',
              ['Build a small ownership graph from facts', 'Answer "is this client linked to a sanctioned entity?" by traversal',
               'See why top-k chunk retrieval misses links spread across documents'], 15),
        ('code', "import networkx as nx, numpy as np, re\nrng = np.random.default_rng(0)"),
        md("## 1. Facts scattered across documents"),
        ('code', """facts = [('Harbor Freight Ltd', 'owned_by', 'Blue Cove Holdings'), ('Blue Cove Holdings', 'owned_by', 'Meridian Trust'),
         ('Meridian Trust', 'controlled_by', 'Orion Capital'), ('Orion Capital', 'sanctioned', 'yes'),
         ('Lakeside Foods', 'owned_by', 'Greenfield Group'), ('Greenfield Group', 'owned_by', 'Pine Partners'),
         ('Atlas Shipping', 'owned_by', 'Orion Capital'), ('Nova Retail', 'owned_by', 'Summit Holdings')]
documents = [f'{a} is {r.replace("_", " ")} {b}.' if r != 'sanctioned' else f'{a} appears on the sanctions list.' for a, r, b in facts]
for d in documents: print('-', d)"""),
        md("## 2. A graph of entities and relationships"),
        ('code', """G = nx.DiGraph()
for a, r, b in facts:
    if r == 'sanctioned': G.nodes[a]['sanctioned'] = True if a in G else G.add_node(a, sanctioned=True)
    else: G.add_edge(a, b, rel=r)
nx.set_node_attributes(G, {n: G.nodes[n].get('sanctioned', False) for n in G}, 'sanctioned')
def linked_to_sanctions(client):
    for target in nx.descendants(G, client):
        if G.nodes[target]['sanctioned']:
            return True, nx.shortest_path(G, client, target)
    return False, None
for c in ['Harbor Freight Ltd', 'Lakeside Foods', 'Atlas Shipping', 'Nova Retail']:
    hit, path = linked_to_sanctions(c)
    print(f'{c:20s} {"LINKED: " + " → ".join(path) if hit else "no link found"}')"""),
        md("## 3. Top-k chunk retrieval on the same question"),
        ('code', """def overlap(q, d): return len(set(re.findall(r'[A-Z][a-z]+', q)) & set(re.findall(r'[A-Z][a-z]+', d)))
def chunk_answer(client, k=2):
    q = f'Is {client} linked to a sanctioned entity?'
    top = sorted(documents, key=lambda d: -overlap(q, d))[:k]
    return any('sanctions list' in d for d in top), top
for c in ['Harbor Freight Ltd', 'Atlas Shipping']:
    hit, top = chunk_answer(c)
    print(f'{c}: retrieved {top} → {"found" if hit else "missed the link"}')"""),
        md("""The four-hop chain from Harbor Freight to Orion Capital never shares words with the question, so similarity search cannot reach it. Graph traversal follows the relationships directly, and returns the path as evidence.

## Try it yourself
- Add a fact that Nova Retail's owner is controlled by Orion Capital. Re-run section 2.
- Raise k to 8 in section 3. Does the model now have everything, and would it connect it?"""),
    ])

if '6.7' in which:
    build(OUT + '6-7-semantic-cache.ipynb', [
        intro('6.7', '6-7-caching-infrastructure-for-genai-and-agents', 'Tuning a semantic cache',
              ['Embed paraphrases and different-but-similar questions', 'Sweep the similarity threshold and measure hits and wrong hits',
               'See why some answers must never be cached'], 15),
        ('code', "import numpy as np\nfrom sklearn.feature_extraction.text import TfidfVectorizer\nrng = np.random.default_rng(0)"),
        md("## 1. Cached questions, paraphrases and near misses"),
        ('code', """cached = ['what is the overdraft fee', 'how do i reset my online banking password', 'what is the daily wire transfer limit',
          'what are branch opening hours on saturday', 'how do i report a lost debit card', 'what is the mortgage rate for 30 years fixed']
paraphrases = ['what fee is charged for an overdraft', 'reset password for online banking', 'daily limit for wire transfers',
               'saturday branch opening hours', 'report my lost debit card', '30 years fixed mortgage rate']
near_misses = ['what is the overdraft limit', 'how do i reset my card pin', 'what is the daily atm withdrawal limit',
               'what are branch opening hours on sunday', 'how do i report a stolen credit card', 'what is the mortgage rate for 15 years fixed']
vec = TfidfVectorizer(ngram_range=(1, 2)).fit(cached + paraphrases + near_misses)
C = vec.transform(cached)
def best(q):
    s = (C @ vec.transform([q]).T).toarray().ravel(); return s.max(), s.argmax()"""),
        md("## 2. Sweep the threshold"),
        ('code', """print('threshold   paraphrases served from cache   near misses wrongly served')
for thr in (0.3, 0.4, 0.5, 0.6, 0.7):
    hits = np.mean([best(q)[0] >= thr for q in paraphrases])
    wrong = np.mean([best(q)[0] >= thr for q in near_misses])
    print(f'{thr:9.1f}   {hits:29.0%}   {wrong:26.0%}')"""),
        md("A near miss served from cache is a **wrong answer** delivered confidently: Sunday hours for a Saturday question, a PIN reset for a password reset. Measure both rates on your own traffic."),
        md("## 3. What should never be cached"),
        ('code', """policy = {'general policy answer': 'cache, expire when the policy changes',
          'account-specific answer (balance, limits for this customer)': 'never share across users',
          'answer built from retrieved documents': 'cache with document versions; invalidate on update',
          'long, stable system prompt': 'provider prompt caching (prefix cache)'}
for k, v in policy.items(): print(f'{k:62s} → {v}')"""),
        md("""## Try it yourself
- Add three of your own near misses. Which threshold keeps wrong hits at zero?
- Use word unigrams only (`ngram_range=(1, 1)`). Does separation get better or worse?"""),
    ])

if '6.8' in which:
    build(OUT + '6-8-rag-evaluation.ipynb', [
        intro('6.8', '6-8-evaluating-rag-systems', 'Retrieval metrics and faithfulness',
              ['Compute recall@k, precision@k, MRR and nDCG for two retrievers', 'Score answers for faithfulness: are their claims supported by the retrieved context?',
               'See how a fluent answer can be unfaithful'], 15),
        ('code', "import numpy as np"),
        md("## 1. Retrieval metrics\nFive questions; for each, the IDs a retriever returned (in order) and the IDs that are actually relevant."),
        ('code', """gold = {1: {'a'}, 2: {'b', 'c'}, 3: {'d'}, 4: {'e'}, 5: {'f', 'g'}}
runs = {'retriever v1': {1: ['x', 'a', 'y', 'z', 'w'], 2: ['b', 'x', 'y', 'c', 'z'], 3: ['x', 'y', 'z', 'w', 'v'], 4: ['e', 'x', 'y', 'z', 'w'], 5: ['x', 'f', 'y', 'g', 'z']},
        'retriever v2': {1: ['a', 'x', 'y', 'z', 'w'], 2: ['b', 'c', 'x', 'y', 'z'], 3: ['x', 'd', 'y', 'z', 'w'], 4: ['e', 'x', 'y', 'z', 'w'], 5: ['f', 'g', 'x', 'y', 'z']}}
def metrics(run, k=5):
    rec, prec, rr, ndcg = [], [], [], []
    for q, rel in gold.items():
        got = run[q][:k]; hits = [g in rel for g in got]
        rec.append(sum(hits) / len(rel)); prec.append(sum(hits) / k)
        rr.append(next((1 / (i + 1) for i, h in enumerate(hits) if h), 0))
        dcg = sum(h / np.log2(i + 2) for i, h in enumerate(hits)); ideal = sum(1 / np.log2(i + 2) for i in range(min(k, len(rel))))
        ndcg.append(dcg / ideal)
    return np.mean(rec), np.mean(prec), np.mean(rr), np.mean(ndcg)
print('             recall@5  precision@5   MRR   nDCG@5')
for name, run in runs.items():
    r, p, m, n = metrics(run)
    print(f'{name:12s} {r:8.0%} {p:12.0%} {m:7.2f} {n:8.2f}')"""),
        md("## 2. Faithfulness: is every claim supported by the context?"),
        ('code', """context = 'The 10-K was filed on 14 February 2026. Revenue grew 8 percent. The company opened 12 branches.'
answers = {'faithful': ['The 10-K was filed on 14 February 2026.', 'Revenue grew 8 percent.'],
           'unfaithful but fluent': ['The 10-K was filed on 21 February 2026.', 'Revenue grew 8 percent.', 'The CEO announced a buyback.']}
import re
def overlap_check(claim, ctx):
    words = set(claim.lower().strip('.').split())
    return len(words & set(ctx.lower().replace('.', '').split())) / len(words) > 0.85
def number_aware_check(claim, ctx):
    nums_ok = all(n in ctx for n in re.findall(r'\\d+', claim))
    return overlap_check(claim, ctx) and nums_ok
for checker in (overlap_check, number_aware_check):
    print(checker.__name__)
    for name, claims in answers.items():
        s = [checker(c, context) for c in claims]
        print(f'   {name:22s} faithfulness = {sum(s)}/{len(s)} = {np.mean(s):.0%}   ' + '  '.join(("✓" if ok else "✗") + ' ' + c[:28] for c, ok in zip(claims, s)))"""),
        md("""Word overlap alone missed the changed date: 6 of 7 words match. Checking that numbers appear in the context caught it. Real tools (such as RAGAS) use an LLM to split answers into claims and check each against the context; these checkers are stand-ins that show the idea and its pitfalls. Track retrieval and generation metrics separately, so you know which stage broke.

## Try it yourself
- Swap the order in v1's results for question 3 so 'd' appears at rank 2. Which metrics move?
- Write a claim that copies words from the context but changes their meaning. Does the checker catch it?"""),
    ])

if '6.9' in which:
    build(OUT + '6-9-latency-and-cost.ipynb', [
        intro('6.9', '6-9-rag-reference-architecture-blueprint', 'A RAG latency and cost budget',
              ['Build a latency waterfall for one request', 'Estimate cost per query and per month',
               'See which components to optimize first'], 10, extra='\n\n**Note:** timings and prices are illustrative; replace them with measurements from your own stack.'),
        ('code', "import numpy as np"),
        md("## 1. Latency waterfall"),
        ('code', """stages = [('auth and guardrail check', 40), ('query rewrite (small model)', 250), ('embed query', 30), ('hybrid search', 60),
          ('rerank top 50', 180), ('build prompt', 10), ('LLM: time to first token', 600), ('LLM: stream 250 tokens', 2500), ('output checks', 80)]
total = 0
for name, ms in stages:
    total += ms
    print(f'{name:28s} {ms:5d} ms  {"█" * (ms // 100)}')
print(f'{"total":28s} {total:5d} ms; the user sees text after {sum(ms for _, ms in stages[:7]):,} ms with streaming')"""),
        md("## 2. Cost per query"),
        ('code', """cost = {'embedding': 30 / 1e6 * 0.02, 'vector search (amortized)': 0.0002, 'rerank': 0.001,
        'LLM input (3,000 tokens)': 3000 * 3 / 1e6, 'LLM output (250 tokens)': 250 * 15 / 1e6, 'query rewrite': 0.0003}
per_q = sum(cost.values())
for k, v in sorted(cost.items(), key=lambda kv: -kv[1]): print(f'{k:28s} ${v:.5f}  {v / per_q:5.1%}')
print(f'per query ${per_q:.4f}; at 50,000 queries a day ≈ ${per_q * 50_000 * 30:,.0f} a month')"""),
        md("""The LLM call dominates both latency and cost; retrieval is cheap. Shorter retrieved context, caching (6.7) and streaming are the big levers.

## Try it yourself
- Cut the retrieved context from 3,000 to 1,500 input tokens. What is the monthly saving?
- Remove the query-rewrite stage. What do you save, and what might you lose?"""),
    ])

if '6.10' in which:
    build(OUT + '6-10-okf-ingestion.ipynb', [
        intro('6.10', '6-10-open-knowledge-format', 'Ingesting an Open Knowledge Format bundle',
              ['Read a small bundle of markdown files with YAML front matter', 'Validate the required fields and follow the links between concepts',
               'Filter by metadata before embedding anything'], 10),
        ('code', "import re, yaml, datetime"),
        md("## 1. A tiny OKF-style bundle\nOne markdown file per concept, with front matter for the queryable fields and ordinary markdown links between files."),
        ('code', """bundle = {
'metrics/net-revenue.md': '''---
type: metric
title: Net revenue
description: Gross revenue minus refunds and chargebacks, monthly.
resource: bq://finance.monthly_revenue
tags: [finance, current]
timestamp: 2026-11-02
---
Defined from [Orders](../tables/orders.md) and [Refunds](../tables/refunds.md).''',
'tables/orders.md': '''---
type: table
title: Orders
description: One row per customer order.
resource: bq://sales.orders
tags: [sales, current]
timestamp: 2026-10-15
---
Joined to [Customers](customers.md) on customer_id.''',
'tables/refunds.md': '''---
type: table
title: Refunds
description: One row per refund issued.
resource: bq://finance.refunds
tags: [finance, deprecated]
timestamp: 2024-03-01
---
Replaced by the refunds view in 2025.''',
'playbooks/chargeback.md': '''---
type: playbook
title: Chargeback handling
tags: [operations, current]
timestamp: 2026-09-20
---
Steps for disputed card payments. Uses [Orders](../tables/orders.md).'''}"""),
        md("## 2. Parse, validate and link"),
        ('code', """REQUIRED = ['type', 'title', 'description', 'resource', 'tags', 'timestamp']
records = {}
for path, text in bundle.items():
    _, fm, body = text.split('---', 2)
    meta = yaml.safe_load(fm)
    missing = [f for f in REQUIRED if f not in meta]
    links = re.findall(r'\\]\\(([^)]+\\.md)\\)', body)
    records[path] = dict(meta=meta, body=body.strip(), links=links)
    print(f'{path:28s} type={meta["type"]:8s} links={len(links)} {"MISSING: " + ", ".join(missing) if missing else "valid"}')"""),
        md("## 3. Filter before you embed"),
        ('code', """keep = [p for p, r in records.items() if 'current' in r['meta'].get('tags', []) and not [f for f in REQUIRED if f not in r['meta']]]
print('ingest:', keep)
print('skipped:', [p for p in records if p not in keep])"""),
        md("""Because every producer writes the same few fields, one pipeline can read any team's bundle, validate it and filter it before anything is embedded. The links give you a lightweight graph (chapter 6.6) for free.

## Try it yourself
- Add a `description` to the playbook. Does it pass now?
- Follow links from Net revenue two steps out. Which files would a question about it need?"""),
    ])

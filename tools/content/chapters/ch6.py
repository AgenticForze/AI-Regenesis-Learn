import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from mkch import write
D = 'rag-full-course.html'
P = WORK + '/new/06-rag-knowledge-systems/'
U = '/docs/rag-knowledge-systems/'
NB = 'notebooks/phase-6/'


def fd(title, nodes, edges, steps, w=800, h=260):
    def node(n):
        i, l, s, x, y, ww, k = n
        sub = f", sub: '{s}'" if s else ''
        return f"    {{id: '{i}', label: '{l}'{sub}, x: {x}, y: {y}, w: {ww}, kind: '{k}'}},"
    def edge(e):
        a, b, *rest = e
        extra = ''.join(rest)
        return f"{{from: '{a}', to: '{b}'{extra}}}"
    def step(s):
        t, txt, ns, es = s
        return "    {title: '%s', text: '%s', nodes: [%s]%s}," % (t, txt, ', '.join(f"'{n}'" for n in ns), (', edges: [' + ', '.join(f"'{e}'" for e in es) + ']') if es else '')
    return (f'<FlowDiagram\n  title="{title}"\n  width={{{w}}}\n  height={{{h}}}\n  nodes={{[\n' + '\n'.join(node(n) for n in nodes) +
            '\n  ]}\n  edges={[\n    ' + ', '.join(edge(e) for e in edges) + ',\n  ]}\n  steps={[\n' + '\n'.join(step(s) for s in steps) + '\n  ]}\n/>')


write(P + '6-1-why-rag-limits-of-parametric-knowledge.mdx', dict(
    ch='6.1', deck=D, n=4, level='Beginner', minutes=15, hands=10,
    summary='Why language models need retrieval: knowledge in the weights is uneven, frozen at training time, untraceable and hard to update, and how retrieval-augmented generation adds a second memory you can update, cite and control.',
    prereqs=[('5.8 Prompt, RAG or fine-tune', '/docs/prompt-engineering/5-8-prompting-vs-fine-tuning-vs-rag-decision-framework'), ('4.6 Hallucination', '/docs/generative-ai-foundations/4-6-hallucination-causes-types-mitigation-strategies-primer')],
    objectives=['Name four limits of knowledge stored in model weights', 'Explain how RAG adds a second, updatable memory', 'Explain why citations matter in regulated work', 'Recognize when a question needs retrieval'],
    minute=['A model\'s weights hold a lot of knowledge, but it is **uneven**, **frozen** at training time, **untraceable** and **hard to update**.',
            '**Retrieval-augmented generation (RAG)** looks up relevant passages from your documents at question time and gives them to the model.',
            'Update the documents and the answers change, the next day, with sources a reviewer can check.'],
    why='Policies, rates, protocols and client facts change constantly, and many are private. A model that answers from memory gives stale or invented answers with no way to check them. RAG is the standard way to ground answers in your own, current documents, and most enterprise LLM applications use it.',
    idea='''### Four limits of parametric knowledge

- **Uneven**: common facts are recalled well; rare ones poorly (chapter 4.6).
- **Frozen**: nothing after the training cut-off is known.
- **Untraceable**: an answer from weights carries no pointer to a source.
- **Hard to update**: retraining is slow and costly, and fine-tuning facts in is unreliable (chapter 5.8).

### A second memory

RAG (Lewis et al., 2020) keeps a **non-parametric memory**: a searchable store of your documents. For each question, a retriever finds the most relevant passages and the model answers from them. Knowledge now lives where you can update it, restrict it per user and cite it.

### Not a cure-all

RAG moves the problem to retrieval: if the right passage is not found, or the model ignores it, answers still fail. The rest of this phase is about doing retrieval well, and measuring it (chapter 6.8).

Step through the two paths.''',
    flow=fd('Answering from memory versus from documents',
            [('q', 'Question', '"current card fee?"', 80, 130, 150, 'data'), ('w', 'Model memory', 'frozen last year', 290, 50, 160, 'model'),
             ('a1', 'Stale answer', '"3%", no source', 520, 50, 160, 'risk'), ('r', 'Retriever', 'search your documents', 290, 210, 170, 'process'),
             ('kb', 'Current documents', 'updated yesterday', 520, 210, 170, 'data'), ('a2', 'Grounded answer', '"2.5%" [card-fees-2026]', 720, 130, 170, 'output')],
            [('q', 'w'), ('w', 'a1'), ('q', 'r'), ('r', 'kb'), ('kb', 'a2')],
            [('One question, two ways', 'A customer asks about a fee that changed in March.', ['q'], []),
             ('From memory', 'The model answers from its weights, frozen before the change. It sounds sure and cites nothing.', ['w', 'a1'], ['q>w', 'w>a1']),
             ('Retrieve first', 'A retriever searches today’s documents for the passages most relevant to the question.', ['r', 'kb'], ['q>r', 'r>kb']),
             ('Answer from sources', 'The model answers from the retrieved passage and cites it. Update the document and the answer changes.', ['a2'], ['kb>a2'])]),
    ex_title='eight questions, two memories',
    example='''The notebook asks eight policy questions of a "model" whose memory was frozen last year, then answers the same questions by retrieving from twelve current policy documents:

| | Right | Stale | No knowledge | Sources cited |
| --- | --- | --- | --- | --- |
| Model memory | 2 | 3 | 3 | 0 |
| Retrieval | **8** | 0 | 0 | **8** |

The stale answers include the old 3% foreign transaction fee (now 2.5%) and an old mortgage rate. The three private policies, such as KYC refresh periods, were never in the model's memory at all. Every retrieved answer names its source document.''',
    nb=NB + '6-1-why-rag.ipynb', nb_min=10, nb_title='Frozen memory versus retrieval',
    nb_text='You will compare answers from frozen memory and from retrieval. Then change a policy document and watch the retrieved answer update immediately.',
    mistakes=[('Answering policy questions from model memory.', 'confident, outdated answers with no source.', 'retrieve from current documents and cite them.'),
              ('Assuming RAG fixes everything.', 'wrong answers when the right passage is not retrieved.', 'measure retrieval quality separately (chapter 6.8).'),
              ('No answer for "not found".', 'the model fills gaps from memory.', 'instruct and test it to say when the documents do not answer.')],
    uc='finance=0 healthcare=0',
    quiz=[('Which is a limit of knowledge stored in model weights?', ['It updates daily', 'It is frozen at training time', 'It always cites sources', 'It is evenly spread'], 1, 'Nothing after the training cut-off is known.'),
          ('What does RAG add?', ['A bigger model', 'A searchable store of documents retrieved at question time', 'More training', 'A faster GPU'], 1, 'It is a second, non-parametric memory.'),
          ('Why do citations matter in regulated work?', ['They look professional', 'A reviewer can check the answer against its source', 'They make answers longer', 'They are required by tokenizers'], 1, 'Traceability is what auditors and clinicians need.'),
          ('How do you update a RAG system\'s knowledge?', ['Retrain the model', 'Update the documents', 'Raise temperature', 'Add examples'], 1, 'The index reflects the current documents.'),
          ('In the worked example, how many answers from memory were stale?', ['0', '2', '3', '8'], 2, 'Three policies had changed since the memory was frozen.')],
    takeaways=['Model memory is uneven, frozen, untraceable and hard to update.', 'RAG retrieves current, citable passages at question time.', 'Retrieval quality now decides answer quality.'],
    next='[6.2 Embeddings and Vector Search](./6-2-embeddings-vector-search-foundations.mdx).',
    deeper='parametric knowledge research, the original RAG paper and the four limits in detail'))

write(P + '6-2-embeddings-vector-search-foundations.mdx', dict(
    ch='6.2', deck=D, n=28, level='Intermediate', minutes=15, hands=15,
    summary='How semantic search works: embeddings place similar text close together, similarity measures compare them, and approximate nearest-neighbor indexes such as IVF and HNSW trade a little recall for a lot of speed.',
    prereqs=[('6.1 Why RAG', U + '6-1-why-rag-limits-of-parametric-knowledge'), ('3.2 Contextual embeddings', '/docs/nlp-llm-foundations/3-2-word2vec-to-contextual-embeddings-bert-era-shift')],
    objectives=['Explain how embeddings enable semantic search', 'Choose a similarity measure', 'Explain how approximate indexes speed up search', 'Tune the recall–speed trade-off'],
    minute=['An **embedding model** turns each passage and each question into a vector; similar meanings land close together.',
            'Search means finding the **nearest vectors**. Comparing against every vector is exact but slow at scale.',
            '**Approximate nearest-neighbor** (ANN) indexes such as IVF and HNSW check only a small part of the data, trading a little recall for large speed-ups.'],
    why='Keyword search misses paraphrases: "contest a purchase" never matches "card disputes". Embeddings fix that, and ANN indexes make it fast enough for millions of passages. Every tuning choice here directly sets how often the right passage is found.',
    idea='''### Embeddings for search

Embedding models for retrieval are contextual encoders (chapter 3.2) trained so that a question and the passage that answers it end up close. Embed every passage once; embed each question at query time.

### Measuring closeness

**Cosine similarity** compares direction (chapter 3.1). **Dot product** also rewards length, which can favor long or boilerplate passages unless vectors are normalized. Use what your embedding model was trained with.

### Exact versus approximate

Exact search compares the question with every vector: fine for thousands, slow for millions. ANN indexes avoid most comparisons:

- **IVF** clusters vectors into cells and searches only the cells nearest the question.
- **HNSW** builds a layered graph of neighbors and walks it towards the question.
- **Product quantization** compresses vectors to save memory (chapter 6.3).

Each has knobs (cells probed, graph width) that trade **recall** for **speed**. Measure recall against exact search on your data.

Step through an IVF search.''',
    flow=fd('An approximate search with IVF',
            [('q', 'Question vector', None, 80, 130, 140, 'data'), ('c', 'Cell centers', 'compare with 256', 270, 130, 160, 'process'),
             ('p', 'Probe nearest cells', 'nprobe = 4', 470, 60, 170, 'decision'), ('s', 'Score candidates', 'about 300 vectors', 470, 200, 170, 'process'),
             ('top', 'Top 10', 'most of the true ones', 690, 130, 150, 'output')],
            [('q', 'c'), ('c', 'p'), ('p', 's'), ('s', 'top')],
            [('Embed the question', 'The question becomes a vector using the same model as the passages.', ['q'], []),
             ('Find the nearest cells', 'Compare with each cell center instead of every vector. Cells were built once by clustering.', ['c'], ['q>c']),
             ('Probe a few cells', 'Only vectors in the closest few cells are candidates. More cells: higher recall, slower.', ['p', 's'], ['c>p', 'p>s']),
             ('Return the best', 'Score the candidates exactly and return the top 10. Check recall against exact search.', ['top'], ['s>top'])]),
    ex_title='20,000 vectors, exact versus IVF',
    example='''The notebook searches 20,000 clustered 128-dimensional vectors with 200 queries. Exact search compares every query with all 20,000 vectors (about 0.4 ms per query on a laptop). An IVF index with 256 cells:

| Cells probed | Recall@10 | Vectors compared |
| --- | --- | --- |
| 1 | 87.1% | 86 |
| 4 | **100%** | 307 |
| 16 | 100% | 1,230 |
| 64 | 100% | 4,964 |

Probing 4 cells finds all true neighbors while comparing about 1.5% of the data. Real data is less tidy, so the same setting may give lower recall: always measure.''',
    nb=NB + '6-2-vector-search.ipynb', nb_min=15, nb_title='Embeddings, exact search and approximate search',
    nb_text='You will build exact and IVF search and measure recall against speed. Then make the data less clustered and watch recall at the same setting drop.',
    mistakes=[('Keyword search only.', 'paraphrased questions find nothing.', 'add embeddings, or use hybrid search (chapter 6.4).'),
              ('Unnormalized dot product.', 'long boilerplate passages outrank relevant ones.', 'normalize vectors or use the measure the model expects.'),
              ('Default index settings.', 'silently missed passages at scale.', 'measure recall against exact search on your data.')],
    uc='finance=0 healthcare=0',
    quiz=[('What does an embedding model do for search?', ['Counts words', 'Maps text to vectors so similar meanings are close', 'Stores documents', 'Generates answers'], 1, 'Closeness in vector space stands for similarity in meaning.'),
          ('Why use approximate nearest-neighbor search?', ['It is more accurate', 'Comparing with every vector is too slow at scale', 'It needs no vectors', 'It is required by law'], 1, 'ANN checks a small fraction of vectors.'),
          ('How does IVF speed up search?', ['It skips the question', 'It searches only the cells nearest the question', 'It deletes vectors', 'It uses keywords'], 1, 'Clusters limit the candidates.'),
          ('What happens as you probe more cells?', ['Recall falls', 'Recall rises and search slows', 'Nothing', 'Memory shrinks'], 1, 'More candidates, more comparisons.'),
          ('In the worked example, what recall did 4 cells give?', ['87.1%', '50%', '100%', '10%'], 2, 'All true top-10 neighbors were found while comparing about 1.5% of vectors.')],
    takeaways=['Embeddings let search match meaning, not just words.', 'Use the similarity measure your model expects.', 'ANN indexes trade recall for speed; measure recall on your data.'],
    next='[6.3 Vector Databases Compared](./6-3-vector-databases-compared.mdx).',
    deeper='embedding training, similarity measures, HNSW, IVF and quantization'))

write(P + '6-3-vector-databases-compared.mdx', dict(
    ch='6.3', deck=D, n=37, level='Intermediate', minutes=15, hands=15,
    summary='What a vector database adds around an index: updates, metadata filtering, multi-tenancy, hybrid search and operations; how to size memory, when compression costs recall, and how to choose between libraries, extensions and managed services.',
    prereqs=[('6.2 Vector search', U + '6-2-embeddings-vector-search-foundations')],
    objectives=['Describe what a vector database adds to an index', 'Estimate memory for a collection', 'Explain pre-filtering versus post-filtering', 'Choose a deployment option for your constraints'],
    minute=['A **vector database** wraps an ANN index with updates, metadata filters, access control, backups and scaling.',
            'Memory grows with vectors × dimensions × precision. **Compression** saves memory and costs some recall.',
            'Choose by constraints: data residency, tenant isolation, scale and what your team can run, not by benchmark headlines.'],
    why='A bank serving several clients must never let one client\'s documents appear in another\'s results. A hospital may need everything on premises. These constraints, more than raw speed, decide which vector store you can use and how to configure it.',
    idea='''### More than an index

An index answers "nearest vectors". A database also handles inserts and deletes without full rebuilds, **metadata filters** (client, date, document type), **hybrid search** (keywords plus vectors), access control, replication and monitoring.

### Sizing

Raw size is vectors × dimensions × bytes per number. 10 million 1,024-dimensional float32 vectors take about 41 GB before index overhead. Lower precision (float16, int8) or **product quantization** shrinks this a lot; re-scoring the top candidates with full vectors recovers most of the lost recall.

### Filtering

**Post-filtering** searches first and then drops results the user may not see. For a small tenant, almost nothing may survive. **Pre-filtering** (or filtered search) applies the filter inside the search. When isolation is a hard rule, separate indexes per tenant are safest.

### Choosing

- **Library** (FAISS and similar): fast, in your process, you build the rest.
- **Extension** to a database you already run (such as pgvector): one system, familiar operations.
- **Dedicated or managed vector database**: features and scale, with data-residency and vendor questions.

Step through a filtered query.''',
    flow=fd('A filtered query in a vector database',
            [('u', 'User', 'client A analyst', 80, 130, 140, 'data'), ('auth', 'Access check', 'which tenant?', 260, 130, 140, 'decision'),
             ('f', 'Filter in search', 'tenant = A', 450, 60, 160, 'process'), ('idx', 'ANN index', 'compressed vectors', 450, 200, 160, 'model'),
             ('rs', 'Re-score top 50', 'full vectors', 660, 130, 150, 'process')],
            [('u', 'auth'), ('auth', 'f'), ('f', 'idx'), ('idx', 'rs')],
            [('Identify the user', 'Every query carries who is asking and which tenant they belong to.', ['u', 'auth'], ['u>auth']),
             ('Filter inside the search', 'The tenant filter is applied during the search, not after it, so results are not lost.', ['f'], ['auth>f']),
             ('Search the compressed index', 'Compressed vectors keep memory low; the index returns a wide candidate list.', ['idx'], ['f>idx']),
             ('Re-score and return', 'Full-precision vectors re-rank the top candidates to recover most of the recall lost to compression.', ['rs'], ['idx>rs'])]),
    ex_title='memory, compression and a small tenant',
    example='''**Memory** for 10 million 1,024-dimensional vectors: float32 41.0 GB, float16 20.5 GB, int8 10.2 GB, product quantization at 64 bytes **0.6 GB**.

**Compression cost.** On 5,000 test vectors, 8-byte product-quantization codes (32× smaller) give **32%** recall@10. Re-scoring the top 50 with full vectors brings it back to **84%**.

**Filtering.** Client A owns 2% of 100,000 documents:

| Approach | Results for client A |
| --- | --- |
| Search top 100, then filter | **3** |
| Filter inside the search | 10 |''',
    nb=NB + '6-3-vector-db-sizing.ipynb', nb_min=15, nb_title='Sizing and filtering in a vector database',
    nb_text='You will size a collection, compress it and test filtering. Then make client A smaller and watch post-filtering fail.',
    mistakes=[('Post-filtering for tenants.', 'small clients get few or no results.', 'filter inside the search or separate indexes.'),
              ('Heavy compression without re-scoring.', 'recall quietly drops.', 're-score top candidates with full vectors and measure.'),
              ('Choosing by benchmark.', 'a store you cannot deploy where the data must live.', 'start from residency, isolation and team skills.')],
    uc='finance=0 healthcare=1',
    quiz=[('What does a vector database add beyond an index?', ['Nothing', 'Updates, filters, access control and operations', 'A language model', 'Tokenization'], 1, 'The index is one component of the database.'),
          ('About how large are 10 million 1,024-dimension float32 vectors?', ['4 GB', '41 GB', '410 GB', '0.4 GB'], 1, '10M × 1,024 × 4 bytes.'),
          ('Why can post-filtering fail small tenants?', ['It is too slow', 'Few of the fixed top results belong to them', 'It uses keywords', 'It is encrypted'], 1, 'Filtering after the search leaves little behind.'),
          ('How do you recover recall lost to compression?', ['Use bigger GPUs', 'Re-score top candidates with full vectors', 'Lower the dimension', 'Use post-filtering'], 1, 'Re-scoring fixes most ordering errors.'),
          ('In the worked example, how many client A results did post-filtering return?', ['10', '3', '0', '100'], 1, 'Only 3 of the top 100 belonged to client A.')],
    takeaways=['A vector database adds updates, filters, security and operations.', 'Size memory early; compress and re-score.', 'Filter inside the search and choose by your constraints.'],
    next='[6.4 RAG Architecture Deep Dive](./6-4-rag-architecture-deep-dive.mdx).',
    deeper='index types, quantization, filtering strategies and product comparisons'))

write(P + '6-4-rag-architecture-deep-dive.mdx', dict(
    ch='6.4', deck=D, n=11, level='Intermediate', minutes=15, hands=15,
    summary='The full RAG pipeline: ingestion and parsing, chunking that keeps facts with their conditions, keyword, dense and hybrid retrieval, reranking, and grounded generation with citations.',
    prereqs=[('6.3 Vector databases', U + '6-3-vector-databases-compared')],
    objectives=['Describe each stage of a RAG pipeline', 'Choose a chunking strategy that keeps facts intact', 'Explain keyword, dense and hybrid retrieval', 'Design prompts that ground answers and cite sources'],
    minute=['**Ingestion** turns files into clean text with structure and metadata. **Chunking** splits it into retrievable pieces.',
            '**Retrieval** finds candidates with keywords, vectors or both (**hybrid**); **reranking** orders them more carefully.',
            '**Generation** answers only from the retrieved passages and **cites** them.'],
    why='Most RAG failures happen before the model ever sees a passage: a scanned table read badly, a fee split from its condition, an exact clause number that vector search missed. Getting the pipeline right matters more than the choice of model.',
    idea='''### Ingestion

Parse PDFs, scans, HTML and spreadsheets into text that keeps headings, tables and page numbers. Attach metadata: source, date, owner, access rights. A single OCR failure can silently remove a document from every future answer.

### Chunking

Chunks should be small enough to be specific and large enough to be complete. Splitting by fixed word counts can separate a fee from the condition it depends on. **Structure-aware** chunking (by section, paragraph or table) keeps related facts together; small overlaps help.

### Retrieval

- **Keyword** (BM25) excels at exact terms: clause numbers, product codes, names.
- **Dense** (embeddings) catches paraphrases.
- **Hybrid** runs both and fuses the rankings, for example with **reciprocal rank fusion**.

### Reranking and generation

A **reranker** (a cross-encoder or small LLM) re-scores the top candidates with the question. The prompt then tells the model to answer only from the passages, cite them and say when they do not contain the answer.

Step through the pipeline.''',
    flow=fd('The RAG pipeline end to end',
            [('doc', 'Documents', 'PDF, scans, HTML', 70, 70, 140, 'data'), ('ing', 'Ingest', 'parse + metadata', 230, 70, 140, 'process'),
             ('ch', 'Chunk', 'by section', 390, 70, 120, 'process'), ('ix', 'Index', 'keyword + vector', 550, 70, 150, 'model'),
             ('q', 'Question', None, 70, 210, 120, 'data'), ('hy', 'Hybrid retrieve', 'fuse rankings', 290, 210, 160, 'process'),
             ('rr', 'Rerank', 'top 50 → 5', 490, 210, 130, 'process'), ('gen', 'Grounded answer', 'with citations', 690, 210, 160, 'output')],
            [('doc', 'ing'), ('ing', 'ch'), ('ch', 'ix'), ('q', 'hy'), ('ix', 'hy', ", dashed: true"), ('hy', 'rr'), ('rr', 'gen')],
            [('Ingest documents', 'Parse files into clean text that keeps structure, and attach source, date and access metadata.', ['doc', 'ing'], ['doc>ing']),
             ('Chunk and index', 'Split by structure so facts stay with their conditions; index both keywords and vectors.', ['ch', 'ix'], ['ing>ch', 'ch>ix']),
             ('Retrieve both ways', 'Keyword search catches exact terms; dense search catches paraphrases; fuse the two rankings.', ['q', 'hy'], ['q>hy', 'ix>hy']),
             ('Rerank', 'A slower, better model re-scores the top candidates against the question.', ['rr'], ['hy>rr']),
             ('Answer with sources', 'The model answers only from the passages, cites them, and says when they do not answer.', ['gen'], ['rr>gen'])]),
    ex_title='a bad split, and three retrievers',
    example='''**Chunking.** A loan policy split into fixed 12-word chunks separates "a fee of 2 percent applies" from "within the first 24 months". Section-aware chunking keeps each section whole, so the fee always travels with its condition.

**Retrieval.** On 16 short policy documents, with 4 exact-term questions (such as "KYC refresh period") and 6 paraphrases that share no words with the answer (such as "How do I contest a purchase?"):

| Retriever | Exact-term hit@3 | Paraphrase hit@3 |
| --- | --- | --- |
| Keyword (BM25) | 100% | 67% |
| Dense | 100% | **100%** |
| Hybrid (RRF) | 100% | 83% |

Keywords miss paraphrases. On this tiny corpus dense alone does best; on real corpora full of codes, IDs and names, dense models also miss exact terms, which is why hybrid is the safer default.''',
    nb=NB + '6-4-hybrid-retrieval.ipynb', nb_min=15, nb_title='Chunking, keyword, dense and hybrid retrieval',
    nb_text='You will compare chunking strategies and three retrievers. Then remove the synonym knowledge from the dense retriever and watch paraphrase recall fall.',
    mistakes=[('Fixed-size chunks across sections.', 'facts separated from their conditions.', 'chunk by structure; keep tables and their headers together.'),
              ('Dense-only retrieval.', 'clause numbers and product codes missed.', 'use hybrid search.'),
              ('No ingestion checks.', 'documents silently missing from the index.', 'validate parse output and count chunks per source.')],
    uc='finance=0 healthcare=0',
    quiz=[('Why does chunking strategy matter?', ['It changes the model', 'Bad splits separate facts from their conditions', 'It sets the price', 'It removes metadata'], 1, 'Retrieved chunks must be complete enough to answer correctly.'),
          ('What is keyword (BM25) search best at?', ['Paraphrases', 'Exact terms such as codes and names', 'Images', 'Translation'], 1, 'Exact matches score highly.'),
          ('What does hybrid search do?', ['Uses two LLMs', 'Combines keyword and dense rankings', 'Removes reranking', 'Skips chunking'], 1, 'Fusion keeps the strengths of both.'),
          ('What should the generation prompt require?', ['Longer answers', 'Answers only from the passages, with citations', 'Higher temperature', 'No sources'], 1, 'Grounding and citations make answers checkable.'),
          ('In the worked example, what did keyword search score on paraphrases?', ['100%', '83%', '67%', '0%'], 2, 'Paraphrases share few words with the documents.')],
    takeaways=['Most RAG failures start in ingestion and chunking.', 'Hybrid retrieval plus reranking is a strong default.', 'Ground answers in passages and cite them.'],
    next='[6.5 Advanced RAG Patterns](./6-5-advanced-rag-patterns.mdx).',
    deeper='parsing, chunking strategies, fusion, rerankers and grounded prompting'))

write(P + '6-5-advanced-rag-patterns.mdx', dict(
    ch='6.5', deck=D, n=77, level='Advanced', minutes=15, hands=15,
    summary='Patterns that go beyond one search: query rewriting and multi-query fusion, reranking, corrective and self-reflective RAG, hierarchical summaries, GraphRAG and agentic retrieval, and when each is worth its cost.',
    prereqs=[('6.4 RAG architecture', U + '6-4-rag-architecture-deep-dive')],
    objectives=['Explain query rewriting and multi-query fusion', 'Explain why reranking needs good candidates', 'Describe corrective and agentic retrieval', 'Choose patterns by the failure you are fixing'],
    minute=['Basic RAG searches once with the user\'s exact words. **Query rewriting** and **multi-query** search better versions of the question.',
            '**Reranking** fixes ordering, but only among candidates that were retrieved. **Corrective** RAG checks retrieval quality before answering.',
            'Hierarchical summaries, **GraphRAG** and **agentic** retrieval handle broad or multi-step questions, at higher cost.'],
    why='Real questions are vague, multi-part or span many documents. A single similarity search fails on them in predictable ways. Each advanced pattern fixes one failure; adding them all just adds latency and cost.',
    idea='''### Better queries

- **Rewriting**: an LLM turns "what about the thing from last week's memo?" into a precise search query.
- **Multi-query**: search several phrasings and fuse the results.
- **HyDE**: draft a hypothetical answer and search for passages like it.

### Better ranking

Retrieve wide (say 50 candidates), then **rerank** with a stronger model. Reranking cannot recover a passage that was never retrieved, so first-stage recall still matters.

### Checking before answering

- **Corrective RAG (CRAG)**: grade the retrieved passages; if they look weak, search again, search elsewhere or decline.
- **Self-RAG**: the model decides when to retrieve and critiques whether its answer is supported.

### Bigger questions

- **RAPTOR**: build a tree of summaries so broad questions can use higher-level overviews.
- **GraphRAG**: extract entities and relationships into a graph for multi-hop and corpus-wide questions (chapter 6.6).
- **Agentic RAG**: an agent plans several searches and tool calls (Phases 8–12).

Step through a corrective pipeline.''',
    flow=fd('Rewrite, retrieve wide, rerank, check',
            [('q', 'Vague question', None, 80, 130, 140, 'data'), ('rw', 'Rewrite', '3 phrasings', 250, 130, 130, 'process'),
             ('rt', 'Retrieve and fuse', 'top 50', 420, 130, 150, 'process'), ('rr', 'Rerank', 'top 5', 600, 60, 120, 'model'),
             ('ck', 'Confident?', None, 600, 200, 120, 'decision'), ('a', 'Answer', 'with sources', 770, 60, 110, 'output'), ('h', 'Search more or escalate', None, 770, 200, 140, 'risk')],
            [('q', 'rw'), ('rw', 'rt'), ('rt', 'rr'), ('rr', 'ck'), ('ck', 'a', ", label: 'yes'"), ('ck', 'h', ", label: 'no'")],
            [('A vague question', 'Users rarely phrase questions the way documents are written.', ['q'], []),
             ('Rewrite into several searches', 'An LLM produces precise phrasings; each is searched.', ['rw'], ['q>rw']),
             ('Retrieve wide and fuse', 'Combine the result lists so a passage found by any phrasing can surface.', ['rt'], ['rw>rt']),
             ('Rerank the candidates', 'A stronger model orders the top 50. It cannot add passages that were not retrieved.', ['rr'], ['rt>rr']),
             ('Check before answering', 'If the best passage looks weak, search again or escalate instead of answering from poor context.', ['ck', 'a', 'h'], ['rr>ck', 'ck>a', 'ck>h'])]),
    ex_title='fusion, reranking and a confidence gate',
    example='''The notebook simulates 1,000 queries over 5,000 documents with a noisy first-stage retriever:

| Stage | Hit@5 | MRR |
| --- | --- | --- |
| One query | 10% | 0.09 |
| 4 phrasings fused | 57% | 0.49 |
| Rerank top 50 | **80%** | **0.77** |

Reranking reached 80% because the right document was in the top 50 for 80% of queries: the other 20% were lost before reranking began.

A confidence gate on the reranker score trades coverage for accuracy:

| Threshold | Questions answered | Correct when answering |
| --- | --- | --- |
| None | 100% | 75% |
| 2.0 | 92% | 81% |
| 3.0 | 68% | **97%** |''',
    nb=NB + '6-5-advanced-rag.ipynb', nb_min=15, nb_title='Query rewriting, reranking and corrective retrieval',
    nb_text='You will fuse multiple queries, rerank and add a confidence gate. Then rerank only the top 10 and see what you lose.',
    mistakes=[('Reranking a narrow list.', 'the right passage never gets a chance.', 'retrieve wide (50–100) before reranking.'),
              ('Every pattern at once.', 'slow, costly answers with no measured gain.', 'add a pattern only for a failure you have measured.'),
              ('Answering from weak context.', 'confident answers built on the wrong passages.', 'add a corrective check and a path to decline or escalate.')],
    uc='finance=0 healthcare=1',
    quiz=[('What does multi-query retrieval do?', ['Uses several models', 'Searches several phrasings and fuses results', 'Skips retrieval', 'Shortens answers'], 1, 'Different phrasings find different passages.'),
          ('What can reranking not fix?', ['Ordering', 'A relevant passage that was never retrieved', 'Ties', 'Scores'], 1, 'It only reorders candidates.'),
          ('What does corrective RAG add?', ['More GPUs', 'A check on retrieval quality before answering', 'Longer prompts', 'Watermarks'], 1, 'Weak context triggers another search or a refusal.'),
          ('When is GraphRAG useful?', ['Simple lookups', 'Multi-hop and corpus-wide questions', 'Spell checking', 'Caching'], 1, 'Relationships matter more than single passages.'),
          ('In the worked example, why did reranking top out at 80%?', ['The reranker was weak', 'The right document was in the top 50 for only 80% of queries', 'Fusion failed', 'The gate was on'], 1, 'First-stage recall caps what reranking can do.')],
    takeaways=['Fix the failure you measured: vague queries, ordering, weak context or multi-hop.', 'Rerank a wide candidate list.', 'Check retrieval quality before answering.'],
    next='[6.6 Knowledge Graphs and LLMs](./6-6-knowledge-graphs-and-llms.mdx).',
    deeper='rewriting, HyDE, CRAG, Self-RAG, RAPTOR, GraphRAG and agentic RAG'))

write(P + '6-6-knowledge-graphs-and-llms.mdx', dict(
    ch='6.6', deck=D, n=81, level='Advanced', minutes=15, hands=15,
    summary='How knowledge graphs complement retrieval: entities and relationships as explicit structure, multi-hop questions answered by traversal with an auditable path, entity resolution, and using LLMs to build and query graphs.',
    prereqs=[('6.5 Advanced RAG', U + '6-5-advanced-rag-patterns')],
    objectives=['Describe entities, relationships and properties', 'Explain why multi-hop questions defeat similarity search', 'Explain entity resolution', 'Describe how LLMs build and query graphs'],
    minute=['A **knowledge graph** stores **entities** (companies, drugs, devices) and the **relationships** between them.',
            'Multi-hop questions ("is this client linked to a sanctioned entity?") need chains of facts spread across documents. **Traversal** follows them; similarity search usually does not.',
            'LLMs help **build** graphs (extracting entities and relations) and **query** them (writing graph queries), with checks.'],
    why='Ownership chains, drug interactions and network dependencies are relationships, not paragraphs. Regulators expect you to show the chain of evidence, not just a similar-looking document. Graphs make those chains explicit and auditable.',
    idea='''### Entities and relationships

Each fact is a triple: (Harbor Freight, owned by, Blue Cove Holdings). **Property graphs** also attach attributes to nodes and edges: dates, ownership percentages, sources.

### Multi-hop questions

"Is Harbor Freight linked to a sanctioned entity?" needs four facts from four documents. None of them mentions both Harbor Freight and sanctions, so similarity search retrieves the wrong passages. A graph query walks the chain and returns the **path** as evidence.

### Entity resolution

The same company appears as "Blue Cove Holdings", "Blue Cove Hldgs" and a registration number. Merging these correctly is essential: a missed merge hides a link; a wrong merge invents one.

### LLMs and graphs

LLMs can extract triples from text, propose likely links for review, and translate questions into graph queries (such as Cypher). Each step needs validation: extracted facts carry sources, proposed links are marked as unconfirmed, and generated queries are checked before they run.

Step through a multi-hop check.''',
    flow=fd('A multi-hop sanctions check',
            [('c', 'Harbor Freight', 'client', 80, 130, 140, 'data'), ('b', 'Blue Cove', 'owner', 250, 130, 120, 'model'),
             ('m', 'Meridian Trust', 'owner', 410, 130, 130, 'model'), ('o', 'Orion Capital', 'controller', 580, 130, 130, 'model'),
             ('s', 'Sanctions list', 'match', 750, 130, 130, 'risk')],
            [('c', 'b', ", label: 'owned by'"), ('b', 'm', ", label: 'owned by'"), ('m', 'o', ", label: 'controlled by'"), ('o', 's', ", label: 'listed'")],
            [('Start from the client', 'The question names one entity: the client being onboarded.', ['c'], []),
             ('Follow ownership', 'Each hop comes from a different document. The graph stores them as connected edges.', ['b', 'm'], ['c>b', 'b>m']),
             ('Reach the controller', 'The third hop reaches the entity that controls the chain.', ['o'], ['m>o']),
             ('Find the match and the path', 'The controller is sanctioned. The full path is returned as evidence for the analyst.', ['s'], ['o>s'])], h=230),
    ex_title='four hops that search cannot see',
    example='''The notebook stores eight ownership facts from eight one-line documents and asks whether four clients are linked to a sanctioned entity:

| Client | Graph traversal | Top-2 chunk retrieval |
| --- | --- | --- |
| Harbor Freight Ltd | **Linked**: Harbor Freight → Blue Cove → Meridian Trust → Orion Capital | Missed |
| Atlas Shipping | **Linked**: Atlas Shipping → Orion Capital | Missed |
| Lakeside Foods | No link | n/a |
| Nova Retail | No link | n/a |

Chunk retrieval found the documents that mention the client by name, but not the sanctions record several hops away. The graph returned both links with their full paths.''',
    nb=NB + '6-6-knowledge-graph.ipynb', nb_min=15, nb_title='Multi-hop questions: chunks versus a graph',
    nb_text='You will build an ownership graph and compare traversal with chunk retrieval. Then add one new fact and watch a client become linked.',
    mistakes=[('Similarity search for relationship questions.', 'missed multi-hop links.', 'store relationships in a graph and traverse them.'),
              ('Skipping entity resolution.', 'duplicates hide links or invent them.', 'resolve entities with identifiers and review uncertain merges.'),
              ('Treating LLM-proposed links as facts.', 'unconfirmed links drive decisions.', 'mark them as proposals with sources and confidence.')],
    uc='finance=2 healthcare=0',
    quiz=[('What does a knowledge graph store?', ['Only text', 'Entities and the relationships between them', 'Embeddings only', 'Prompts'], 1, 'Facts become connected triples.'),
          ('Why do multi-hop questions defeat similarity search?', ['They are too short', 'The needed facts are spread across documents that do not mention the question\'s terms together', 'They use numbers', 'They need images'], 1, 'No single passage looks similar to the question.'),
          ('What is entity resolution?', ['Deleting entities', 'Recognizing that different names refer to the same entity', 'Raising resolution', 'Tokenizing names'], 1, 'Correct merges are essential for correct links.'),
          ('How should LLM-generated graph queries be used?', ['Run them blindly', 'Validate them before running', 'Never use them', 'Only for images'], 1, 'Generated queries can be wrong or unsafe.'),
          ('In the worked example, what did chunk retrieval find for Harbor Freight?', ['The full link', 'It missed the link', 'Two links', 'An error'], 1, 'The sanctions record was four hops away.')],
    takeaways=['Graphs make relationships explicit and traversable.', 'Traversal answers multi-hop questions with an auditable path.', 'Resolve entities carefully and validate LLM-built links.'],
    next='[6.7 Caching Infrastructure](./6-7-caching-infrastructure-for-genai-and-agents.mdx).',
    deeper='graph models, query languages, link prediction and LLM integration'))

write(P + '6-7-caching-infrastructure-for-genai-and-agents.mdx', dict(
    ch='6.7', deck=D, n=106, level='Intermediate', minutes=15, hands=15,
    summary='Three layers of caching for LLM and RAG systems: provider prompt (prefix) caching, exact-match response caching and semantic caching, how to tune a semantic cache\'s threshold, and what must never be cached.',
    prereqs=[('6.4 RAG architecture', U + '6-4-rag-architecture-deep-dive'), ('5.7 App architecture', '/docs/prompt-engineering/5-7-architecture-patterns-for-your-first-llm-app')],
    objectives=['Describe prompt, exact and semantic caching', 'Tune a semantic cache threshold', 'Decide what must never be cached', 'Invalidate caches when sources change'],
    minute=['**Prompt (prefix) caching**: the provider reuses work on a long, unchanging prompt start, cutting cost and latency.',
            '**Exact caching** returns a stored answer for an identical request. **Semantic caching** matches similar questions, with a risk of **wrong hits**.',
            'Never share user-specific answers; tie cached answers to document versions and expire them when sources change.'],
    why='Many requests repeat: the same long policy prompt, the same common questions. Caching can cut cost and latency dramatically. A badly tuned semantic cache, though, confidently gives one customer the answer to a different question, which is worse than no cache.',
    idea='''### Prompt (prefix) caching

When many requests share a long beginning (system prompt, policy text, tool definitions), providers can cache the processed prefix. You pay much less for those tokens and the first token arrives sooner. Put stable content first and variable content last.

### Exact caching

Hash the full request (prompt version, model, settings, retrieved context and question) and store the answer. Safe and simple, but only identical requests hit.

### Semantic caching

Embed the question and reuse an answer if a stored question is similar enough. Paraphrases hit, but so can **near misses**: "Saturday hours" versus "Sunday hours". The **threshold** sets the trade-off between hit rate and wrong hits; tune it on real traffic.

### What not to cache

Answers that depend on who is asking (balances, limits, records) must never be shared across users. Answers built from documents must be invalidated when those documents change.

Step through a request with three cache layers.''',
    flow=fd('Three cache layers on one request',
            [('q', 'Request', None, 70, 130, 110, 'data'), ('ex', 'Exact cache', 'identical?', 240, 60, 140, 'decision'),
             ('se', 'Semantic cache', 'similar enough?', 240, 200, 150, 'decision'), ('rag', 'Full pipeline', 'retrieve + generate', 460, 130, 160, 'process'),
             ('pc', 'Prefix cache', 'stable prompt start', 660, 60, 160, 'model'), ('out', 'Answer', 'store with versions', 660, 200, 160, 'output')],
            [('q', 'ex'), ('ex', 'se', ", label: 'miss'"), ('se', 'rag', ", label: 'miss'"), ('rag', 'pc', ", dashed: true"), ('rag', 'out')],
            [('A request arrives', 'It carries the question plus prompt version, model and user.', ['q'], []),
             ('Exact cache first', 'An identical request returns the stored answer at almost no cost.', ['ex'], ['q>ex']),
             ('Then semantic cache', 'A similar enough question may reuse an answer. The threshold decides; user-specific answers are excluded.', ['se'], ['ex>se']),
             ('Run the pipeline', 'On a miss, retrieve and generate. The provider’s prefix cache saves the cost of the long stable prompt.', ['rag', 'pc'], ['se>rag', 'rag>pc']),
             ('Store with versions', 'Save the answer with the document versions it used, so updates can invalidate it.', ['out'], ['rag>out'])]),
    ex_title='hits versus wrong hits',
    example='''The notebook caches six banking questions, then sends six paraphrases (should hit) and six near misses (should not), using simple TF-IDF vectors:

| Threshold | Paraphrases served from cache | Near misses wrongly served |
| --- | --- | --- |
| 0.3 | 67% | 100% |
| 0.5 | 50% | 67% |
| 0.6 | 17% | 50% |
| 0.7 | 0% | **33%** |

With these crude vectors, no threshold separates the two groups: at every setting, the cache serves wrong answers. Better embedding models separate them much more cleanly, but never perfectly. Measure wrong-hit rates on your own traffic before turning a semantic cache on, and start with exact and prefix caching, which are safe.''',
    nb=NB + '6-7-semantic-cache.ipynb', nb_min=15, nb_title='Tuning a semantic cache',
    nb_text='You will sweep the threshold and count hits and wrong hits. Then add your own near misses and find a setting that keeps wrong hits at zero.',
    mistakes=[('Semantic cache with a loose threshold.', 'customers get answers to different questions.', 'tune on real paraphrases and near misses; start strict.'),
              ('Caching user-specific answers.', 'one customer sees another\'s information.', 'scope caches per user or exclude personal answers.'),
              ('No invalidation.', 'answers outlive the policies they quote.', 'store document versions and expire on update.')],
    uc='finance=1 healthcare=1',
    quiz=[('What does prompt (prefix) caching save?', ['Output tokens', 'Repeated processing of a long, stable prompt start', 'Embeddings', 'Storage'], 1, 'Providers reuse the processed prefix.'),
          ('What is a semantic cache\'s main risk?', ['It is slow', 'Serving the answer to a similar but different question', 'It never hits', 'It needs GPUs'], 1, 'Near misses look similar to the cached question.'),
          ('What sets the hit-rate versus wrong-hit trade-off?', ['Model size', 'The similarity threshold', 'Temperature', 'Chunk size'], 1, 'Lower thresholds hit more and err more.'),
          ('Which answers must never be shared across users?', ['General policy answers', 'User-specific answers such as balances', 'Branch hours', 'Public FAQs'], 1, 'They depend on who is asking.'),
          ('In the worked example, what share of near misses were wrongly served at threshold 0.7?', ['0%', '33%', '67%', '100%'], 1, 'Even a strict threshold let one in three through with crude vectors.')],
    takeaways=['Use prefix and exact caching first; they are safe.', 'Tune semantic caches on real paraphrases and near misses.', 'Never share personal answers; invalidate on document change.'],
    next='[6.8 Evaluating RAG Systems](./6-8-evaluating-rag-systems.mdx).',
    deeper='prompt caching, KV reuse, semantic caches, invalidation and agent caching'))

write(P + '6-8-evaluating-rag-systems.mdx', dict(
    ch='6.8', deck=D, n=94, level='Intermediate', minutes=15, hands=15,
    summary='How to measure a RAG system: retrieval metrics (recall, precision, MRR, nDCG), generation metrics (faithfulness, answer relevance, context precision and recall), frameworks such as RAGAS, and building evaluation sets that catch regressions.',
    prereqs=[('6.4 RAG architecture', U + '6-4-rag-architecture-deep-dive'), ('5.6 Prompt evaluation', '/docs/prompt-engineering/5-6-prompt-optimization-evaluation-versioning-ab-testing')],
    objectives=['Compute recall@k, precision@k, MRR and nDCG', 'Explain faithfulness and answer relevance', 'Evaluate retrieval and generation separately', 'Build an evaluation set that catches regressions'],
    minute=['Evaluate **retrieval** and **generation** separately, so you know which stage broke.',
            'Retrieval: **recall@k** (did we find it?), **precision@k**, **MRR** and **nDCG** (how high did it rank?).',
            'Generation: **faithfulness** (is every claim supported by the context?) and **answer relevance**. Frameworks such as RAGAS automate these with LLM judges.'],
    why='A reranker swap, a new chunking rule or a model upgrade can quietly break a RAG system that "feels fine". A fluent answer can misquote a filing date that the retrieved context got right. Without stage-by-stage metrics, these failures reach customers first.',
    idea='''### Retrieval metrics

For each test question, you know which passages are relevant:

- **Recall@k**: share of relevant passages in the top k.
- **Precision@k**: share of the top k that are relevant.
- **MRR**: 1 / rank of the first relevant passage, averaged.
- **nDCG**: rewards relevant passages ranked higher, with a discount for lower ranks.

### Generation metrics

- **Faithfulness**: split the answer into claims; what share are supported by the retrieved context?
- **Answer relevance**: does it address the question?
- **Context precision / recall**: was the retrieved context relevant and sufficient?

RAGAS and similar tools compute these with LLM judges, which need the debiasing and spot-checking from chapter 5.6.

### Evaluation sets

Combine real user questions, expert-written hard cases and synthetic questions generated from your documents. Include questions the documents cannot answer. Refresh the set as usage changes, and run it on every change.

Step through an evaluation run.''',
    flow=fd('Evaluating each stage separately',
            [('set', 'Evaluation set', 'questions + gold passages', 90, 130, 180, 'data'), ('ret', 'Retriever', None, 300, 60, 130, 'process'),
             ('rm', 'Retrieval metrics', 'recall, MRR, nDCG', 500, 60, 170, 'decision'), ('gen', 'Generator', None, 300, 200, 130, 'model'),
             ('gm', 'Generation metrics', 'faithfulness, relevance', 500, 200, 180, 'decision'), ('gate', 'Release gate', 'no regressions', 720, 130, 150, 'output')],
            [('set', 'ret'), ('ret', 'rm'), ('ret', 'gen', ", dashed: true"), ('gen', 'gm'), ('rm', 'gate'), ('gm', 'gate')],
            [('Start from an evaluation set', 'Questions with known relevant passages and reference answers, including unanswerable ones.', ['set'], []),
             ('Score retrieval', 'Did the right passages come back, and how high? Recall, MRR and nDCG answer that.', ['ret', 'rm'], ['set>ret', 'ret>rm']),
             ('Score generation', 'Given the retrieved context, are the answer’s claims supported, and does it answer the question?', ['gen', 'gm'], ['ret>gen', 'gen>gm']),
             ('Gate the release', 'Block changes that lower either set of metrics. You know which stage to fix.', ['gate'], ['rm>gate', 'gm>gate'])]),
    ex_title='two retrievers and two answers',
    example='''Five test questions, two retriever versions:

| | Recall@5 | Precision@5 | MRR | nDCG@5 |
| --- | --- | --- | --- | --- |
| Retriever v1 | 80% | 24% | 0.60 | 0.63 |
| Retriever v2 | **100%** | 28% | **0.90** | **0.93** |

v2 finds every relevant passage and ranks it higher.

Faithfulness on a filing context ("The 10-K was filed on 14 February 2026. Revenue grew 8 percent."): a fluent answer says it was filed on **21** February and adds a buyback that is not in the context. A simple word-overlap checker scores it 2 of 3 supported: it missed the changed date because 6 of 7 words match. A number-aware check scores it **1 of 3**. LLM-based checkers do better still, and need spot-checking too.''',
    nb=NB + '6-8-rag-evaluation.ipynb', nb_min=15, nb_title='Retrieval metrics and faithfulness',
    nb_text='You will compute retrieval metrics and score answers for faithfulness. Then write a claim that reuses the context\'s words but changes their meaning.',
    mistakes=[('One end-to-end score.', 'a regression you cannot locate.', 'score retrieval and generation separately.'),
              ('A stale evaluation set.', 'metrics look stable while real questions change.', 'refresh with recent real questions on a schedule.'),
              ('Trusting automated faithfulness blindly.', 'changed numbers or dates slip through.', 'spot-check judges and add number-aware checks.')],
    uc='finance=1 healthcare=2',
    quiz=[('What does recall@k measure?', ['Speed', 'The share of relevant passages found in the top k', 'Answer length', 'Cost'], 1, 'Did retrieval find what it should have?'),
          ('What does MRR reward?', ['Long answers', 'Ranking the first relevant passage high', 'Many passages', 'Low cost'], 1, 'It averages 1 / rank of the first hit.'),
          ('What is faithfulness?', ['Speed of generation', 'The share of answer claims supported by the retrieved context', 'User satisfaction', 'Recall'], 1, 'Unsupported claims lower faithfulness.'),
          ('Why evaluate retrieval and generation separately?', ['It is cheaper', 'To know which stage caused a failure', 'It is required by RAGAS', 'It avoids judges'], 1, 'Fixes differ by stage.'),
          ('In the worked example, why did the word-overlap checker miss the wrong date?', ['It ignores dates', 'Six of seven words still matched', 'The context was empty', 'It used an LLM'], 1, 'High overlap hid the changed number.')],
    takeaways=['Measure retrieval and generation separately.', 'Faithfulness checks claims against context; watch numbers and dates.', 'Keep a fresh evaluation set and gate every change on it.'],
    next='[6.9 RAG Reference Architecture](./6-9-rag-reference-architecture-blueprint.mdx).',
    deeper='metric definitions, RAGAS, LLM judges and evaluation-set design'))

write(P + '6-9-rag-reference-architecture-blueprint.mdx', dict(
    ch='6.9', deck=D, n=104, level='Advanced', minutes=15, hands=10,
    summary='A production RAG blueprint: ingestion and indexing pipelines, the online query path, evaluation-gated releases, observability, security and governance, with latency and cost budgets for each stage.',
    prereqs=[('6.8 Evaluating RAG', U + '6-8-evaluating-rag-systems')],
    objectives=['Describe the offline and online paths of a production RAG system', 'Build a latency and cost budget', 'Explain evaluation-gated releases and drift monitoring', 'Place security and access controls'],
    minute=['A production RAG system has an **offline** path (ingest, chunk, embed, index) and an **online** path (guard, retrieve, rerank, generate, check).',
            'Budget **latency** and **cost** per stage; the LLM call usually dominates both.',
            'Gate releases on **evaluation**, monitor **drift**, and enforce **access control** at retrieval time.'],
    why='A demo that answers one happy-path question is not a system. Production needs answers within a latency budget, at a known cost, with access rules enforced and changes that cannot silently degrade quality. This blueprint ties the phase together.',
    idea='''### Offline path

Connectors pull documents; ingestion parses and attaches metadata (owner, date, access rights); chunking and embedding run as versioned jobs; the index is rebuilt or updated incrementally. Every artifact carries a version so answers can be traced to the exact index they used.

### Online path

Authenticate and screen the request, optionally rewrite the query, run hybrid retrieval **with the user's access filter**, rerank, build the prompt, generate with streaming, and check the output before it is shown. Log every step (chapter 5.7).

### Releases and monitoring

Any change (chunking, embedding model, reranker, prompt, model) runs the evaluation set first and ships only without regressions. In production, monitor retrieval scores, refusal rates, user feedback and drift in the questions asked.

### Security and governance

Enforce document permissions at retrieval time, not in the prompt. Redact sensitive data at ingestion where required. Keep data-residency rules for every provider in the path.

Step through the two paths.''',
    flow=fd('Production RAG: offline and online paths',
            [('src', 'Sources', 'versioned', 70, 60, 120, 'data'), ('ing', 'Ingest + chunk', 'metadata, access', 230, 60, 150, 'process'),
             ('emb', 'Embed + index', 'versioned', 410, 60, 140, 'model'), ('ev', 'Eval gate', 'no regressions', 600, 60, 130, 'decision'),
             ('u', 'User query', None, 70, 210, 120, 'data'), ('ret', 'Retrieve + rerank', 'with access filter', 260, 210, 170, 'process'),
             ('gen', 'Generate + check', 'stream, validate', 470, 210, 160, 'model'), ('obs', 'Monitor', 'traces, drift', 680, 210, 130, 'output')],
            [('src', 'ing'), ('ing', 'emb'), ('emb', 'ev'), ('u', 'ret'), ('ev', 'ret', ", dashed: true, label: 'released index'"), ('ret', 'gen'), ('gen', 'obs')],
            [('Offline: prepare knowledge', 'Ingest sources with metadata and access rights, chunk, embed and index, all versioned.', ['src', 'ing', 'emb'], ['src>ing', 'ing>emb']),
             ('Gate every change', 'A new index, model or prompt runs the evaluation set and ships only without regressions.', ['ev'], ['emb>ev']),
             ('Online: retrieve with permissions', 'The query is screened, then retrieval applies the user’s access filter before ranking.', ['u', 'ret'], ['u>ret', 'ev>ret']),
             ('Generate and check', 'The answer streams with citations; output checks run before display.', ['gen'], ['ret>gen']),
             ('Monitor', 'Latency, cost, retrieval scores, refusals and question drift are tracked per version.', ['obs'], ['gen>obs'])]),
    ex_title='a latency and cost budget',
    example='''The notebook builds an illustrative budget for one request:

| Stage | Time |
| --- | --- |
| Guardrail check | 40 ms |
| Query rewrite | 250 ms |
| Embed + hybrid search | 90 ms |
| Rerank top 50 | 180 ms |
| LLM time to first token | 600 ms |
| Stream 250 tokens | 2,500 ms |
| Output checks | 80 ms |

Total: about **3.8 seconds**, but with streaming the user sees text after about **1.2 seconds**.

Cost per query is about **$0.014**, and the LLM's input and output tokens make up **89%** of it. At 50,000 queries a day that is about **$21,000 a month**. Shorter retrieved context and caching (chapter 6.7) are the biggest levers; retrieval itself is cheap.''',
    nb=NB + '6-9-latency-and-cost.ipynb', nb_min=10, nb_title='A RAG latency and cost budget',
    nb_text='You will build a latency waterfall and a cost model. Then halve the retrieved context and see the monthly saving.',
    mistakes=[('Access control in the prompt.', 'users see passages they should not.', 'filter by permissions at retrieval time.'),
              ('Unversioned indexes.', 'nobody can say which documents an answer used.', 'version every index and log it per request.'),
              ('Changes without an eval gate.', 'silent quality drops after an embedding or chunking change.', 'run the evaluation set before every release.')],
    uc='finance=0 healthcare=0',
    quiz=[('What happens on the offline path?', ['Answering users', 'Ingesting, chunking, embedding and indexing documents', 'Billing', 'Streaming'], 1, 'It prepares knowledge before any question arrives.'),
          ('Where should document permissions be enforced?', ['In the prompt', 'At retrieval time', 'After generation only', 'Nowhere'], 1, 'Unpermitted passages should never reach the model.'),
          ('What usually dominates RAG cost per query?', ['Vector search', 'The LLM\'s input and output tokens', 'Embedding the query', 'Logging'], 1, 'Retrieval is cheap; generation is not.'),
          ('What is an evaluation gate?', ['A firewall', 'Running the evaluation set before a change ships', 'A login page', 'A cache'], 1, 'It blocks regressions.'),
          ('In the worked example, when did the user first see text?', ['3.8 s', 'About 1.2 s', '0.1 s', '10 s'], 1, 'Streaming shows tokens after the first one arrives.')],
    takeaways=['Separate, version and monitor the offline and online paths.', 'Budget latency and cost per stage; the LLM dominates.', 'Enforce permissions at retrieval and gate every change.'],
    next='[6.10 Open Knowledge Format](./6-10-open-knowledge-format.mdx).',
    deeper='component choices, scaling, CI/CD, drift monitoring and governance'))

write(P + '6-10-open-knowledge-format.mdx', dict(
    ch='6.10', deck=D, n=11, level='Intermediate', minutes=15, hands=10,
    summary='The Open Knowledge Format: organizational knowledge as a directory of markdown files with YAML front matter and links, why a shared format removes custom connectors, how to validate and filter a bundle before ingestion, and what OKF leaves out.',
    prereqs=[('6.9 Reference architecture', U + '6-9-rag-reference-architecture-blueprint'), ('6.6 Knowledge graphs', U + '6-6-knowledge-graphs-and-llms')],
    objectives=['Describe what an OKF bundle contains', 'Explain why a shared format simplifies ingestion', 'Validate and filter a bundle before embedding', 'Recognize what OKF does not cover'],
    minute=['**OKF** (Google Cloud, 2026) represents knowledge as a **directory of markdown files** with **YAML front matter**: one file per concept.',
            'A few fields are agreed (type, title, description, resource, tags, timestamp); files **link** to each other with ordinary markdown links.',
            'Any pipeline that reads OKF can ingest any organization\'s bundle without a custom connector, and validate and filter it first.'],
    why='Knowledge is scattered across catalogs, wikis, shared drives and code. Every RAG or agent project ends up writing new connectors for each source. A shared, simple export format lets one ingestion pipeline read them all and makes metadata filtering consistent.',
    idea='''### What a bundle looks like

Each concept (a table, metric, dataset, playbook, runbook or API) is one markdown file. Front matter holds the queryable fields; the body holds the explanation; links point to related concepts. The bundle opens in any editor, renders on GitHub and ships as a plain archive.

### Why it helps ingestion

Because every producer writes the same fields, one pipeline can parse any bundle, check required fields, follow links and filter by tags or timestamps **before** anything is chunked and embedded (chapter 6.4). The links form a lightweight graph (chapter 6.6).

### What it leaves out

OKF is a format, not a system. It does not define access control, how often to refresh, how to resolve conflicting definitions, or how to embed. Those remain your pipeline's job.

Step through ingesting a bundle.''',
    flow=fd('From an OKF bundle to an index',
            [('b', 'OKF bundle', 'markdown + YAML', 80, 130, 150, 'data'), ('p', 'Parse', 'front matter + links', 270, 130, 150, 'process'),
             ('v', 'Validate', 'required fields?', 460, 60, 140, 'decision'), ('f', 'Filter', 'current, permitted', 460, 200, 140, 'decision'),
             ('i', 'Chunk + embed', 'with metadata', 680, 130, 150, 'output')],
            [('b', 'p'), ('p', 'v'), ('v', 'f'), ('f', 'i')],
            [('Read the bundle', 'A directory of markdown files, one per concept, from any producer.', ['b'], []),
             ('Parse fields and links', 'Front matter gives type, title, description, resource, tags and timestamp; links give relationships.', ['p'], ['b>p']),
             ('Validate', 'Reject or flag files missing required fields before they pollute the index.', ['v'], ['p>v']),
             ('Filter', 'Keep only current, permitted concepts; skip deprecated ones.', ['f'], ['v>f']),
             ('Chunk and embed', 'Index the survivors with their metadata, so retrieval can filter on it later.', ['i'], ['f>i'])]),
    ex_title='four files, two ingested',
    example='''The notebook parses a small bundle:

| File | Type | Links | Check | Ingested? |
| --- | --- | --- | --- | --- |
| metrics/net-revenue.md | metric | 2 | valid | ✓ |
| tables/orders.md | table | 1 | valid | ✓ |
| tables/refunds.md | table | 0 | valid, tagged deprecated | ✗ filtered |
| playbooks/chargeback.md | playbook | 1 | missing description, resource | ✗ invalid |

Only the two current, complete concepts are embedded. The links from Net revenue to Orders and Refunds tell a retriever which files a question about net revenue may also need.''',
    nb=NB + '6-10-okf-ingestion.ipynb', nb_min=10, nb_title='Ingesting an Open Knowledge Format bundle',
    nb_text='You will parse, validate and filter a bundle. Then fix the playbook\'s front matter and follow links two steps out.',
    mistakes=[('Ingesting without validation.', 'incomplete or deprecated concepts in answers.', 'check required fields and tags first.'),
              ('Assuming OKF handles access.', 'restricted knowledge exposed.', 'apply permissions in your pipeline.'),
              ('Ignoring links.', 'related concepts missing from answers.', 'use links to expand retrieval or build a graph.')],
    uc='finance=2 healthcare=2',
    quiz=[('What is an OKF bundle?', ['A database', 'A directory of markdown files with YAML front matter', 'A vector index', 'A model'], 1, 'One file per concept, plain text.'),
          ('Why does a shared format simplify ingestion?', ['It is encrypted', 'One pipeline can read any producer\'s bundle without a custom connector', 'It removes chunking', 'It replaces embeddings'], 1, 'Agreed fields make parsing uniform.'),
          ('What do links between OKF files provide?', ['Styling', 'Relationships, like a lightweight graph', 'Passwords', 'Embeddings'], 1, 'They connect related concepts.'),
          ('Which is not covered by OKF?', ['Front matter fields', 'Access control', 'Markdown bodies', 'Links'], 1, 'Permissions remain the pipeline\'s job.'),
          ('In the worked example, why was the refunds table not ingested?', ['It had no links', 'It was tagged deprecated', 'It was too long', 'It was a playbook'], 1, 'The filter kept only current concepts.')],
    takeaways=['OKF is a simple, shared export format for knowledge.', 'Validate and filter bundles before embedding.', 'Permissions, refresh and conflicts stay your job.'],
    next='[6.11 Interactive Course: RAG from Zero to Production](./6-11-interactive-course-rag-zero-to-production.mdx).',
    deeper='the specification, conventions, comparisons with wikis and catalogs'))

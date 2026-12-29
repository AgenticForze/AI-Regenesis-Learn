import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys, json
from mkch import write, fd
js = lambda s: json.dumps(s, ensure_ascii=False)
D = 'phase-13-build-your-own-llm-slm.html'
P = ROOT + '/docs/13-build-your-own-llm-and-slm/'
NB = 'notebooks/phase-13/'
U = '/docs/build-your-own-llm-and-slm/'
L = {'2.5': ('2.5 Transformer architecture', '/docs/deep-learning-foundations/2-5-transformer-architecture'),
     '2.8': ('2.8 Hardware and compute', '/docs/deep-learning-foundations/2-8-hardware-for-ai-gpus-tpus-compute-economics'),
     '3.5': ('3.5 Tokenizers deep dive', '/docs/nlp-llm-foundations/3-5-tokenizers-deep-dive-bpe-wordpiece-sentencepiece'),
     '3.6': ('3.6 Scaling laws', '/docs/nlp-llm-foundations/3-6-scaling-laws-emergent-abilities'),
     '3.7': ('3.7 Model landscape', '/docs/nlp-llm-foundations/3-7-2026-model-landscape-open-vs-closed-size-classes-choosing-a-base-model'),
     '4.3': ('4.3 Decoding strategies', '/docs/generative-ai-foundations/4-3-how-llms-generate-text-decoding-strategies'),
     '7.1': ('7.1 Fine-tune vs prompt vs RAG', '/docs/finetuning-alignment/7-1-fine-tune-vs-prompt-vs-rag-decision-framework'),
     '7.3': ('7.3 Alignment techniques', '/docs/finetuning-alignment/7-3-alignment-techniques-deep-dive'),
     '7.5': ('7.5 Compression', '/docs/finetuning-alignment/7-5-model-compression-distillation-quantization-pruning'),
     '7.6': ('7.6 Evaluating fine-tuned models', '/docs/finetuning-alignment/7-6-evaluating-benchmarking-fine-tuned-models'),
     '18.1': ('18.1 Evals', '/docs/capstones-and-contributing/18-1-evals-measuring-ai-systems-you-can-trust')}
F = {}  # chapter -> filename stem


def fm(title, label, pos, ch, pre, tags):
    return (f'title: {js(title)}\nsidebar_label: {js(label)}\nsidebar_position: {pos}\nphase: 13\nchapter: "{ch}"\n'
            f'prerequisites: {js(pre)}\ntags: {js(tags)}\n')


def ct(cols, rows, caption):
    r = ',\n'.join('    {aspect: %s, values: [%s]%s}' % (js(a), ', '.join(js(v) for v in vals), ', decisive: true' if dec else '') for a, vals, dec in rows)
    return '<ComparisonTable\n  columns={[%s]}\n  rows={[\n%s,\n  ]}\n  caption=%s\n/>' % (', '.join(js(c) for c in cols), r, js(caption))


STEMS = {
 '13.1': '13-1-why-build-your-own-model-build-vs-buy-vs-fine-tune', '13.2': '13-2-pretraining-data-pipelines',
 '13.3': '13-3-tokenizer-design-and-training-for-a-new-model', '13.4': '13-4-model-architecture-design-choices-dense-vs-moe',
 '13.5': '13-5-distributed-training-infrastructure', '13.6': '13-6-the-pretraining-run-curriculum-hyperparameters-compute-budgeting',
 '13.7': '13-7-synthetic-data-generation-and-data-distillation', '13.8': '13-8-post-training-your-base-model-sft-rlhf-dpo-recap-and-model-cards',
 '13.9': '13-9-evaluating-a-newly-trained-base-model', '13.10': '13-10-inference-optimization-and-speculative-decoding',
 '13.11': '13-11-small-language-models-slms-what-why-and-when', '13.12': '13-12-building-slms-distillation-pruning-edge-deployment',
 '13.13': '13-13-llm-vs-slm-comparison-table', '13.14': '13-14-case-study-blueprint-standing-up-a-small-domain-specific-model-end-to-end'}
TITLES = {'13.1': 'Why Build Your Own Model? Build vs Buy vs Fine-Tune', '13.2': 'Pretraining Data Pipelines', '13.3': 'Tokenizer Design & Training for a New Model',
 '13.4': 'Architecture Choices: Dense vs Mixture-of-Experts', '13.5': 'Distributed Training Infrastructure', '13.6': 'The Pretraining Run: Compute, Hyperparameters & Curriculum',
 '13.7': 'Synthetic Data Generation & Data Distillation', '13.8': 'Post-Training Your Base Model: SFT, DPO & Model Cards', '13.9': 'Evaluating a Newly Trained Base Model',
 '13.10': 'Inference Optimization & Speculative Decoding', '13.11': 'Small Language Models: What, Why and When', '13.12': 'Building SLMs: Distillation, Pruning & Edge Deployment',
 '13.13': 'LLM vs SLM: Comparison Table', '13.14': 'Case Study: A Small Domain Model, End to End'}
ORDER = list(STEMS)


def nxt(ch):
    i = ORDER.index(ch)
    if i + 1 < len(ORDER):
        c = ORDER[i + 1]; return f'[{c} {TITLES[c]}](./{STEMS[c]}.mdx).'
    return '[Phase 14: Hyperscaler AI Platforms](../14-hyperscaler-platforms/index.md), or revisit [18.0 Foundation to Production Ready](../18-capstones-and-contributing/18-0-foundations-to-production-the-complete-journey.mdx).'


def W(ch, short, tags, pre, **c):
    n = 4 + 5 * (int(ch.split('.')[1]) - 1)
    c.update(fm=fm(TITLES[ch], f'{ch} {short}', int(ch.split('.')[1]), ch, [p for p in pre], tags), ch=ch, deck=D, n=n,
             prereqs=[L[p] if p in L else (f'{p} {TITLES[p].split(":")[0]}', U + STEMS[p]) for p in pre], next=nxt(ch))
    write(P + STEMS[ch] + '.mdx', c)


W('13.1', 'Build vs Buy vs Fine-Tune', ['build-vs-buy', 'pretraining', 'strategy', 'slm'], ['7.1', '3.7'],
  level='Advanced', minutes=12, hands=15,
  summary='When training your own language model is worth it, and when buying an API or adapting an open model is better: the deciding questions, a three-year cost comparison, and the ladder from prompting to pretraining.',
  objectives=['Name the conditions that justify pretraining a model', 'Compare three-year costs of API, fine-tuned open model and pretraining', 'Pick the lowest rung that meets your requirements', 'Explain what this phase covers and who it is for'],
  minute=['Most teams should **buy** (an API) or **adapt** (fine-tune or distill an open model). **Building** a model from scratch is the exception.',
          'Build only when several conditions hold at once: data that cannot leave, a large unique corpus, a capability open models lack, extreme volume or edge needs, and a team to maintain it.',
          'This phase is the advanced track for those cases, and the background everyone needs to judge vendor claims about model training.'],
  why="Banks and health systems hear pitches for “our own model” constantly. Pretraining costs millions and years of upkeep; picking it for the wrong reasons is one of the most expensive mistakes in AI strategy. Knowing the real criteria lets you say yes when it pays and no when a fine-tuned open model would do.",
  idea='''### The ladder, extended

| Rung | What you change | Typical cost | Covered in |
| --- | --- | --- | --- |
| Prompt + RAG | Nothing in the model | Lowest | Phases 5–6 |
| Fine-tune (PEFT) | A small set of weights | Thousands | Phase 7 |
| Continual pretraining | All weights, on domain text | Tens to hundreds of thousands | 7.4 |
| Distill a small model | A new small model, taught by a large one | Tens of thousands upward | 13.7, 13.12 |
| **Pretrain from scratch** | Everything, including the tokenizer | Millions | **13.2–13.9** |

### Five questions that decide it

1. Can the data never leave your environment, even to a private endpoint?
2. Do you have a large, unique corpus (tens of billions of tokens or more)?
3. Do open models still fail after fine-tuning and RAG?
4. Do you need a very small model for edge devices or extreme volume?
5. Will you staff a team to maintain the model for years?

Four or five “yes” answers make pretraining worth studying. Two or three usually point to fine-tuning or distilling an open model.

Step through the decision.''',
  flow=fd('Build, buy or adapt?',
          [('q', 'Use case', 'requirements', 90, 130, 140, 'data'), ('b', 'Buy: API', 'fastest start', 300, 40, 160, 'output'),
           ('a', 'Adapt open model', 'fine-tune · distill', 300, 130, 190, 'process'), ('p', 'Pretrain', 'own model', 300, 220, 150, 'risk'),
           ('g', 'Evidence gate', 'evals + 3-year cost', 600, 130, 200, 'decision')],
          [('q', 'b', ", label: '0–1 yes'"), ('q', 'a', ", label: '2–3'"), ('q', 'p', ", label: '4–5'"), ('b', 'g'), ('a', 'g'), ('p', 'g')],
          [('Start from requirements', 'Answer the five deciding questions honestly.', ['q'], []),
           ('Three routes', 'Few yes answers: buy. Some: adapt an open model. Most: consider pretraining.', ['b', 'a', 'p'], ['q>b', 'q>a', 'q>p']),
           ('Prove it', 'Whichever route, decide on evals and a three-year cost, not on ambition.', ['g'], ['b>g', 'a>g', 'p>g'])]),
  ex_title='three options over three years',
  example='''The notebook compares illustrative three-year costs (1,500 tokens per request).

| Requests per day | API (frontier) | Fine-tuned open 8B, self-hosted | Pretrained 1B SLM |
| --- | --- | --- | --- |
| 10,000 | **0.07m** | 0.43m | 2.17m |
| 100,000 | 0.66m | **0.43m** | 2.17m |
| 1,000,000 | 6.57m | **0.56m** | 2.17m |

The API wins at low volume; a self-hosted fine-tuned model wins from about a hundred thousand requests a day. Pretraining never wins on cost here: its case rests on control, privacy or a capability open models lack.''',
  nb=NB + '13-1-build-vs-buy-calculator.ipynb', nb_min=15, nb_title='Build, buy or fine-tune?',
  nb_text='You will answer the five deciding questions for a use case and compare three-year costs. Then change the API price and see where the crossover moves.',
  mistakes=[('“We need our own model” as a goal.', 'a multi-million project with no measurable advantage.', 'state the capability gap and test cheaper rungs first.'),
            ('Counting only training cost.', 'budgets blown by serving, refreshes and staff.', 'model three years of total cost.'),
            ('Comparing against last year’s open models.', 'building what is already available.', 're-check current open models before deciding.')],
  uc=dict(finance=[('A sovereign model for a regulated bank', 'A bank’s regulator required that customer data never leave its data centers, and open models struggled with its multilingual transaction narratives.', 'After fine-tuning failed to close the gap, the bank continued pretraining an open 8B model on its own corpus rather than training from scratch, keeping the open tokenizer.', 'Continual pretraining still needs a large, clean, licensed corpus and a team to refresh the model.')],
          healthcare=[('Small clinical coding model at the edge', 'A hospital network needed real-time coding suggestions inside a device with no network access.', 'It distilled a 1B model from a larger open model fine-tuned on de-identified notes, rather than pretraining.', 'Distilled models inherit the teacher’s errors; evaluation must include clinicians.')]),
  comparison=ct(['Buy (API)', 'Adapt (fine-tune or distill)', 'Pretrain'], [
      ('Time to first result', ['Days', 'Weeks', 'Months to a year'], True),
      ('Upfront cost', ['None', 'Low to medium', 'Very high'], True),
      ('Control and privacy', ['Contracted', 'High', 'Total'], False),
      ('Ongoing burden', ['Vendor changes', 'Re-tune on new bases', 'Data, training, safety, serving'], False)],
      'Climb only as far as the evidence requires.'),
  quiz=[('What is usually the best first option for a new LLM use case?', ['Pretraining', 'An API or adapting an open model', 'Building a GPU cluster', 'Writing a tokenizer'], 1, 'Pretraining is the exception.'),
        ('Which is NOT one of the five deciding questions?', ['Data cannot leave', 'Large unique corpus', 'The CEO wants our own model', 'Team to maintain it'], 2, 'Ambition is not a requirement.'),
        ('In the notebook, which option was cheapest at 1,000,000 requests a day?', ['API', 'Fine-tuned open 8B', 'Pretrained 1B', 'All equal'], 1, '0.56m vs 6.57m and 2.17m.'),
        ('What does continual pretraining change?', ['Only the prompt', 'All weights, on domain text', 'Only the tokenizer', 'Nothing'], 1, 'Covered in 7.4.'),
        ('Why does pretraining’s case rarely rest on cost?', ['It is always cheapest', 'Its advantages are control, privacy or capability', 'It needs no data', 'APIs are free'], 1, 'It is expensive.')],
  takeaways=['Buy, adapt, then build.', 'Five questions decide it.', 'Judge on evals and three-year cost.'],
  deeper='what “building” includes, hidden costs, and how to read vendor claims',
  deeper_md='''### What “building” really includes

A data pipeline with licensing and provenance (13.2), a tokenizer (13.3), architecture and training infrastructure (13.4–13.6), post-training and safety (13.8), base-model evaluation (13.9) and an inference stack (13.10). Each is a team-sized effort.

### Hidden costs

Failed and repeated runs; data licensing and legal review; safety red-teaming; serving capacity; refreshing the model as knowledge ages; and opportunity cost while open models keep improving.

### Reading vendor claims

Ask: trained from scratch or continued from an open base? On how many tokens of what data, under which licences? Evaluated on which held-out, decontaminated benchmarks, against which open baselines? Who maintains it, and how often is it refreshed?

### Who should read this phase

ML platform teams, model-risk validators who need to challenge training claims, and architects deciding between rungs. Everyone else can skim 13.1, 13.11 and 13.13.'''),

W('13.2', 'Pretraining Data Pipelines', ['pretraining', 'data', 'deduplication', 'data-quality', 'pii'], ['13.1', '3.5'],
  level='Advanced', minutes=15, hands=15,
  summary='How raw text becomes pretraining data: collection and licensing, extraction, deduplication (exact and MinHash), quality filtering, personal-data scrubbing, mixing and provenance, with today’s open datasets as reference points.',
  objectives=['List the stages of a pretraining data pipeline', 'Remove exact and near duplicates with hashing and MinHash', 'Apply quality filters and scrub personal data', 'Record provenance and licences for every source'],
  minute=['Data quality decides model quality more than almost anything else; most of a pretraining team’s effort is the **data pipeline**.',
          'The stages: **collect** (with licences), **extract**, **deduplicate**, **filter** for quality, **scrub** personal data, **mix** sources, and record **provenance**.',
          'Open datasets show the scale: FineWeb has 15 trillion tokens; DCLM’s pool has 240 trillion before filtering.'],
  why="For a bank or hospital, training data is also a legal and privacy question: licences, customer data and patient data must be handled under clear rules. A pipeline with provenance lets you answer a regulator’s or court’s question about what the model learned from.",
  idea='''### The stages

| Stage | What it does | Typical tools or methods |
| --- | --- | --- |
| **Collect** | Gather sources and record licences | Web crawls, licensed corpora, internal documents |
| **Extract** | Turn HTML and PDFs into clean text | Text extractors, layout-aware PDF parsers |
| **Deduplicate** | Remove exact and near copies | Hashing; MinHash with locality-sensitive hashing |
| **Filter** | Keep useful, well-formed text | Heuristic rules; model-based quality classifiers |
| **Scrub** | Remove or mask personal data and secrets | Pattern matching, named-entity detection |
| **Mix** | Balance domains, languages, code, math | Sampling weights per source |
| **Provenance** | Record where every shard came from | Source, licence, date, filters applied |

### Why deduplication matters

Duplicated text wastes compute and encourages memorization, which can leak training data. Near-duplicate detection with MinHash estimates word-shingle overlap cheaply enough for billions of documents.

Step through a pipeline.''',
  flow=fd('A pretraining data pipeline',
          [('c', 'Collect', 'with licences', 80, 130, 130, 'data'), ('d', 'Dedupe', 'exact + MinHash', 240, 130, 150, 'process'),
           ('f', 'Filter', 'quality rules', 400, 130, 140, 'process'), ('s', 'Scrub', 'PII, secrets', 550, 130, 130, 'risk'),
           ('m', 'Mix + record', 'weights, provenance', 710, 130, 160, 'output')],
          [('c', 'd'), ('d', 'f'), ('f', 's'), ('s', 'm')],
          [('Collect', 'Gather text and record each source’s licence and date.', ['c'], []),
           ('Deduplicate', 'Hash for exact copies; MinHash for near copies.', ['d'], ['c>d']),
           ('Filter and scrub', 'Drop junk; mask emails, phone numbers and names.', ['f', 's'], ['d>f', 'f>s']),
           ('Mix and record', 'Weight sources and keep provenance for every shard.', ['m'], ['s>m'])]),
  ex_title='eleven documents through the pipeline',
  example='''| Stage | Removed | Left |
| --- | --- | --- |
| Raw | — | 11 |
| Exact dedupe | 2 copies | 9 |
| MinHash near-dedupe | 1 (“…stated annual rate”) | 8 |
| Quality filters | spam, a navigation bar, “ok” | 5 |
| PII scrub | — | 5, one now reads “Contact `<NAME>` at `<EMAIL>` or `<PHONE>`” |

Only **45%** of documents survived, which is typical: large pipelines often discard most of what they crawl.''',
  nb=NB + '13-2-pretraining-data-pipeline.ipynb', nb_min=15, nb_title='A miniature pretraining data pipeline',
  nb_text='You will dedupe with hashes and MinHash, filter junk, scrub personal data and count what each stage removed. Then add a language filter and provenance.',
  mistakes=[('No licence records.', 'legal exposure you cannot assess.', 'record source and licence per document.'),
            ('Skipping near-duplicate removal.', 'memorized and leaked text.', 'MinHash dedupe at document and paragraph level.'),
            ('Scrubbing only emails.', 'names, account numbers and IDs remain.', 'combine patterns, entity detection and review.')],
  uc=dict(finance=[('Internal documents into a training corpus', 'A bank wanted to continue pretraining on decades of internal policies and reports.', 'The pipeline extracted text from PDFs, deduplicated versions of the same policy, removed customer identifiers and tagged each shard with owner and classification.', 'Restricted documents must be excluded by classification, not by hope.')],
          healthcare=[('De-identified notes for a clinical model', 'A health system wanted a domain corpus from clinical notes.', 'Notes passed through certified de-identification, deduplication of templated text and a review sample before use.', 'Templated notes are highly duplicated; without dedupe the model memorizes boilerplate and rare identifiers.')]),
  comparison=ct(['Heuristic filters', 'Model-based quality filters', 'Human review'], [
      ('Scale', ['Billions of documents', 'Billions, with GPU cost', 'Samples only'], False),
      ('Catches', ['Spam, boilerplate, short or repetitive text', 'Low educational or informational value', 'Subtle problems, policy issues'], True),
      ('Risk', ['Removes unusual but good text', 'Encodes the classifier’s biases', 'Slow, inconsistent'], False)],
      'Production pipelines layer all three.'),
  quiz=[('Why remove near duplicates?', ['They look bad', 'They waste compute and encourage memorization', 'They slow tokenization', 'They are illegal'], 1, 'Memorization can leak data.'),
        ('What does MinHash estimate?', ['File size', 'Overlap between sets of word shingles', 'Spelling errors', 'Licence type'], 1, 'Jaccard similarity.'),
        ('How many tokens is FineWeb?', ['1.5 billion', '15 trillion', '240 trillion', '2.6 trillion'], 1, 'From 96 Common Crawl snapshots.'),
        ('In the notebook, what share of documents survived?', ['100%', '82%', '45%', '10%'], 2, '5 of 11.'),
        ('What must be recorded for every shard?', ['Nothing', 'Source, licence, date and filters', 'Only the size', 'Only the language'], 1, 'Provenance.')],
  takeaways=['Data decides quality.', 'Dedupe, filter, scrub, mix, record.', 'Licences and provenance from day one.'],
  deeper='reference datasets, model-based filtering, mixing, legal risk and contamination',
  deeper_md='''### Reference datasets

FineWeb is a 15-trillion-token English web dataset built from 96 Common Crawl snapshots, with a 1.3-trillion-token educational subset (FineWeb-Edu); both were released with the code and ablation models. DCLM provides a 240-trillion-token pool from Common Crawl and showed that a 7B model trained on its filtered baseline set reached 64% 5-shot MMLU with 2.6 trillion tokens. Their key finding: **model-based quality filtering** is central to a strong dataset.

### Legal risk

Many strong open datasets still rely on web scrapes with unclear rights. Permissive-first corpora try to reduce this risk: MixtureVitae, for example, is a 211-billion-token corpus built mainly from permissively licensed and public-domain text with synthetic instruction data, and reports competitive small-model results. For regulated companies, prefer licensed and permissive sources and keep shard-level provenance.

### Mixing

Sampling weights decide how much of each domain the model sees; teams tune them with small proxy models before the main run. Code and math improve reasoning; domain text improves the target task; too much of one source narrows the model.

### Contamination

Remove benchmark and evaluation text from training data, or later scores are meaningless (13.9).

**Sources:** [FineWeb paper](https://arxiv.org/pdf/2406.17557) · [DataComp-LM (DCLM)](https://arxiv.org/html/2406.11794v4) · [MixtureVitae](https://arxiv.org/abs/2509.25531v5)'''),

W('13.3', 'Tokenizer Design', ['tokenizer', 'bpe', 'pretraining', 'vocabulary'], ['3.5', '13.2'],
  level='Advanced', minutes=12, hands=15,
  summary='Designing and training a tokenizer for a new model: byte-level BPE, vocabulary size trade-offs, domain fertility, number and whitespace handling, special tokens, and why a tokenizer is effectively permanent once training starts.',
  objectives=['Train a byte-level BPE tokenizer', 'Measure fertility and explain its effect on cost and context', 'Choose a vocabulary size and handling for numbers and whitespace', 'Explain why the tokenizer is fixed for the model’s life'],
  minute=['A tokenizer turns text into token IDs. **Byte-level BPE** can encode any string and is the common choice.',
          '**Fertility** (tokens per word) drives cost and how much fits in context; a tokenizer trained on your domain can halve it on domain text.',
          'Choose carefully: once pretraining starts, changing the tokenizer means starting over.'],
  why="A finance or clinical model that splits every account term or drug name into many pieces pays for it in every training step and every request, and loses context space. Tokenizer choices are cheap to test and impossible to undo later.",
  idea='''### Design decisions

| Decision | Options | Trade-off |
| --- | --- | --- |
| **Algorithm** | Byte-level BPE, Unigram (SentencePiece) | BPE is simple and universal; Unigram can segment more naturally |
| **Vocabulary size** | ~32k to 250k+ | Bigger: fewer tokens per word, but larger embedding and output layers |
| **Training text** | Should match the pretraining mix | A mismatch inflates fertility for under-represented text |
| **Numbers** | Split into single digits, or merge | Single digits help arithmetic consistency |
| **Whitespace and code** | Keep runs of spaces and tabs | Matters for code and tables |
| **Special tokens** | End of text, chat roles, tool calls | Reserve extras for future use |

### Fertility

Tokens per word on your target text. Lower fertility means cheaper training and inference, faster generation and more content per context window.

Step through training.''',
  flow=fd('Training a tokenizer',
          [('t', 'Sample text', 'like the training mix', 100, 130, 170, 'data'), ('b', 'Bytes', '256 base symbols', 290, 130, 150, 'process'),
           ('m', 'Merge pairs', 'most frequent first', 470, 130, 170, 'process'), ('v', 'Vocabulary', 'size reached', 660, 60, 150, 'output'),
           ('e', 'Evaluate', 'fertility, round trip', 660, 210, 170, 'decision')],
          [('t', 'b'), ('b', 'm'), ('m', 'v'), ('v', 'e')],
          [('Representative sample', 'Train on text that matches what the model will see.', ['t'], []),
           ('Start from bytes', 'Every string can be encoded; nothing is unknown.', ['b'], ['t>b']),
           ('Merge', 'Repeatedly merge the most frequent adjacent pair into a new token.', ['m'], ['b>m']),
           ('Stop and check', 'At the target size, check fertility per domain and exact round trips.', ['v', 'e'], ['m>v', 'v>e'])]),
  ex_title='a general and a domain tokenizer',
  example='''Both have a 500-token vocabulary target; the domain one also saw loan text.

| Tokenizer | Tokens for one loan sentence | Fertility |
| --- | --- | --- |
| General | 66 | 5.08 |
| Domain | **24** | **1.85** |

The domain tokenizer learns whole tokens such as `borrower`, `principal` and `interest`. A round trip of `APR 7.25% · $10,000 wire — verify!` decodes exactly.''',
  nb=NB + '13-3-train-a-tokenizer.ipynb', nb_min=15, nb_title='Train a BPE tokenizer for a domain',
  nb_text='You will train two byte-level BPE tokenizers and compare fertility on finance text. Then change the vocabulary size and try digit splitting.',
  mistakes=[('Training the tokenizer on different text than the model.', 'high fertility on the real data.', 'sample the tokenizer corpus from the pretraining mix.'),
            ('Too few reserved special tokens.', 'no room for chat or tool formats later.', 'reserve spares up front.'),
            ('Changing the tokenizer mid-project.', 'restart from scratch.', 'freeze it after testing.')],
  uc=dict(finance=[('Numbers and tickers', 'A trading-desk model mangled amounts and identifiers.', 'The team split digits individually, kept common ticker and ISO currency codes whole, and tested round trips on statements.', 'A tokenizer that drops or alters symbols corrupts amounts.')],
          healthcare=[('Drug names and codes', 'A clinical model split drug names and ICD codes into many pieces.', 'The tokenizer sample included formularies and coding manuals in proportion, cutting fertility on clinical text.', 'Over-weighting clinical text can raise fertility on everyday language.')]),
  comparison=ct(['Small vocabulary (~32k)', 'Large vocabulary (~150k+)'], [
      ('Tokens per word', ['More', 'Fewer'], True),
      ('Embedding and output layers', ['Smaller', 'Larger, a big share of a small model'], True),
      ('Multilingual coverage', ['Weaker', 'Stronger'], False),
      ('Typical use', ['Small or single-language models', 'Large multilingual models'], False)],
      'For small models, the embedding table can be a large share of parameters; size the vocabulary to the model.'),
  quiz=[('What does byte-level BPE guarantee?', ['Shortest output', 'Any string can be encoded', 'No merges', 'Perfect grammar'], 1, 'It starts from bytes.'),
        ('What is fertility?', ['Model size', 'Tokens per word', 'Training speed', 'Vocabulary size'], 1, 'Lower is cheaper.'),
        ('In the notebook, what was the domain tokenizer’s fertility?', ['5.08', '3.10', '1.85', '1.00'], 2, 'Down from 5.08.'),
        ('Why split numbers into digits?', ['Smaller files', 'More consistent arithmetic', 'Faster decoding', 'Licensing'], 1, 'A common choice.'),
        ('When can you safely change the tokenizer?', ['Any time', 'Before pretraining starts', 'After deployment', 'During fine-tuning'], 1, 'After that it is fixed.')],
  takeaways=['Byte-level BPE is the default.', 'Measure fertility per domain.', 'Freeze it before pretraining.'],
  deeper='algorithms, vocabulary sizing, pre-tokenization, extending tokenizers and library notes',
  deeper_md='''### Algorithms

**BPE** merges frequent pairs; **WordPiece** is similar with a likelihood criterion; **Unigram** (in SentencePiece) starts large and prunes tokens by likelihood. Byte-level variants work on raw bytes, so any language or symbol is covered.

### Pre-tokenization

Before merges, text is split by rules (spaces, punctuation, digits). Regular-expression pre-tokenizers decide whether merges may cross spaces, how numbers split and how code whitespace is kept.

### Sizing the vocabulary

Embedding parameters = vocabulary × hidden size, and the output layer is the same size unless tied. For a 1B model with hidden size 2,048, a 150k vocabulary costs about 300M parameters per table, so small models often use smaller vocabularies or tie embeddings.

### Extending an existing tokenizer

For continual pretraining (7.4), you can add domain tokens to an open tokenizer and initialize their embeddings (for example, from the average of their sub-token embeddings), then train further.

### Library note

Hugging Face’s `tokenizers` 1.0 focuses on loading and running tokenizers; the notebook pins version 0.2x, which still includes the BPE trainer. Check the current release notes before building a training pipeline.'''),

W('13.4', 'Dense vs MoE', ['architecture', 'mixture-of-experts', 'moe', 'transformer'], ['2.5', '13.1'],
  level='Advanced', minutes=15, hands=15,
  summary='The main architecture choices for a new model, focusing on dense versus mixture-of-experts: total versus active parameters, routers and load balancing, memory versus compute, and the attention and normalization choices that come with them.',
  objectives=['Explain total versus active parameters', 'Build a top-k router and explain load balancing', 'State what MoE saves and what it costs', 'Name other key architecture choices'],
  minute=['A **dense** model uses every parameter for every token. A **mixture-of-experts** (MoE) model routes each token to a few **experts**.',
          'MoE gives more **capacity** (total parameters) for the same **compute** (active parameters), but all experts must sit in **memory**.',
          'By mid-2026 most large open-weight releases were MoE; small and on-device models are still often dense.'],
  why="Architecture determines what the model costs to train and serve. An MoE model priced by active parameters can look cheap but need many GPUs just to hold its weights; a dense model may be simpler to deploy on-premises or on a device. Infrastructure and finance teams need to read these numbers correctly.",
  idea='''### Dense vs MoE

| | Dense | Mixture-of-experts |
| --- | --- | --- |
| Feed-forward layer | One per block | Many experts per block, plus a router |
| Compute per token | All parameters | Only the chosen experts (active parameters) |
| Memory | All parameters | All parameters (all experts) |
| Training | Simpler, stable | Needs load balancing; more communication |
| Typical use | Small, edge, simple serving | Large, high-capacity models |

### The router

For each token, a small linear layer scores every expert; the top **k** are used and their outputs weighted. Without a **load-balancing** term, routers tend to collapse onto a few experts. Many designs add an always-on **shared expert**.

### Other choices

Attention variant (grouped-query or multi-head latent attention to shrink the KV cache; sliding-window layers for long context), positional encoding (rotary), normalization (pre-norm, RMSNorm), and context length.

Step through a token.''',
  flow=fd('One token through an MoE layer',
          [('x', 'Token', 'hidden state', 90, 130, 120, 'data'), ('r', 'Router', 'scores experts', 260, 130, 140, 'decision'),
           ('e1', 'Expert 3', 'weight 0.6', 470, 50, 140, 'process'), ('e2', 'Expert 7', 'weight 0.4', 470, 130, 140, 'process'),
           ('e3', 'Other experts', 'idle, in memory', 470, 215, 170, 'risk'), ('o', 'Weighted sum', 'to next layer', 680, 130, 160, 'output')],
          [('x', 'r'), ('r', 'e1'), ('r', 'e2'), ('r', 'e3', ", dashed: true"), ('e1', 'o'), ('e2', 'o')],
          [('Score', 'The router scores the token against every expert.', ['x', 'r'], ['x>r']),
           ('Top-k', 'Only the top two experts run for this token.', ['e1', 'e2'], ['r>e1', 'r>e2']),
           ('The rest wait', 'Unused experts do no work but still occupy memory.', ['e3'], ['r>e3']),
           ('Combine', 'Outputs are weighted by router scores and summed.', ['o'], ['e1>o', 'e2>o'])]),
  ex_title='parameter arithmetic and a real router',
  example='''For hidden size 4,096, a dense feed-forward layer has **134M** parameters. An MoE layer with 64 smaller experts and top-4 routing has **2,148M** total but only **134M** active per token (6%): the same compute, about sixteen times the capacity.

Training a toy router from a biased start:

| Balancing loss | Tokens per expert (8 experts) | Max / mean |
| --- | --- | --- |
| Off | 384, 87, 83, 86, 92, 93, 93, 106 | 3.0 |
| On | 278, 103, 103, 104, 107, 110, 112, 107 | **2.2** |''',
  nb=NB + '13-4-dense-vs-moe.ipynb', nb_min=15, nb_title='Dense vs mixture-of-experts',
  nb_text='You will count total and active parameters, build a top-k router in PyTorch and train it with and without load balancing. Then compute serving memory for a large MoE.',
  mistakes=[('Sizing servers by active parameters.', 'the model does not fit in memory.', 'size memory by total parameters.'),
            ('No load balancing.', 'a few overloaded experts, the rest wasted.', 'add an auxiliary loss or bias-based balancing.'),
            ('MoE for a small edge model.', 'memory and routing overhead without benefit.', 'use dense models at small sizes.')],
  uc=dict(finance=[('Reading an MoE quote correctly', 'A bank compared a 400B-total, 13B-active MoE with a 30B dense model for on-premises serving.', 'Compute per token favored the MoE, but memory to hold all experts needed several times the GPUs; the team chose based on throughput per GPU, measured on its own traffic.', 'Benchmarks quoted per active parameter hide memory cost.')],
          healthcare=[('Dense model for a device', 'A medical-device maker needed a model inside a scanner with fixed memory.', 'A small dense model was chosen for predictable memory and latency.', 'Device models need certification-friendly, deterministic behavior; simpler architectures help.')]),
  comparison=ct(['Dense', 'Mixture-of-experts'], [
      ('Compute per token', ['All parameters', 'Active parameters only'], True),
      ('Memory to serve', ['All parameters', 'All parameters'], True),
      ('Training complexity', ['Lower', 'Higher: balancing, expert parallelism'], False),
      ('Best for', ['Small, edge, simple serving', 'Large, high-capacity models'], False)],
      'MoE saves compute, not memory.'),
  quiz=[('What do active parameters determine?', ['Memory', 'Compute per token', 'Vocabulary', 'Context length'], 1, 'Total parameters determine memory.'),
        ('Why add a load-balancing loss?', ['Faster tokenization', 'To stop routers collapsing onto a few experts', 'To reduce memory', 'To add experts'], 1, 'Balanced use of experts.'),
        ('In the notebook, what share of MoE parameters was active?', ['100%', '50%', '6%', '1%'], 2, '134M of 2,148M.'),
        ('Does MoE reduce memory needed to serve?', ['Yes', 'No: all experts must be loaded', 'Only on CPUs', 'Only for small models'], 1, 'It reduces compute.'),
        ('What is a shared expert?', ['A free model', 'An expert every token uses', 'A router', 'A tokenizer'], 1, 'A stable baseline.')],
  takeaways=['Active = compute; total = memory.', 'Balance the router.', 'Dense for small and edge; MoE for large.'],
  deeper='routing variants, expert parallelism, attention choices and 2026 examples',
  deeper_md='''### Routing variants

Top-k softmax routing with an auxiliary balance loss; sigmoid routing with bias terms adjusted to balance load without an auxiliary loss; fine-grained experts (many small experts, higher k); and shared experts that every token uses.

### Expert parallelism

Experts are spread across GPUs; tokens are sent to the GPUs holding their experts (all-to-all communication) and back. Communication, not arithmetic, often limits MoE training and serving speed.

### Attention and other choices

Grouped-query attention (GQA) and multi-head latent attention (MLA) shrink the KV cache; interleaving sliding-window (local) and global attention layers supports long context cheaply; rotary position embeddings and RMSNorm pre-normalization are common defaults.

### 2026 examples

By mid-2026, MoE had become the dominant design across major open-weight releases. Examples range widely: Arcee’s Trinity Large has 400B total and 13B active parameters, with 6B/1B and 26B/3B siblings; JetBrains’ Mellum2 has 12B total and 2.5B active. Counting conventions differ (for example, whether embeddings are included), so read model cards carefully.

**Sources:** [Arcee Trinity Large technical report](https://arxiv.org/html/2602.17004v1) · [Mellum2 launch](https://huggingface.co/blog/jetbrains/mellum2-launch) · [Top open MoE models in 2026 (Labellerr)](https://www.labellerr.com/blog/top-open-source-moe-llms/)'''),

W('13.5', 'Distributed Training', ['distributed-training', 'fsdp', 'zero', 'parallelism', 'gpus'], ['2.8', '13.4'],
  level='Advanced', minutes=15, hands=15,
  summary='How large models are trained across many GPUs: memory per parameter, data parallelism, ZeRO and FSDP sharding, tensor, pipeline and expert parallelism, networking, checkpointing and failure handling.',
  objectives=['Count training memory per parameter', 'Explain data parallelism and ZeRO/FSDP sharding', 'Explain tensor, pipeline and expert parallelism', 'Plan for failures in long runs'],
  minute=['Mixed-precision training with Adam needs about **16 bytes per parameter** before activations: a 70B model needs over a terabyte of state.',
          '**Sharding** (ZeRO, FSDP) splits that state across GPUs; **tensor**, **pipeline** and **expert** parallelism split the model itself.',
          'Long runs fail: frequent **checkpoints**, health checks and automatic restarts are part of the design.'],
  why="Compute is the largest line item in pretraining, and poor parallelism can waste half of it. Infrastructure teams, cloud buyers and finance partners need to understand why a run needs a given cluster size and network.",
  idea='''### Memory per parameter

| Item | Bytes |
| --- | --- |
| BF16 weights | 2 |
| BF16 gradients | 2 |
| FP32 master weights | 4 |
| Adam first and second moments | 4 + 4 |
| **Total** | **16** (plus activations) |

### Kinds of parallelism

| Kind | Splits | Communication |
| --- | --- | --- |
| **Data (DP)** | The batch; each GPU holds a full copy | Gradient all-reduce |
| **ZeRO / FSDP** | Optimizer state, gradients, weights across DP ranks | Gathers and reduce-scatters |
| **Tensor (TP)** | Each layer’s matrices | Heavy, kept inside a node |
| **Pipeline (PP)** | Layers into stages | Activations between stages; idle “bubble” |
| **Expert (EP)** | MoE experts | All-to-all |

Large runs combine them (“3D” or more), with the product equal to the number of GPUs.

Step through a layout.''',
  flow=fd('Splitting a run across GPUs',
          [('m', 'Model + state', '16 bytes/param', 100, 130, 170, 'data'), ('tp', 'Tensor', 'inside a node', 320, 50, 150, 'process'),
           ('pp', 'Pipeline', 'stages of layers', 320, 130, 160, 'process'), ('dp', 'Data + FSDP', 'shard state', 320, 215, 160, 'process'),
           ('c', 'Cluster', 'fast network', 560, 130, 150, 'model'), ('k', 'Checkpoints', 'restart on failure', 720, 130, 150, 'risk')],
          [('m', 'tp'), ('m', 'pp'), ('m', 'dp'), ('tp', 'c'), ('pp', 'c'), ('dp', 'c'), ('c', 'k')],
          [('Too big for one GPU', 'Weights, gradients and optimizer state far exceed one GPU’s memory.', ['m'], []),
           ('Split three ways', 'Tensor inside nodes, pipeline across stages, data with sharded state.', ['tp', 'pp', 'dp'], ['m>tp', 'm>pp', 'm>dp']),
           ('One cluster', 'A fast network ties it together; communication often limits speed.', ['c'], ['tp>c', 'pp>c', 'dp>c']),
           ('Plan for failure', 'Checkpoint often and restart automatically.', ['k'], ['c>k'])], w=820),
  ex_title='memory and bubbles in numbers',
  example='''Per-GPU training state on 64 GPUs (before activations):

| Model | Data parallel | ZeRO-1 | ZeRO-2 | ZeRO-3 / FSDP |
| --- | --- | --- | --- | --- |
| 8B | 128 GB | 33.5 GB | 17.8 GB | **2.0 GB** |
| 70B | 1,120 GB | 293 GB | 155 GB | **17.5 GB** |

A 4-stage pipeline is idle **42.9%** of the time with 4 micro-batches and **2.3%** with 128.''',
  nb=NB + '13-5-distributed-training-memory.ipynb', nb_min=15, nb_title='How much GPU memory does training need?',
  nb_text='You will count training memory under data parallelism and ZeRO stages, estimate the pipeline bubble and lay out 1,024 GPUs. Then add activation memory.',
  mistakes=[('Ignoring activations.', 'out-of-memory errors at the real sequence length.', 'budget activations; use activation checkpointing.'),
            ('Tensor parallelism across nodes.', 'communication dominates.', 'keep TP within a node.'),
            ('Rare checkpoints.', 'days of compute lost to one failure.', 'checkpoint frequently and test restarts.')],
  uc=dict(finance=[('Sizing an on-premises cluster', 'A bank’s platform team had to justify a GPU purchase for continual pretraining.', 'Memory math plus a small benchmark run set the cluster size, network and expected utilization before purchase.', 'Buying GPUs without network capacity leaves them idle.')],
          healthcare=[('Training within a secure enclave', 'A research hospital needed to train on sensitive data in an isolated environment.', 'FSDP on a modest cluster fit a 7B continual-pretraining run without moving data elsewhere.', 'Isolation limits elastic scaling; plan capacity carefully.')]),
  comparison=ct(['Data parallel', 'ZeRO-3 / FSDP', 'Tensor + pipeline'], [
      ('Memory per GPU', ['Full model state', 'Sharded state', 'Split model'], True),
      ('Communication', ['Gradient all-reduce', 'More gathers', 'Heavy (TP), stage-to-stage (PP)'], False),
      ('Complexity', ['Low', 'Moderate', 'High'], False),
      ('When', ['Model fits on one GPU', 'Most mid-size runs', 'Very large models'], True)],
      'Start with FSDP; add tensor and pipeline parallelism only when needed.'),
  quiz=[('How many bytes per parameter does mixed-precision Adam training need, before activations?', ['2', '4', '16', '64'], 2, '2+2+4+4+4.'),
        ('What does ZeRO-3 / FSDP shard?', ['Only data', 'Optimizer state, gradients and weights', 'Only activations', 'Nothing'], 1, 'All three.'),
        ('Where should tensor parallelism run?', ['Across data centers', 'Within a node', 'On CPUs', 'Anywhere'], 1, 'It needs fast links.'),
        ('In the notebook, what is the 4-stage bubble with 128 micro-batches?', ['42.9%', '27.3%', '8.6%', '2.3%'], 3, 'More micro-batches, smaller bubble.'),
        ('Why checkpoint often?', ['Faster training', 'To limit work lost to failures', 'Smaller models', 'Regulators require it'], 1, 'Failures are routine at scale.')],
  takeaways=['16 bytes per parameter, plus activations.', 'Shard state; split the model only when needed.', 'Design for failure.'],
  deeper='frameworks, networking, utilization and reliability',
  deeper_md='''### Frameworks

PyTorch FSDP (FSDP2) and DeepSpeed ZeRO shard state; Megatron-style libraries add tensor, pipeline and expert parallelism; PyTorch-native training stacks (for example, TorchTitan) combine these with compile and checkpointing. JAX-based stacks are common on TPUs.

### Networking

Within a node, high-bandwidth GPU links (NVLink-class) carry tensor-parallel traffic; across nodes, InfiniBand or RDMA Ethernet carry data, pipeline and expert traffic. Network bandwidth often decides achievable utilization.

### Utilization

Model FLOPs utilization (MFU) is achieved useful FLOPs divided by peak; 35–55% is typical for well-tuned large runs. Activation checkpointing trades compute for memory; overlapping communication with computation recovers time.

### Reliability

At thousands of GPUs, hardware failures happen daily. Use asynchronous and sharded checkpoints, health checks to drain bad nodes, automatic restart and loss-spike detection with rollback.'''),

W('13.6', 'The Pretraining Run', ['pretraining', 'scaling-laws', 'compute', 'hyperparameters', 'curriculum'], ['3.6', '13.5'],
  level='Advanced', minutes=15, hands=20,
  summary='Planning and running pretraining: compute budgets with 6ND, compute-optimal versus over-trained models, learning-rate schedules, batch size, data curricula and annealing, and monitoring a run for divergence and overfitting.',
  objectives=['Estimate compute with 6 × N × D', 'Choose a model size and token count for a budget', 'Set warmup and decay schedules and watch for instability', 'Read training and held-out curves'],
  minute=['Training compute is about **6 × parameters × tokens** FLOPs. Compute-optimal training uses roughly **20 tokens per parameter**; small models meant for cheap inference are trained far longer.',
          'A run uses **warmup** then **decay** (cosine or warmup-stable-decay), gradient clipping and AdamW; a **curriculum** often ends with high-quality data.',
          'Watch **held-out loss**, not just training loss, and stop or adjust when it turns up.'],
  why="Pretraining budgets are millions of dollars. A plan that picks the wrong size, token count or schedule wastes most of it, and a run that diverges halfway can lose weeks. These numbers are also what you need to sanity-check vendor or internal proposals.",
  idea='''### The budget

| Quantity | Rule of thumb |
| --- | --- |
| Compute (FLOPs) | ≈ 6 × N (parameters) × D (tokens) |
| Compute-optimal tokens | ≈ 20 × N (the Chinchilla result) |
| Inference-optimal tokens | Often 100–2,000+ × N for small models |
| GPU-hours | FLOPs ÷ (GPU peak × utilization) ÷ 3,600 |

### Key hyperparameters

| Setting | Typical practice |
| --- | --- |
| Optimizer | AdamW with weight decay ~0.1 |
| Learning rate | Warmup, then cosine or warmup-stable-decay |
| Batch size | Grows to millions of tokens per step |
| Stability | Gradient clipping; watch for loss spikes |
| Curriculum | Broad data first, high-quality and domain data in the final annealing phase |

Tune on small proxy models, then extrapolate.

Step through a run.''',
  flow=fd('A pretraining run',
          [('b', 'Budget', '6 × N × D', 90, 130, 130, 'data'), ('p', 'Proxy runs', 'tune small', 250, 130, 140, 'process'),
           ('w', 'Warmup', 'LR rises', 410, 50, 130, 'process'), ('s', 'Main phase', 'broad data', 410, 130, 140, 'model'),
           ('a', 'Anneal', 'LR decays, best data', 410, 215, 170, 'process'), ('m', 'Monitor', 'held-out loss', 650, 130, 150, 'decision')],
          [('b', 'p'), ('p', 'w'), ('w', 's'), ('s', 'a'), ('s', 'm', ", dashed: true"), ('a', 'm')],
          [('Budget', 'Pick parameters and tokens from the compute you can afford.', ['b'], []),
           ('Tune small', 'Find learning rate and batch size on proxy models.', ['p'], ['b>p']),
           ('Train', 'Warm up, run the main phase, then anneal on the best data.', ['w', 's', 'a'], ['p>w', 'w>s', 's>a']),
           ('Watch', 'Held-out loss and loss spikes decide when to intervene.', ['m'], ['s>m', 'a>m'])]),
  ex_title='a budget, then a tiny real run',
  example='''At 400 TFLOPS peak and 40% utilization (2.50 per GPU-hour):

| Model and tokens | GPU-hours | Cost |
| --- | --- | --- |
| 1B × 20B tokens (compute-optimal) | 208 | ~520 |
| 1B × 1T tokens (over-trained) | 10,417 | ~26,000 |
| 8B × 16T tokens | 1,333,333 | ~3.3m |

A 108k-parameter character model on 1,276 characters:

| Step | Training loss | Held-out perplexity |
| --- | --- | --- |
| 100 | 2.03 | **16.2** (best) |
| 200 | 1.28 | 28.7 |
| 400 | 0.67 | 59.7 (worse than a uniform guess of 37) |

Training loss kept falling while held-out perplexity rose: memorization.''',
  nb=NB + '13-6-compute-budget-and-tiny-pretraining.ipynb', nb_min=20, nb_title='Budget a run, then pretrain a tiny model',
  nb_text='You will compute GPU-hours for four plans and pretrain a tiny GPT with warmup and cosine decay, watching held-out perplexity. Then remove warmup and raise the learning rate.',
  mistakes=[('Tuning on the full model.', 'weeks of expensive trial and error.', 'tune on proxies and extrapolate.'),
            ('Watching only training loss.', 'overfitting or data problems go unseen.', 'track held-out loss on several domains.'),
            ('No plan for loss spikes.', 'a diverged run.', 'clip gradients, checkpoint, roll back and skip bad batches.')],
  uc=dict(finance=[('Over-training a small model for volume', 'A payments company needed a model for millions of daily classifications.', 'It trained a 1B model well beyond compute-optimal tokens, accepting higher training cost for much cheaper inference.', 'Over-training needs enough unique, clean data; repeating data too many times degrades quality.')],
          healthcare=[('Annealing on curated clinical text', 'A team continuing pretraining wanted the model to favor guideline-quality text.', 'The final phase used a decaying learning rate on curated guidelines and textbooks.', 'Annealing on a narrow set can reduce general ability; evaluate broadly.')]),
  comparison=ct(['Compute-optimal', 'Over-trained (inference-optimal)'], [
      ('Tokens per parameter', ['~20', '100 to 2,000+'], True),
      ('Training cost', ['Lowest for a given quality', 'Higher'], False),
      ('Inference cost', ['Higher (bigger model)', 'Lower (smaller model)'], True),
      ('Use', ['Research, one-off models', 'Models served at high volume'], False)],
      'If the model will serve billions of requests, spend more on training a smaller model.'),
  quiz=[('What is training compute approximately?', ['N + D', '6 × N × D', 'N²', '20 × D'], 1, 'N parameters, D tokens.'),
        ('About how many tokens per parameter is compute-optimal?', ['1', '20', '1,000', '1 million'], 1, 'The Chinchilla result.'),
        ('Why do small production models train on far more tokens?', ['Rules require it', 'To lower inference cost for a given quality', 'To use old GPUs', 'To reduce data needs'], 1, 'Inference dominates lifetime cost.'),
        ('In the notebook, when was held-out perplexity best?', ['Step 1', 'Step 100', 'Step 300', 'Step 400'], 1, 'Then it rose.'),
        ('What is annealing?', ['Cooling GPUs', 'Decaying the learning rate, often on high-quality data', 'Adding experts', 'Removing tokens'], 1, 'The final phase.')],
  takeaways=['6ND and ~20 tokens per parameter.', 'Warmup, decay, clip, anneal.', 'Held-out loss is the truth.'],
  deeper='scaling laws, schedules, batch size, data repetition and run monitoring',
  deeper_md='''### Scaling laws

Loss falls as a power law in parameters, data and compute (3.6). The 2022 Chinchilla study found that for a fixed budget, parameters and tokens should grow together, about 20 tokens per parameter. Since then, models intended for cheap serving have been trained far past that point.

### Schedules

Cosine decay needs the total length up front. **Warmup-stable-decay** (WSD) keeps a constant learning rate and decays only at the end, which makes it easy to extend a run or branch checkpoints for annealing experiments.

### Batch size

Larger batches improve hardware efficiency up to a critical batch size; many runs increase batch size during training. Learning rate and batch size are tuned together.

### Data repetition

Repeating unique data a few times costs little; many repetitions degrade quality. Synthetic data (13.7) and better filtering stretch limited domain data.

### Monitoring

Track training and held-out loss per domain, gradient norms, loss spikes, throughput and utilization; run small benchmark evaluations at checkpoints (13.9).'''),

W('13.7', 'Synthetic Data & Distillation', ['synthetic-data', 'distillation', 'data-quality', 'decontamination'], ['13.2', '7.5'],
  level='Advanced', minutes=12, hands=15,
  summary='Generating training data with models: teacher-generated examples, verification and filtering, diversity, deduplication and decontamination, data distillation from larger models, licence terms and the risks of training on model output.',
  objectives=['Generate synthetic examples from a teacher and seed facts', 'Filter them with checks a verifier can run', 'Deduplicate and decontaminate against evaluation sets', 'Know the legal and quality risks'],
  minute=['**Synthetic data** is training data written by a model (the **teacher**), usually from seed documents, facts or tasks.',
          'It is only as good as its **verification**: keep what a checker can confirm, deduplicate, and remove anything overlapping your **evaluation** sets.',
          'Check the teacher’s **licence terms**: some forbid using outputs to train competing models.'],
  why="Domain data in banks and hospitals is scarce, sensitive or both. Synthetic data can fill gaps (rare fraud patterns, unusual clinical cases) without exposing real records, but unverified synthetic data teaches errors at scale and can inflate evaluation scores.",
  idea='''### Where synthetic data helps

| Use | Example |
| --- | --- |
| Instruction data | Questions and answers grounded in policy documents |
| Rare cases | Unusual fraud scenarios, rare conditions |
| Reasoning traces | Worked solutions checked by a verifier |
| Privacy | Realistic but artificial records instead of real ones |
| Pretraining | Rewritten or “textbook-style” versions of web text |

### The pipeline

**Seed** (documents, facts, tasks) → **generate** with a teacher → **verify** (against sources, by execution, or by a judge) → **deduplicate** and enforce **diversity** → **decontaminate** against evaluation sets → **record** provenance.

### Data distillation

Training a smaller model on a larger model’s outputs transfers capability efficiently (13.12). It also transfers the teacher’s mistakes and biases.

Step through the pipeline.''',
  flow=fd('A synthetic data pipeline',
          [('s', 'Seeds', 'facts, documents', 90, 130, 140, 'data'), ('g', 'Teacher', 'generates', 250, 130, 130, 'model'),
           ('v', 'Verify', 'against sources', 410, 130, 140, 'decision'), ('d', 'Dedupe + diversity', None, 580, 60, 180, 'process'),
           ('c', 'Decontaminate', 'vs eval sets', 580, 200, 170, 'risk'), ('o', 'Training set', None, 750, 130, 120, 'output')],
          [('s', 'g'), ('g', 'v'), ('v', 'd'), ('d', 'c'), ('c', 'o')],
          [('Seed', 'Start from trusted facts and documents.', ['s'], []),
           ('Generate', 'The teacher writes examples; some will be wrong.', ['g'], ['s>g']),
           ('Verify', 'Keep only what a checker can confirm.', ['v'], ['g>v']),
           ('Clean', 'Deduplicate, keep diversity and remove eval overlap.', ['d', 'c', 'o'], ['v>d', 'd>c', 'c>o'])], w=820),
  ex_title='twenty examples, verified and decontaminated',
  example='''| Stage | Left |
| --- | --- |
| Generated (5 facts × 4 templates, ~25% teacher errors) | 20 |
| Verified against the fact table | 15 (5 wrong answers removed) |
| Decontaminated (4-gram overlap with the eval set) | **14** (“What is the dispute window?” removed) |

Without verification, a quarter of the training answers would have taught a wrong late fee or dispute window.''',
  nb=NB + '13-7-synthetic-data-and-decontamination.ipynb', nb_min=15, nb_title='Synthetic data you can trust',
  nb_text='You will generate examples from templates, verify them against facts, deduplicate and decontaminate. Then raise the error rate and add a diversity check.',
  mistakes=[('Training on unverified output.', 'errors learned at scale.', 'verify against sources, tests or judges.'),
            ('No decontamination.', 'inflated evaluation scores.', 'remove overlap with every eval set.'),
            ('Ignoring licence terms.', 'contract breach.', 'check the teacher’s terms of use.')],
  uc=dict(finance=[('Rare fraud scenarios', 'A fraud model rarely saw new scam types in real data.', 'Analysts wrote seed scenarios; a teacher generated variations; rules and analysts verified a sample before training.', 'Synthetic fraud can drift from how real fraud looks; keep real holdouts for evaluation.')],
          healthcare=[('Synthetic patient records for development', 'Engineers needed realistic records without patient data.', 'Records were generated from statistical profiles and clinical rules, then checked for impossible combinations.', 'Synthetic records can still leak information if generated from small real cohorts.')]),
  comparison=ct(['Real data', 'Verified synthetic data', 'Unverified synthetic data'], [
      ('Fidelity', ['Highest', 'Good where checks are strong', 'Unknown'], True),
      ('Privacy', ['Sensitive', 'Safer', 'Safer'], False),
      ('Coverage of rare cases', ['Poor', 'Good', 'Good, possibly wrong'], False),
      ('Use for evaluation', ['Yes', 'With care', 'No'], True)],
      'Train on verified synthetic data; evaluate on real data.'),
  quiz=[('What makes synthetic data trustworthy?', ['Volume', 'Verification against sources or checks', 'A famous teacher', 'Long answers'], 1, 'Unverified data teaches errors.'),
        ('Why decontaminate?', ['Smaller files', 'So eval scores are not inflated', 'For speed', 'For licences'], 1, 'Overlap means memorized answers.'),
        ('In the notebook, how many examples were dropped as wrong?', ['0', '5', '10', '14'], 1, '15 of 20 kept.'),
        ('What should you check about the teacher model?', ['Its color', 'Its licence terms for training on outputs', 'Its age', 'Nothing'], 1, 'Some forbid it.'),
        ('What should evaluation data be?', ['Synthetic', 'Real, held out', 'Generated by the same teacher', 'Training data'], 1, 'Real holdouts.')],
  takeaways=['Seed, generate, verify, dedupe, decontaminate.', 'Verify everything.', 'Evaluate on real data.'],
  deeper='verification methods, diversity, model collapse and legal notes',
  deeper_md='''### Verification methods

Source grounding (answer must match a cited passage), execution (code runs, tests pass, math checks out), rule checks (formats, ranges), and LLM judges calibrated against people (18.1). Combine several where stakes are high.

### Diversity

Vary personas, templates, difficulty and topics; measure diversity (distinct n-grams, embedding spread) and cap near-duplicates.

### Model collapse

Training repeatedly on a model’s own output can narrow the distribution and lose rare knowledge. Mix in real data and keep generations grounded in sources.

### Legal and policy

Check the teacher’s terms; record which model produced which data; keep synthetic and real data distinguishable in provenance; and for regulated data, confirm that generation does not reproduce identifiable records.'''),

W('13.8', 'Post-Training & Model Cards', ['post-training', 'sft', 'dpo', 'rlhf', 'model-cards'], ['7.3', '13.6'],
  level='Advanced', minutes=12, hands=15,
  summary='Turning a base model into a usable one: supervised fine-tuning, preference optimization (RLHF, DPO and verifier-based reinforcement learning), safety training, and documenting the result in a model card.',
  objectives=['Order the post-training stages', 'Compute and explain the DPO loss', 'Explain where reinforcement learning with verifiers fits', 'Write a model card'],
  minute=['A base model continues text; **post-training** makes it follow instructions, prefer good answers and refuse unsafe ones.',
          'Typical stages: **SFT** on instruction data, **preference optimization** (DPO or RLHF), and increasingly **reinforcement learning with verifiable rewards** for reasoning.',
          'Every model ships with a **model card**: purpose, data, evaluations, limits and owner.'],
  why="For a regulated company, post-training is where behavior and refusal policy are set, and the model card is the document model-risk and compliance teams review. A model without a card cannot be validated.",
  idea='''### The stages

| Stage | Data | What it teaches |
| --- | --- | --- |
| **SFT** | Instruction–response pairs | Follow instructions, formats, tone |
| **Preference optimization** | Chosen vs rejected answers | Prefer helpful, safe, honest answers |
| **RL with verifiable rewards** | Problems with checkable answers | Reasoning that reaches correct results |
| **Safety training** | Red-team prompts, refusals | Decline harmful requests without over-refusing |

### DPO in one line

DPO increases how much more the model prefers the chosen answer than a frozen reference model does, relative to the rejected answer. `beta` limits how far it drifts from the reference.

### The model card

Name and version, base, size, context; training and post-training data; intended and out-of-scope uses; evaluations, including per-segment; limitations; owner and contact.

Step through post-training.''',
  flow=fd('From base model to released model',
          [('b', 'Base model', 'continues text', 90, 130, 140, 'model'), ('s', 'SFT', 'instructions', 250, 130, 120, 'process'),
           ('p', 'Preferences', 'DPO or RLHF', 410, 60, 150, 'process'), ('r', 'RL + verifiers', 'reasoning', 410, 200, 150, 'process'),
           ('e', 'Safety + evals', None, 590, 130, 150, 'risk'), ('c', 'Model card', 'release', 740, 130, 120, 'output')],
          [('b', 's'), ('s', 'p'), ('s', 'r'), ('p', 'e'), ('r', 'e'), ('e', 'c')],
          [('Base', 'The base model predicts text but does not follow instructions.', ['b'], []),
           ('SFT', 'Learn instruction-following from curated examples.', ['s'], ['b>s']),
           ('Preferences and rewards', 'DPO or RLHF shape preferences; verifiers reward correct reasoning.', ['p', 'r'], ['s>p', 's>r']),
           ('Safety, evals, card', 'Red-team, evaluate and document before release.', ['e', 'c'], ['p>e', 'r>e', 'e>c'])], w=820),
  ex_title='the DPO loss and a card',
  example='''| Policy shift vs reference | DPO loss | Margin |
| --- | --- | --- |
| 0 (identical) | 0.693 | 0.0 |
| 2 | 0.513 | 0.4 |
| 5 | 0.313 | 1.0 |

Training a three-option policy with DPO moved almost all probability to “Refer the customer to the official fee schedule.” The notebook then prints a model card with intended use, out-of-scope uses (credit decisions, investment advice), evaluations and limits.''',
  nb=NB + '13-8-post-training-dpo-and-model-card.ipynb', nb_min=15, nb_title='Post-training: DPO by hand, then a model card',
  nb_text='You will compute the DPO loss, train a tiny policy with it and print a model card. Then vary beta and add fairness and version history to the card.',
  mistakes=[('SFT on unverified data.', 'confident wrong answers.', 'curate and verify instruction data.'),
            ('Safety tuning without over-refusal checks.', 'a model that refuses normal requests.', 'measure both under- and over-refusal.'),
            ('No model card.', 'a model nobody can validate.', 'write the card as part of release.')],
  uc=dict(finance=[('Refusal policy for advice', 'A bank’s assistant must not give personalized investment advice.', 'Preference pairs taught it to explain products neutrally and refer customers to licensed advisers; the card lists investment advice as out of scope.', 'Over-tuned refusals block legitimate product questions.')],
          healthcare=[('Clinician-reviewed preferences', 'A clinical assistant needed to escalate urgent symptoms reliably.', 'Clinicians ranked responses; DPO training favored escalation; the card documents the evaluation set and limits.', 'Preference data from few reviewers can encode their individual habits.')]),
  comparison=ct(['SFT', 'DPO', 'RLHF (reward model + RL)', 'RL with verifiable rewards'], [
      ('Data', ['Demonstrations', 'Preference pairs', 'Preferences → reward model', 'Checkable problems'], True),
      ('Complexity', ['Low', 'Low', 'High', 'Medium'], False),
      ('Best for', ['Format, instruction following', 'Preferences, style, safety', 'Nuanced preferences at scale', 'Math, code, reasoning'], True)],
      'Most pipelines combine several: SFT first, then preference and reward-based stages.'),
  quiz=[('What does a base model do without post-training?', ['Follows instructions', 'Continues text', 'Refuses everything', 'Nothing'], 1, 'Post-training adds instruction following.'),
        ('What does DPO compare against?', ['A frozen reference model', 'A human', 'A tokenizer', 'Nothing'], 0, 'Relative preference vs the reference.'),
        ('What is the DPO loss when policy equals reference?', ['0', '0.693 (log 2)', '1', 'Infinity'], 1, 'No margin yet.'),
        ('What are verifiable rewards good for?', ['Tone', 'Math, code and reasoning', 'Tokenization', 'Memory'], 1, 'Answers can be checked.'),
        ('Which belongs in a model card?', ['Marketing slogans', 'Intended use, data, evals, limits, owner', 'Source code', 'GPU serials'], 1, 'The validation document.')],
  takeaways=['SFT, preferences, verifiable rewards, safety.', 'DPO: prefer chosen vs reference.', 'Ship a model card.'],
  deeper='data for each stage, RL methods, safety evaluation and card templates',
  deeper_md='''### Data

SFT sets are small compared with pretraining (thousands to millions of examples) but must be high quality; preference data comes from people, AI judges or both; verifiable-reward data needs problems with checkable answers (unit tests, exact math).

### Reinforcement learning methods

PPO-based RLHF trains a reward model then optimizes the policy against it; group-relative methods (GRPO and successors) compare several sampled answers per prompt; DPO and its variants avoid a separate reward model. Reasoning models rely heavily on RL with verifiable rewards (17.6).

### Safety evaluation

Measure harmful-compliance rates, over-refusal, jailbreak robustness and domain-specific risks; red-team with internal and external testers.

### Model and system cards

Model cards describe the model; system cards describe the deployed system around it (tools, guardrails, monitoring). Regulated firms keep both with version history, linked to validation reports (Phase 15).'''),

W('13.9', 'Evaluating a Base Model', ['evaluation', 'perplexity', 'benchmarks', 'contamination'], ['13.6', '7.6'],
  level='Advanced', minutes=15, hands=20,
  summary='How to evaluate a newly trained base model: held-out perplexity, log-likelihood scoring of benchmarks, few-shot evaluation, domain suites, contamination checks, and comparing fairly against open baselines.',
  objectives=['Measure and compare perplexity correctly', 'Score multiple-choice benchmarks by log-likelihood', 'Detect benchmark contamination', 'Compare against baselines fairly'],
  minute=['Base models are judged by **held-out perplexity** and by **benchmarks** scored by log-likelihood or few-shot prompting.',
          'Perplexity is only comparable across models that share a **tokenizer** and test text.',
          'Check **contamination**: benchmark text in the training data makes scores meaningless.'],
  why="A new model is only worth its cost if it beats the open models you could have used. Model-risk teams will ask how it was evaluated, on what data and against which baselines; contaminated or cherry-picked benchmarks are a common reason vendor claims fail validation.",
  idea='''### What to measure

| Measure | How | Watch out for |
| --- | --- | --- |
| **Perplexity** | exp(average next-token loss) on held-out text | Only comparable with the same tokenizer |
| **Multiple choice** | Score each option by log-likelihood; pick the best | Normalize by length |
| **Few-shot generation** | Prompt with examples; check the output | Prompt sensitivity |
| **Domain suites** | Your own tasks, held out by document | Leakage from training data |
| **Contamination** | n-gram overlap of benchmarks with training data | Paraphrased copies |

### Fair comparison

Same evaluation harness, prompts and number of shots for all models; report uncertainty; include open baselines of similar size and compute.

Step through an evaluation.''',
  flow=fd('Evaluating a base model',
          [('m', 'Checkpoint', None, 90, 130, 130, 'model'), ('p', 'Perplexity', 'held-out domains', 280, 50, 170, 'process'),
           ('b', 'Benchmarks', 'log-likelihood', 280, 130, 160, 'process'), ('d', 'Domain suite', 'your tasks', 280, 215, 160, 'process'),
           ('c', 'Contamination', 'overlap check', 500, 130, 160, 'risk'), ('r', 'Report', 'vs baselines', 700, 130, 140, 'output')],
          [('m', 'p'), ('m', 'b'), ('m', 'd'), ('p', 'c'), ('b', 'c'), ('d', 'c'), ('c', 'r')],
          [('Checkpoint', 'Evaluate checkpoints throughout training, not only at the end.', ['m'], []),
           ('Three views', 'Perplexity, standard benchmarks and your own domain tasks.', ['p', 'b', 'd'], ['m>p', 'm>b', 'm>d']),
           ('Check contamination', 'Scores on leaked items prove memory, not ability.', ['c'], ['p>c', 'b>c', 'd>c']),
           ('Report fairly', 'Same harness and prompts for every model, with uncertainty.', ['r'], ['c>r'])], w=820),
  ex_title='two tiny models',
  example='''| Model | Training perplexity | Held-out perplexity | Multiple choice |
| --- | --- | --- | --- |
| Small (1 layer) | 8.25 | **14.26** | **3/3** |
| Bigger (2 layers) | 4.30 | 23.22 | 2/3 |

The bigger model fits training text better but generalizes worse: it overfit. And two of the three questions overlap **100%** with training text (the third, 13%), so even the small model’s perfect score mostly measures memory.''',
  nb=NB + '13-9-evaluating-a-base-model.ipynb', nb_min=20, nb_title='Evaluate a base model',
  nb_text='You will measure perplexity, score multiple-choice questions by log-likelihood and check them for contamination. Then write questions that are not in the training text.',
  mistakes=[('Comparing perplexity across tokenizers.', 'meaningless rankings.', 'compare on tasks, or use bits per byte.'),
            ('Skipping contamination checks.', 'inflated scores.', 'check overlap and keep private held-out sets.'),
            ('Different prompts per model.', 'unfair comparisons.', 'one harness, one prompt set.')],
  uc=dict(finance=[('Validating a vendor’s domain model', 'A vendor claimed its finance model beat open models.', 'Validators reran a public harness with identical prompts, added a private held-out set and checked overlap with the vendor’s disclosed data.', 'Without a private set, you cannot rule out contamination.')],
          healthcare=[('Clinical held-out by document', 'A clinical model scored well on notes from the same patients it trained on.', 'The team re-split by patient and by hospital site; scores dropped, giving a realistic estimate.', 'Splitting by sentence or note leaks patient-specific text.')]),
  comparison=ct(['Perplexity', 'Log-likelihood benchmarks', 'Domain tasks'], [
      ('Measures', ['Fit to text', 'Knowledge and reasoning (proxy)', 'What you care about'], True),
      ('Comparability', ['Same tokenizer only', 'Across models, same harness', 'Your models only'], False),
      ('Contamination risk', ['Medium', 'High (public)', 'Low if private'], True)],
      'Use all three; trust private domain tasks most.'),
  quiz=[('When is perplexity comparable between models?', ['Always', 'When they share a tokenizer and test text', 'Never', 'Only for MoE'], 1, 'Tokens differ otherwise.'),
        ('How are multiple-choice questions scored for base models?', ['Human vote', 'By the log-likelihood of each option', 'By length', 'Randomly'], 1, 'Pick the most likely.'),
        ('In the notebook, which model generalized better?', ['Bigger', 'Small', 'Equal', 'Neither'], 1, 'Lower held-out perplexity.'),
        ('What does 100% overlap with training data mean for a benchmark item?', ['It is hard', 'It measures memory, not ability', 'It is invalid code', 'Nothing'], 1, 'Contamination.'),
        ('What should differ between models in a fair comparison?', ['The prompts', 'Only the model', 'The harness', 'The test set'], 1, 'Everything else fixed.')],
  takeaways=['Perplexity, benchmarks, domain tasks.', 'Same harness for every model.', 'Check contamination; keep private sets.'],
  deeper='harnesses, length normalization, bits per byte and checkpoint evaluation',
  deeper_md='''### Harnesses

Open evaluation harnesses implement standard benchmarks with fixed prompts and scoring; use one version for all comparisons and record it.

### Normalization

Longer options get lower total log-likelihood; normalize by token or character count. **Bits per byte** (or per character) compares models with different tokenizers on the same text.

### Checkpoint evaluation

Evaluate small benchmark suites at regular checkpoints; plot them with held-out loss to spot plateaus and regressions early.

### Beyond base-model evals

Post-trained models need instruction-following, safety and task evaluations (7.6, 18.1).'''),

W('13.10', 'Inference Optimization', ['inference', 'kv-cache', 'quantization', 'speculative-decoding', 'serving'], ['4.3', '13.4'],
  level='Advanced', minutes=15, hands=15,
  summary='Making a model fast and cheap to serve: the KV cache and its memory, batching and paged attention, quantization to 8 and 4 bits, speculative decoding (draft models, EAGLE-3, multi-token prediction) and the serving engines that implement them.',
  objectives=['Explain what the KV cache saves and costs', 'Quantize weights and judge the error', 'Explain speculative decoding and estimate its speedup', 'Name the main serving engines and techniques'],
  minute=['Generation is sequential: each token needs a pass through the model. The **KV cache** avoids recomputing the prefix but uses a lot of memory.',
          '**Quantization** stores weights in 8 or 4 bits, cutting memory 2–4x versus BF16 at a small accuracy cost.',
          '**Speculative decoding** drafts several tokens cheaply and verifies them in one pass, often 2–3x faster with the same outputs.'],
  why="Inference is where most of a model’s lifetime cost goes. Doubling throughput halves the serving bill; cutting latency decides whether an agent feels usable to a call-center agent or clinician.",
  idea='''### The main techniques

| Technique | Saves | Costs |
| --- | --- | --- |
| **KV cache** | Recomputing past tokens | Memory per token per sequence |
| **Continuous batching + paged attention** | Idle GPU time; fragmented memory | Scheduler complexity |
| **Quantization** (8/4-bit weights; FP8, MXFP4) | Memory and bandwidth | Some accuracy, more at 4 bits and below |
| **Speculative decoding** | Sequential steps | A draft model or head; extra compute |
| **Prefix caching** | Repeated prompts (system prompts, RAG context) | Memory |

### Speculative decoding

A cheap draft proposes **k** tokens; the target model checks them all at once and keeps the accepted prefix plus one token of its own. With acceptance rate α, each target pass yields (1 − α^(k+1)) / (1 − α) tokens on average. The output distribution is unchanged.

Step through one round.''',
  flow=fd('One speculative decoding round',
          [('p', 'Prefix', 'KV cached', 90, 130, 130, 'data'), ('d', 'Draft', 'proposes k tokens', 270, 130, 170, 'model'),
           ('t', 'Target', 'verifies all k at once', 480, 130, 190, 'model'), ('a', 'Accept prefix', '+1 target token', 690, 60, 170, 'output'),
           ('r', 'Reject rest', 'discard', 690, 210, 130, 'risk')],
          [('p', 'd'), ('d', 't'), ('t', 'a'), ('t', 'r', ", dashed: true"), ('a', 'p', ", dashed: true, label: 'next round'")],
          [('Cached prefix', 'The KV cache holds attention keys and values for past tokens.', ['p'], []),
           ('Draft', 'A small model or head proposes several tokens quickly.', ['d'], ['p>d']),
           ('Verify in parallel', 'The target scores all drafted tokens in one pass.', ['t'], ['d>t']),
           ('Keep what matches', 'Accepted tokens are kept; the first rejection is replaced by the target’s own token.', ['a', 'r'], ['t>a', 't>r', 'a>p'])], w=820),
  ex_title='cache, quantization and speculation',
  example='''| Measure | Result |
| --- | --- |
| KV cache vs recompute (toy, 400 tokens) | **22x** faster |
| KV cache, one 32k-token sequence, 8B-class model (BF16) | 4.2 GB |
| 8-bit weights | 2x smaller than BF16, 0.66% output error |
| 4-bit weights | 4x smaller, 11.9% error on raw random weights |
| Speculative decoding, 80% acceptance, k = 8 | 4.33 tokens per target pass, **3.09x** speedup (formula) |

Real models quantize far better than random weights, thanks to calibration methods; always measure on your own tasks.''',
  nb=NB + '13-10-inference-optimization.ipynb', nb_min=15, nb_title='Make inference faster and cheaper',
  nb_text='You will time a KV cache, quantize weights to 8, 4 and 3 bits, and simulate speculative decoding. Then change the draft cost and the quantization group size.',
  mistakes=[('Ignoring KV-cache memory.', 'few concurrent users per GPU.', 'use GQA/MLA models, paged attention and cache quantization.'),
            ('Quantizing without task evals.', 'silent accuracy loss on your domain.', 'evaluate quantized models on your tasks.'),
            ('Speculation at large batch sizes without measuring.', 'no speedup, extra cost.', 'benchmark at your real load.')],
  uc=dict(finance=[('Faster agent responses for advisers', 'An adviser-assist agent felt slow on long RAG prompts.', 'Prefix caching for the shared system prompt and EAGLE-3 speculation cut median latency while outputs stayed identical.', 'Speculative gains shrink at high concurrency; size capacity on measured throughput.')],
          healthcare=[('4-bit model on hospital hardware', 'A hospital wanted an assistant on existing GPUs with limited memory.', '4-bit weights with calibration fit the model; clinical evals confirmed accuracy stayed within tolerance.', 'Quantization errors can concentrate on rare terms such as drug names.')]),
  comparison=ct(['Quantization', 'Speculative decoding', 'Batching and caching'], [
      ('Improves', ['Memory, bandwidth, cost', 'Latency per request', 'Throughput, cost'], True),
      ('Output changes', ['Slightly', 'None (distribution preserved)', 'None'], True),
      ('Main cost', ['Accuracy risk', 'Draft model/head, complexity', 'Memory, scheduling'], False)],
      'Combine all three; measure on your workload.'),
  quiz=[('What does the KV cache store?', ['Weights', 'Attention keys and values for past tokens', 'The tokenizer', 'Gradients'], 1, 'So the prefix is not recomputed.'),
        ('Roughly how much smaller are 4-bit weights than BF16?', ['2x', '4x', '8x', '16x'], 1, '16 ÷ 4.'),
        ('Does speculative decoding change the output distribution?', ['Yes', 'No', 'Only at temperature 0', 'Only for MoE'], 1, 'Verification preserves it.'),
        ('In the notebook, what speedup did 80% acceptance give at the best k?', ['1.2x', '1.9x', '3.1x', '10x'], 2, '4.33 tokens per pass.'),
        ('What does prefix caching help with?', ['Training', 'Repeated prompt prefixes', 'Tokenization', 'Evaluation'], 1, 'System prompts and shared context.')],
  takeaways=['Cache, batch, quantize, speculate.', 'Outputs: quantization changes them; speculation does not.', 'Measure on your load and tasks.'],
  deeper='serving engines, quantization formats, EAGLE-3 and multi-token prediction',
  deeper_md='''### Serving engines

vLLM and SGLang are the leading open engines (continuous batching, paged KV cache, prefix caching, speculative decoding); TensorRT-LLM and llama.cpp target NVIDIA GPUs and local hardware respectively.

### Quantization formats

Weight-only INT8/INT4 with group scales; FP8 for weights and activations on newer GPUs; 4-bit block formats such as MXFP4. Calibration-based methods (for example GPTQ- and AWQ-style) keep accuracy far better than naive rounding.

### EAGLE-3 and friends

EAGLE-style methods attach a small draft head that reads the target model’s internal hidden states, giving high acceptance without a separate model. Vertex AI reports about 2–3x decoding speedups with an EAGLE-3 head of 2–5% of the target’s size, and vLLM and SGLang both support EAGLE-3. Gains depend on batch size and workload, so benchmark at production load. Some models train **multi-token prediction** heads during pretraining, which can serve as built-in drafts.

**Sources:** [EAGLE-3 on Vertex AI](https://docs.cloud.google.com/vertex-ai/docs/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex) · [Speculative decoding in vLLM: a systematic study](https://arxiv.org/html/2601.11580) · [EAGLE3 with vLLM (Red Hat)](https://developers.redhat.com/articles/2025/07/01/fly-eagle3-fly-faster-inference-vllm-speculative-decoding)'''),

W('13.11', 'Small Language Models', ['slm', 'small-language-models', 'routing', 'edge'], ['3.7', '13.10'],
  level='Intermediate', minutes=12, hands=15,
  summary='What small language models are, why they matter (cost, latency, privacy, edge), which tasks they handle well, how to route between small and large models, and the 2026 SLM landscape.',
  objectives=['Define an SLM by deployability, not only size', 'Name tasks where SLMs match larger models', 'Route requests between an SLM and an LLM', 'Choose an SLM family for a use case'],
  minute=['A **small language model** (roughly under 10–15B parameters) is defined by where it can run: one GPU, a laptop, a phone.',
          'SLMs handle **classification, extraction, routing, summarization** and many agent sub-tasks at a fraction of the cost and latency.',
          'A common pattern is a **router**: the small model answers first and escalates to a large model when unsure.'],
  why="Many enterprise workloads are high-volume and narrow: classify a complaint, extract fields from a claim, route a ticket. Paying frontier-model prices for these wastes budget, and some must run on-premises or offline. SLMs make those workloads economical and private.",
  idea='''### Why small

| Benefit | Why it matters |
| --- | --- |
| Cost | Much cheaper per token to serve |
| Latency | Fast enough for real-time and interactive use |
| Privacy | Runs on your servers or the device |
| Offline and edge | Works without a network |
| Fine-tunable | Cheap to specialize on your data |

### Where they fall short

Broad world knowledge, long multi-step reasoning, very long context and open-ended agent planning still favor large models.

### Routing

Send each request to the small model; if its confidence (or a check) is below a threshold, escalate. The threshold trades accuracy against cost.

Step through a router.''',
  flow=fd('Small model first, escalate when unsure',
          [('r', 'Request', None, 90, 130, 120, 'data'), ('s', 'SLM', 'fast, cheap', 270, 130, 140, 'model'),
           ('c', 'Confident?', 'threshold', 450, 130, 150, 'decision'), ('o', 'Answer', None, 650, 50, 120, 'output'),
           ('l', 'LLM', 'escalate', 650, 210, 120, 'model')],
          [('r', 's'), ('s', 'c'), ('c', 'o', ", label: 'yes'"), ('c', 'l', ", label: 'no'"), ('l', 'o', ", dashed: true")],
          [('Every request', 'All traffic goes to the small model first.', ['r', 's'], ['r>s']),
           ('Check confidence', 'Confidence or a rule decides whether to trust the answer.', ['c'], ['s>c']),
           ('Answer or escalate', 'Confident answers return; the rest go to the large model.', ['o', 'l'], ['c>o', 'c>l', 'l>o'])]),
  ex_title='routing 5,000 requests',
  example='''| Policy | Accuracy | Cost per 1,000 | Avg latency | Escalated |
| --- | --- | --- | --- | --- |
| Small only | 75.2% | 0.20 | 0.15 s | 0% |
| Large only | 92.6% | 6.00 | 1.20 s | — |
| Route, threshold 0.8 | **88.1%** | **3.42** | — | 54% |
| Route, threshold 0.7 | 83.1% | 1.88 | 0.49 s | 28% |

The threshold is a business choice: at 0.8 the router keeps most of the large model’s accuracy for 57% of its cost.''',
  nb=NB + '13-11-slm-or-llm-router.ipynb', nb_min=15, nb_title='When is a small model enough?',
  nb_text='You will compare small, large and routed policies on a simulated workload and tune the threshold. Then make the workload harder and add a rule-based escalation.',
  mistakes=[('Choosing by parameter count alone.', 'a model that does not fit the target device.', 'test memory, latency and accuracy on the real hardware.'),
            ('Routing on uncalibrated confidence.', 'confident wrong answers pass through.', 'calibrate on labeled data; add rule-based escalations.'),
            ('SLMs for open-ended planning.', 'weak agents.', 'use SLMs for sub-tasks, LLMs for planning.')],
  uc=dict(finance=[('Complaint triage', 'A bank received hundreds of thousands of complaints a month to categorize for regulators.', 'A fine-tuned SLM classifies most; low-confidence and potentially regulated cases escalate to a larger model and then to analysts.', 'Misrouted regulated complaints carry penalties; escalate on category, not just confidence.')],
          healthcare=[('On-device documentation', 'Clinicians in rural clinics had unreliable connectivity.', 'A 4-bit SLM on a tablet drafts structured notes offline and syncs later.', 'On-device models must be updated and monitored like any other deployment.')]),
  comparison=ct(['SLM', 'LLM', 'Router (SLM → LLM)'], [
      ('Cost and latency', ['Low', 'High', 'Low on average'], True),
      ('Hard-case accuracy', ['Lower', 'Highest', 'Close to LLM'], True),
      ('Privacy / edge', ['Strong', 'Weaker', 'Depends on escalation path'], False),
      ('Complexity', ['Low', 'Low', 'Higher: thresholds, monitoring'], False)],
      'For high-volume, narrow workloads, route.'),
  quiz=[('How is an SLM best defined?', ['By brand', 'By where it can run', 'By training data', 'By price'], 1, 'Deployability.'),
        ('Which task suits an SLM well?', ['Open-ended research planning', 'Classifying complaints', 'Writing a novel', 'Long multi-step proofs'], 1, 'Narrow and high volume.'),
        ('What does a router escalate?', ['Everything', 'Low-confidence requests', 'Nothing', 'Only long prompts'], 1, 'Below the threshold.'),
        ('In the notebook, what accuracy did routing reach at threshold 0.8?', ['75.2%', '83.1%', '88.1%', '92.6%'], 2, 'At 57% of the large model’s cost.'),
        ('Why add rule-based escalation?', ['To save tokens', 'Some cases must escalate whatever the confidence', 'Speed', 'Compliance with tokenizers'], 1, 'For example, money movement.')],
  takeaways=['SLM = deployable small model.', 'Great for narrow, high-volume tasks.', 'Route and escalate.'],
  deeper='the 2026 SLM landscape, licences and benchmarking on your hardware',
  deeper_md='''### The 2026 landscape

Widely used open-weight small models in 2026 include Google’s Gemma 4 edge models (E2B and E4B, alongside larger 26B MoE and 31B dense sizes), Alibaba’s Qwen 3.5 small sizes, Hugging Face’s SmolLM3 (3B, with open weights, data mixture and training configs), and Microsoft’s Phi-4-mini (3.8B). Closed providers also offer “mini”, “lite” and small tiers. The landscape changes every few months; check current model cards.

### Licences

Most small open models use standard permissive licences, but some add use restrictions or attribution terms. Legal review is part of model selection.

### Benchmark on your hardware

Published benchmarks come from model cards; measure accuracy on your tasks, plus latency and memory on your target device and quantization level, before committing.

**Sources:** [Five tiny language models in 2026](https://ai.plainenglish.io/5-tiny-language-models-you-need-to-know-in-2026-part-2-cafb5b04a022) · [Best open-source SLMs (BentoML)](https://bentoml.com/blog/the-best-open-source-small-language-models) · [Small models released in 2026 (AIM)](https://analyticsindiamag.com/ai-features/from-alibaba-to-bharatgen-10-small-language-models-that-rivalled-llms-in-2026)'''),

W('13.12', 'Building SLMs', ['slm', 'distillation', 'pruning', 'quantization', 'edge'], ['13.11', '7.5'],
  level='Advanced', minutes=15, hands=20,
  summary='Three ways to make a small model from a large one, distillation, pruning and quantization, plus how to package and deploy small models to servers, laptops and phones.',
  objectives=['Distill a student from a teacher with soft labels', 'Prune by magnitude and explain why big models prune better', 'Quantize to 8 bits and measure size and accuracy', 'Plan an edge deployment'],
  minute=['**Distillation** trains a small student on a large teacher’s outputs; the teacher can label data you have no labels for.',
          '**Pruning** removes weights or whole structures; **quantization** stores the rest in fewer bits.',
          'Combine them, then deploy with an engine for your target: a server, a laptop or a phone.'],
  why="Edge and high-volume use cases in banking (branch devices, fraud checks) and healthcare (bedside, devices) need models that are small, fast and private. These techniques turn a capable large model into one that fits.",
  idea='''### The three techniques

| Technique | What it does | Typical gain |
| --- | --- | --- |
| **Distillation** | Student learns the teacher’s output distribution | Much smaller model, most of the quality |
| **Pruning** | Remove small weights, heads, layers or channels | Smaller and, if structured, faster |
| **Quantization** | Fewer bits per weight | 2–4x smaller than BF16 |

### Distillation details

Soft labels (the teacher’s probabilities at a temperature T) carry more information than hard labels. The teacher can label large amounts of **unlabeled** in-domain data.

### Edge deployment

Export to the target runtime (llama.cpp/GGUF, ONNX, Core ML, mobile runtimes), quantize, measure latency, memory and battery, and plan updates and monitoring.

Step through the pipeline.''',
  flow=fd('From a large model to a deployable SLM',
          [('t', 'Teacher', 'large, accurate', 90, 130, 140, 'model'), ('d', 'Distill', 'soft labels', 260, 130, 130, 'process'),
           ('p', 'Prune', 'remove weights', 410, 130, 130, 'process'), ('q', 'Quantize', '8 or 4 bits', 560, 130, 130, 'process'),
           ('e', 'Deploy', 'server · laptop · phone', 720, 130, 160, 'output')],
          [('t', 'd'), ('d', 'p'), ('p', 'q'), ('q', 'e')],
          [('Teacher', 'Start from a strong model, ideally fine-tuned for the task.', ['t'], []),
           ('Distill', 'Train a small student on the teacher’s soft labels over plenty of data.', ['d'], ['t>d']),
           ('Shrink further', 'Prune and quantize, checking accuracy after each step.', ['p', 'q'], ['d>p', 'p>q']),
           ('Deploy', 'Export to the runtime for your target and measure there.', ['e'], ['q>e'])]),
  ex_title='a 72x smaller student',
  example='''A 10-class routing task. The teacher had 20,000 labels; the student task has only 500 labels plus 4,500 unlabeled examples.

| Model | Parameters | Accuracy |
| --- | --- | --- |
| Teacher | 78,858 | 86.5% |
| Student, 500 labels only | 1,098 | 44.2% |
| **Student, distilled** | 1,098 | **86.6%** |
| Distilled student, int8 | — | 86.5% |

Pruning 70% of weights: teacher 80.4%, tiny student 21.4%. Big models prune well; small ones do not.''',
  nb=NB + '13-12-distill-prune-quantize.ipynb', nb_min=20, nb_title='Distill, prune and quantize a model',
  nb_text='You will distill a student using a teacher’s soft labels, prune both models and quantize the student. Then give the scratch student more labels and fine-tune a pruned model.',
  mistakes=[('Distilling from an untested teacher.', 'the student copies its errors.', 'evaluate and fine-tune the teacher first.'),
            ('Pruning an already tiny model.', 'collapse in accuracy.', 'prune large models; distill to small ones.'),
            ('Testing only on a server.', 'surprises on the device.', 'measure on the target hardware.')],
  uc=dict(finance=[('Fraud scoring at the card terminal', 'A card issuer wanted a language-based fraud signal on payment messages within strict latency.', 'A large model fine-tuned on labeled cases taught a small student on millions of unlabeled messages; the int8 student runs in the authorization path.', 'Students drift from the teacher as fraud changes; refresh both.')],
          healthcare=[('Bedside summarizer', 'A hospital needed note summaries on bedside devices without network access.', 'A distilled and 4-bit quantized model runs on the device, with summaries checked against a clinical eval set.', 'Device updates need change control and revalidation.')]),
  comparison=ct(['Distillation', 'Pruning', 'Quantization'], [
      ('Size reduction', ['Large (new architecture)', 'Moderate', '2–4x vs BF16'], True),
      ('Needs training', ['Yes', 'Usually fine-tuning', 'Calibration only'], False),
      ('Speedup', ['Large', 'Only if structured', 'Memory-bound speedups'], False),
      ('Main risk', ['Inherits teacher errors', 'Accuracy collapse', 'Rare-term errors'], True)],
      'Distill for big reductions; quantize almost always; prune large models.'),
  quiz=[('What does a distilled student learn from?', ['Only hard labels', 'The teacher’s probability distribution', 'Random noise', 'The tokenizer'], 1, 'Soft labels.'),
        ('Why can distillation use unlabeled data?', ['It cannot', 'The teacher provides the labels', 'Labels are optional in all training', 'Pruning adds labels'], 1, 'That is its advantage.'),
        ('In the notebook, what did the distilled student reach?', ['44.2%', '62.0%', '86.6%', '99%'], 2, 'Versus 44.2% from scratch.'),
        ('Which model tolerated 70% pruning better?', ['The tiny student', 'The larger teacher', 'Both equally', 'Neither'], 1, '80.4% vs 21.4%.'),
        ('Where should you measure an edge model’s latency?', ['On a server', 'On the target device', 'In a spreadsheet', 'Nowhere'], 1, 'Real hardware.')],
  takeaways=['Distill, prune, quantize.', 'Teachers label unlabeled data.', 'Measure on the target device.'],
  deeper='distillation variants, structured pruning, edge runtimes and updates',
  deeper_md='''### Distillation variants

Logit distillation (soft labels), sequence-level distillation (train on teacher-generated text, 13.7), feature distillation (match hidden states) and on-policy distillation (the student generates; the teacher scores).

### Structured pruning

Removing whole heads, channels or layers gives real speedups on standard hardware; unstructured sparsity needs special kernels. Pruning is usually followed by a short recovery fine-tune, sometimes with distillation from the unpruned model.

### Edge runtimes

llama.cpp with GGUF files for laptops and servers; ONNX Runtime across platforms; Core ML and other mobile runtimes for phones; vendor SDKs for NPUs. Each supports particular quantization formats.

### Updates and monitoring

Ship models with versions and rollback; collect anonymized quality signals; revalidate after every update, especially for regulated devices.'''),

W('13.13', 'LLM vs SLM Comparison', ['slm', 'llm', 'comparison', 'selection'], ['13.11', '13.12'],
  level='Intermediate', minutes=8, hands=10,
  summary='One table comparing frontier LLM APIs, self-hosted open LLMs, self-hosted SLMs and on-device SLMs on quality, cost, latency, deployment, control and best uses, with a method to filter and score them for your team.',
  objectives=['Read the LLM vs SLM matrix', 'Filter options by hard requirements', 'Score options with your own weights', 'Record a dated decision'],
  minute=['Four options cover most needs: **frontier API**, **self-hosted open LLM**, **self-hosted SLM** and **on-device SLM**.',
          '**Filter** on must-haves (weights you control, runs on-premises), then **score** with your weights.',
          'The answer differs by team: a research desk and a call center pick differently from the same table.'],
  why="Architecture boards need one page that compares model options with evidence and a clear method, instead of debates about favorite models.",
  idea='''### The matrix (December 2026)

| | Frontier LLM (API) | Open LLM 70B+ (self-host) | SLM 1–8B (self-host) | SLM on device (1–4B, 4-bit) |
| --- | --- | --- | --- | --- |
| **Quality** | Very high | High | Medium | Medium-low |
| **Cost** | High | Medium | Low | Very low |
| **Latency** | Slow | Medium | Fast | Fast |
| **Runs where** | Provider cloud | Your cloud | Your cloud or edge | Device |
| **Weights you control** | No | Yes | Yes | Yes |
| **Best for** | Broad reasoning, long context, agents | Private, complex tasks | Classification, extraction, routing, volume | Offline, private, latency-critical |

### Method

1. Filter on must-haves. 2. Score with your weights. 3. Prototype the top option with evals (18.1). 4. Record the decision with a date.

Step through the method.''',
  flow=fd('From matrix to decision',
          [('m', 'Matrix', 'four options', 100, 130, 140, 'data'), ('f', 'Filter', 'must-haves', 280, 130, 130, 'decision'),
           ('s', 'Score', 'your weights', 450, 130, 140, 'process'), ('p', 'Prototype', 'with evals', 630, 60, 150, 'model'),
           ('r', 'Record', 'dated decision', 630, 210, 150, 'output')],
          [('m', 'f'), ('f', 's'), ('s', 'p'), ('p', 'r')],
          [('Start from the matrix', 'Four options, six dimensions.', ['m'], []),
           ('Filter', 'Drop options that fail a hard requirement.', ['f'], ['m>f']),
           ('Score', 'Weight quality, cost and latency for your team.', ['s'], ['f>s']),
           ('Prove and record', 'Prototype, evaluate and write the decision down.', ['p', 'r'], ['s>p', 'p>r'])]),
  ex_title='two teams, one table',
  example='''| Filter or team | Result |
| --- | --- |
| Must control weights | Open LLM 70B+, SLM self-host, SLM on device |
| Must be fast | SLM self-host, SLM on device |
| Research desk (quality 0.7, cost 0.15, latency 0.15) | **Frontier LLM (API)** |
| Call-center routing (quality 0.3, cost 0.4, latency 0.3) | **SLM on device** |''',
  nb=NB + '13-13-llm-vs-slm-matrix.ipynb', nb_min=10, nb_title='LLM vs SLM: a decision matrix',
  nb_text='You will load the matrix, filter on must-haves and score options for two teams. Then add a fine-tuned SLM row.',
  mistakes=[('One model for every workload.', 'overpaying or underperforming.', 'choose per workload; route between models.'),
            ('Scores without weights.', 'unexplainable choices.', 'write the weights down.'),
            ('Undated matrices.', 'stale decisions.', 'date and review twice a year.')],
  uc=dict(finance=[('A model portfolio', 'A bank ran every use case on one frontier API.', 'Using the matrix, it moved classification and extraction to self-hosted SLMs and kept the API for research and complex agents.', 'Several models mean several validations; budget for model risk work.')],
          healthcare=[('Mixed deployment', 'A health system needed both offline bedside tools and complex research assistants.', 'On-device SLMs serve bedside documentation; a private open LLM serves research.', 'Different deployments need different monitoring.')]),
  comparison=ct(['Filter', 'Score', 'Prototype'], [
      ('Answers', ['What is possible?', 'What fits our priorities?', 'Does it work on our data?'], True),
      ('Input', ['Hard requirements', 'Weights', 'Evals'], False)],
      'Filter, score, prove.'),
  quiz=[('Which option gives you control of the weights?', ['Frontier API', 'Self-hosted open models and SLMs', 'None', 'Only on-device'], 1, 'Open weights.'),
        ('Which option fits offline use?', ['Frontier API', 'Open LLM in your cloud', 'SLM on device', 'None'], 2, 'Runs on the device.'),
        ('In the notebook, what did the call-center team choose?', ['Frontier LLM', 'Open LLM 70B+', 'SLM self-host', 'SLM on device'], 3, 'Cost and latency weighted.'),
        ('What comes after scoring?', ['Deploy everywhere', 'Prototype with evals', 'Stop', 'Buy GPUs'], 1, 'Prove it.'),
        ('Why date the matrix?', ['Tradition', 'Models and prices change quickly', 'Regulation requires dates', 'No reason'], 1, 'Review twice a year.')],
  takeaways=['Four options, six dimensions.', 'Filter, score, prove.', 'Choose per workload.'],
  deeper='notes behind the cells',
  deeper_md='''### Notes

- **Quality** ratings are relative and task-dependent; a fine-tuned SLM can beat a general LLM on a narrow task.
- **Cost** includes serving and operations, not only token prices.
- **On-device** quality depends on quantization; test the exact build.
- Combine with the routing pattern (13.11) and the Phase 12 framework matrix (12.9) for full architecture decisions.'''),

W('13.14', 'Case Study: Domain Model End to End', ['case-study', 'slm', 'pretraining', 'end-to-end'], ['13.2', '13.3', '13.6', '13.9'],
  level='Advanced', minutes=15, hands=25,
  summary='A blueprint for standing up a small domain-specific model end to end: framing, data, tokenizer, training, evaluation, post-training, deployment, governance and the gates between them, run in miniature in the notebook.',
  objectives=['Lay out the stages and gates of a domain-model project', 'Run each stage in miniature', 'Set ship gates before training', 'Document the result for review'],
  minute=['A domain model project runs through **frame → data → tokenizer → train → evaluate → post-train → deploy → govern**, with a **gate** between stages.',
          'Set the gates **before** training: held-out quality, memorization checks, task evals, safety and cost.',
          'The notebook runs the whole path in miniature, and its gates show why a passing perplexity check is not enough.'],
  why="A blueprint keeps a costly project honest: each stage produces evidence, and each gate can stop the project before more money is spent. It is also the structure model-risk reviewers expect.",
  idea='''### The blueprint

| Stage | Output | Gate |
| --- | --- | --- |
| **Frame** | Use case, baseline (best open model + RAG), budget | Clear gap the baseline cannot close |
| **Data** | Clean, deduplicated, licensed corpus with provenance | Legal and privacy sign-off |
| **Tokenizer** | Trained and frozen tokenizer | Fertility and round-trip checks |
| **Train** | Base model checkpoints | Held-out loss, no divergence |
| **Evaluate** | Benchmark, domain and contamination reports | Beats the baseline on domain tasks |
| **Post-train** | Instruction-tuned, safety-tuned model | Safety and refusal evals |
| **Deploy** | Quantized model on a serving engine | Latency, cost, load tests |
| **Govern** | Model card, monitoring, owner | Model-risk approval |

Step through it.''',
  flow=fd('A domain model project',
          [('f', 'Frame', 'gap vs baseline', 80, 130, 130, 'decision'), ('d', 'Data', 'clean + licensed', 230, 130, 130, 'data'),
           ('t', 'Tokenize + train', None, 390, 130, 160, 'model'), ('e', 'Evaluate', 'vs baseline', 550, 130, 130, 'process'),
           ('p', 'Post-train + deploy', None, 700, 60, 170, 'process'), ('g', 'Govern', 'card, monitor', 700, 210, 140, 'output')],
          [('f', 'd'), ('d', 't'), ('t', 'e'), ('e', 'p', ", label: 'gate'"), ('p', 'g'), ('e', 'd', ", dashed: true, label: 'fail'")],
          [('Frame', 'Prove the baseline cannot close the gap.', ['f'], []),
           ('Data and model', 'Build the corpus, tokenizer and base model.', ['d', 't'], ['f>d', 'd>t']),
           ('Evaluate', 'Beat the baseline on domain tasks, or go back to data.', ['e'], ['t>e', 'e>d']),
           ('Ship and govern', 'Post-train, deploy and document; monitor in production.', ['p', 'g'], ['e>p', 'p>g'])], w=820),
  ex_title='the whole path in miniature',
  example='''| Stage | Result |
| --- | --- |
| Data | 13 cleaned, deduplicated training lines; 3 held out by document |
| Tokenizer | Byte-level BPE, vocabulary 260 |
| Train | 135,172 parameters; held-out perplexity **11.8** (uniform guess 260) |
| Gates | Perplexity < 25% of uniform: **pass**; no verbatim training text: **pass** |
| Sample | “The borrower. The The lowerr matererateran” |

Both gates pass, yet the output is barely English. The lesson: perplexity and memorization checks are necessary but not sufficient; the real gate also needs task evals and a human read.''',
  nb=NB + '13-14-end-to-end-domain-slm.ipynb', nb_min=25, nb_title='A domain model, end to end (in miniature)',
  nb_text='You will clean data, train a tokenizer and a tiny model, apply ship gates and write a card. Then add a task-eval gate and try your own text.',
  mistakes=[('No baseline.', 'a costly model that open models already beat.', 'measure the best open model with RAG first.'),
            ('Gates set after results.', 'moving goalposts.', 'agree gates before training.'),
            ('Only automatic gates.', 'models that pass numbers but fail users.', 'include task evals and human review.')],
  uc=dict(finance=[('A filings-analysis model', 'An asset manager wanted a model that understood regulatory filings in several languages.', 'The blueprint’s first gate showed an open model with RAG met most needs; the team continued pretraining only for two under-served languages.', 'Skipping the baseline gate would have funded a full pretraining run.')],
          healthcare=[('A radiology-report model', 'A radiology group wanted a small model to draft reports.', 'The project followed the blueprint with a de-identified corpus, radiologist-built evals and a model card reviewed by the safety committee.', 'Drafts must always be reviewed and signed by a radiologist.')]),
  comparison=ct(['Gate', 'Evidence', 'Owner'], [
      ('Frame', ['Baseline results', 'Product + ML lead'], True),
      ('Data', ['Licences, privacy review', 'Legal, privacy'], False),
      ('Evaluate', ['Domain evals vs baseline', 'ML + domain experts'], True),
      ('Govern', ['Model card, validation', 'Model risk'], False)],
      'Every gate has evidence and an owner.'),
  quiz=[('What should the first gate prove?', ['GPUs are available', 'The baseline cannot close the gap', 'The tokenizer works', 'Nothing'], 1, 'Otherwise do not build.'),
        ('When should ship gates be set?', ['After results', 'Before training', 'Never', 'At launch'], 1, 'No moving goalposts.'),
        ('In the notebook, why was passing both gates not enough?', ['It was too slow', 'The output was barely English', 'It was too large', 'It used MoE'], 1, 'Gates were too weak.'),
        ('How were held-out lines chosen?', ['Random characters', 'By document (line)', 'From the training set', 'Not at all'], 1, 'Honest splits.'),
        ('Who approves the final gate in a bank?', ['The vendor', 'Model risk', 'Marketing', 'Nobody'], 1, 'Governance.')],
  takeaways=['Frame, data, train, evaluate, ship, govern.', 'Gates before training.', 'Numbers plus task evals plus people.'],
  deeper='staffing, timelines, budget lines and the review pack',
  deeper_md='''### Staffing

A small domain model needs data engineers, ML engineers for training and evaluation, an infrastructure owner, domain experts for evals, and legal, privacy and model-risk partners.

### Timeline (typical, small model)

Framing and baseline: weeks. Data: one to three months. Training and evaluation: weeks to months. Post-training and deployment: one to two months. Validation: depends on the regulator and risk tier.

### Budget lines

Data licensing and preparation; compute for proxies and the main run; evaluation; post-training; serving; people; and ongoing refresh.

### The review pack

Use case and baseline; data sheet with provenance; training configuration; evaluation reports with contamination checks; safety results; model card; monitoring plan; owner and change-control process.'''),

export const PHASES = [
 {
  "id": "0",
  "num": 0,
  "slug": "orientation",
  "name": "Program Orientation",
  "title": "Phase 0 — Program Orientation",
  "intro": "How the program works, which path fits you, and how job titles in the market map onto the nineteen phases.",
  "kind": "Orientation",
  "level": "Orientation",
  "prereq": [],
  "chapters": [
   {
    "id": "0.1",
    "title": "Welcome & How to Use This Knowledge Base",
    "tags": [],
    "hours": 1,
    "url": "../docs/orientation/0-1-welcome",
    "summary": "Regenesis Learn is a continuously growing, GitHub-hosted knowledge base that teaches working professionals AI from first principles through advanced Agentic AI. It isn't a course you finish once — chapters are added and revised on an ongoing basis (see the **Recently Added / Updated** page), and the site is designed to be read non-linearly.",
    "published": true
   },
   {
    "id": "0.2",
    "title": "Learning Paths & Personas",
    "tags": [],
    "hours": 1,
    "url": "../docs/orientation/0-2-learning-paths-personas",
    "summary": "All nineteen phases live on the same site, but almost nobody should read them front-to-back. Pick the path that matches where you're starting from — each phase's index page also states its prerequisites explicitly, so if you arrive mid-curriculum you know what to backfill.",
    "published": true
   },
   {
    "id": "0.3",
    "title": "AI Roles in the Market: Definitions, Responsibilities & Your Curriculum Path",
    "tags": [],
    "hours": 1,
    "url": "../docs/orientation/0-3-ai-roles-in-the-market",
    "summary": "A market map of the fifteen major AI/agentic job roles as of 2026 — from Data Scientist through Multi-Agent Systems Architect through AI Governance Specialist — so you can go from **\"what job am I aiming for\"** straight to **\"which chapters do I actually need\"** without reading all nineteen phases to find out. For each role: what they actually do day to day, which curriculum phases are core vs. supplementary, and which industry certifications are worth pursuing.",
    "published": true
   },
   {
    "id": "0.4",
    "title": "Prerequisites Self-Assessment",
    "tags": [],
    "hours": 1,
    "url": "../docs/orientation/0-4-prerequisites-self-assessment",
    "summary": "A quick, honest checklist to figure out where to enter the curriculum. You don't need to check every box in a section to start there — these are meant to catch the case where you'd be lost on page one of a phase, not to gatekeep.",
    "published": true
   },
   {
    "id": "0.5",
    "title": "Glossary & Notation Conventions",
    "tags": [],
    "hours": 1,
    "url": "../docs/orientation/0-5-glossary-notation-conventions",
    "summary": "A living reference for terms and notation used consistently across the site. Individual chapters don't redefine these — they link back here.",
    "published": true
   },
   {
    "id": "0.6",
    "title": "The Content Standard, Explained to Learners",
    "tags": [],
    "hours": 1,
    "url": "../docs/orientation/0-6-content-standard-explained",
    "summary": "Every live chapter (Phases 1 to 12) follows one learner-first template, so you always know where to look. The chapters are written to be useful in one minute and complete in twenty. Planned phases (13 to 17) will use the same template when they are written.",
    "published": true
   }
  ]
 },
 {
  "id": "1",
  "num": 1,
  "slug": "ai-ml-foundations",
  "name": "AI & ML Foundations",
  "title": "Phase 1 — AI & Machine Learning Foundations",
  "intro": "The building blocks: what AI/ML actually is, the classical algorithm landscape, evaluation metrics, and the math and data-pipeline foundations every later phase assumes.",
  "kind": "Full 7-section",
  "level": "Beginner",
  "prereq": [
   0
  ],
  "chapters": [
   {
    "id": "1.1",
    "title": "What Is Artificial Intelligence? History, AI Winters, Narrow vs. General AI",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-1-what-is-ai",
    "summary": "What AI is, why its definition keeps moving, how six eras and two AI winters got us to today, and why every system you can use today is still narrow AI.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#5"
   },
   {
    "id": "1.2",
    "title": "A Taxonomy of AI: Rule-Based, Machine Learning, Deep Learning, Generative, and Agentic",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-2-taxonomy-of-ai",
    "summary": "The five kinds of AI — rule-based, machine learning, deep learning, generative and agentic — what makes each one different, and how real systems stack them together.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#12"
   },
   {
    "id": "1.3",
    "title": "Machine Learning Foundations: Supervised, Unsupervised, and Reinforcement Learning",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-3-ml-foundations",
    "summary": "The three ways a machine learns — from labeled examples, from unlabeled data, and from rewards — what feedback each one gets, and when to use which.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#19"
   },
   {
    "id": "1.4",
    "title": "Core ML Concepts: Features, Train/Validation/Test, Bias-Variance, and Overfitting",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-4-core-ml-concepts",
    "summary": "Why a model is graded on data it has never seen, how to split data into training, validation and test sets, and how to spot and fix overfitting and underfitting.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#27"
   },
   {
    "id": "1.5",
    "title": "Classical ML Algorithms Landscape: A Comparison",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-5-classical-ml-algorithms",
    "summary": "How the main classical algorithms think — linear and logistic regression, decision trees, ensembles, k-nearest neighbors, SVM and Naive Bayes — and how to pick one for a real problem.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#36"
   },
   {
    "id": "1.6",
    "title": "Evaluation Metrics: Accuracy, Precision/Recall, F1, ROC-AUC, and RMSE",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-6-evaluation-metrics",
    "summary": "How to measure whether a model is any good: the confusion matrix, why accuracy misleads on rare events, precision versus recall, F1, ROC-AUC, and RMSE and MAE for numbers.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#44"
   },
   {
    "id": "1.7",
    "title": "Data Foundations: Pipelines, Feature Engineering, and Data Quality",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-7-data-foundations",
    "summary": "Why most ML problems are data problems: how a data pipeline works, how to clean data and build features, the four dimensions of data quality, and how to avoid training-serving skew.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#53"
   },
   {
    "id": "1.8",
    "title": "Math Refresher for AI: Linear Algebra, Probability, Statistics, and Optimization",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-8-math-refresher",
    "summary": "The four kinds of math behind machine learning — linear algebra, probability, statistics and optimization — each explained with a small worked example you can check by hand.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#62"
   },
   {
    "id": "1.9",
    "title": "Ethics & Responsible AI Foundations: Bias, Fairness, and Explainability",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-9-ethics-responsible-ai",
    "summary": "Where bias enters an ML system, the main ways to define fairness and why they conflict, how explanations work, and how to audit a model before and after it ships.",
    "published": true,
    "interactiveUrl": "../decks/phase-1-ai-ml-foundations.html#70"
   }
  ]
 },
 {
  "id": "2",
  "num": 2,
  "slug": "deep-learning-foundations",
  "name": "Deep Learning Foundations",
  "title": "Phase 2 — Deep Learning Foundations",
  "intro": "From the perceptron to the Transformer: neural network mechanics, optimization, and the architectures every modern LLM is built on.",
  "kind": "Full 7-section",
  "level": "Beginner",
  "prereq": [
   1
  ],
  "chapters": [
   {
    "id": "2.1",
    "title": "Neural Networks 101: From Perceptron to MLP",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-1-neural-networks-101",
    "summary": "How a neural network works: the perceptron, why one neuron cannot solve XOR, how hidden layers and activation functions bend the decision boundary, and the forward pass worked by hand.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#4"
   },
   {
    "id": "2.2",
    "title": "Backpropagation & Optimization: How Networks Actually Learn",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-2-backpropagation-optimization",
    "summary": "How networks learn: the loss, backpropagation as the chain rule run backwards, one gradient step worked by hand, SGD versus momentum versus Adam, vanishing gradients and learning-rate choices.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#11"
   },
   {
    "id": "2.3",
    "title": "Convolutional Neural Networks: Architecture & Use Cases",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-3-convolutional-neural-networks",
    "summary": "How convolutional neural networks see: filters that slide across an image, feature maps, pooling, parameter sharing, the edge-to-object hierarchy, and residual connections.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#18"
   },
   {
    "id": "2.4",
    "title": "Sequence Models Before Transformers: RNN, LSTM, GRU",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-4-sequence-models-rnn-lstm-gru",
    "summary": "How networks handle sequences before Transformers: the recurrent hidden state, why plain RNNs forget, how LSTM and GRU gates keep memory alive, and where they still fit.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#25"
   },
   {
    "id": "2.5",
    "title": "The Transformer Architecture: A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/deep-learning-foundations/2-5-transformer-architecture",
    "summary": "How the Transformer works: self-attention as a soft lookup, queries, keys and values, multi-head attention, positional encoding, masking, the encoder and decoder, and the quadratic cost of long inputs.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#31"
   },
   {
    "id": "2.6",
    "title": "Transfer Learning & the Pretrain-Then-Adapt Paradigm",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-6-transfer-learning-pretrain-then-adapt",
    "summary": "Why modern AI starts from pretrained models: feature extraction versus fine-tuning, when each works best, catastrophic forgetting, and the pretrain-then-adapt pattern behind today's vision and language models.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#39"
   },
   {
    "id": "2.7",
    "title": "Deep Learning Frameworks Compared: PyTorch, TensorFlow, and JAX",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-7-deep-learning-frameworks-compared",
    "summary": "What deep learning frameworks actually do — automatic differentiation, GPU tensors and ready-made layers — and how PyTorch, TensorFlow and JAX differ in style, deployment and speed.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#45"
   },
   {
    "id": "2.8",
    "title": "Hardware for AI: GPUs, TPUs, and Training vs. Inference Compute Economics",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-8-hardware-for-ai-gpus-tpus-compute-economics",
    "summary": "Why AI runs on GPUs and TPUs, compute-bound versus memory-bound work, mixed precision and quantization, and how to estimate training and inference cost with simple rules of thumb.",
    "published": true,
    "interactiveUrl": "../decks/phase-2-deep-learning-foundations.html#51"
   }
  ]
 },
 {
  "id": "3",
  "num": 3,
  "slug": "nlp-llm-foundations",
  "name": "NLP & Language Model Foundations",
  "title": "Phase 3 — NLP & Language Model Foundations",
  "intro": "How raw text becomes tokens, embeddings, and eventually the LLM landscape you're choosing a base model from today.",
  "kind": "Full 7-section",
  "level": "Beginner",
  "prereq": [
   2
  ],
  "chapters": [
   {
    "id": "3.1",
    "title": "NLP Fundamentals: Tokenization, Embeddings, Vector Semantics",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-1-nlp-fundamentals-tokenization-embeddings-vector-semantics",
    "summary": "How text becomes numbers: tokenization, vocabularies and token IDs, why IDs and one-hot vectors carry no meaning, and how learned embeddings put similar words close together so similarity becomes geometry.",
    "published": true,
    "interactiveUrl": "../decks/phase-3-nlp-llm-foundations.html#4"
   },
   {
    "id": "3.2",
    "title": "From Word2Vec to Contextual Embeddings (BERT-Era Shift)",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-2-word2vec-to-contextual-embeddings-bert-era-shift",
    "summary": "How embeddings are trained and why one vector per word was not enough: Word2Vec's predict-the-neighbors trick, the 'bank' problem of static embeddings, and how ELMo and BERT compute a fresh vector for every use of a word.",
    "published": true,
    "interactiveUrl": "../decks/phase-3-nlp-llm-foundations.html#10"
   },
   {
    "id": "3.3",
    "title": "Language Modeling Objectives: Causal LM vs. Masked LM vs. Seq2Seq",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-3-language-modeling-objectives-causal-masked-seq2seq",
    "summary": "The three training objectives behind every language model: causal (predict the next token), masked (fill in the blanks) and sequence-to-sequence (read one text, write another), what each model is allowed to see, and what each ends up good at.",
    "published": true,
    "interactiveUrl": "../decks/phase-3-nlp-llm-foundations.html#16"
   },
   {
    "id": "3.4",
    "title": "Evolution of LLMs: GPT / BERT / T5 Families, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-4-evolution-of-llms-gpt-bert-t5-families-compared",
    "summary": "The three model families built on the three objectives: decoder-only GPT, encoder-only BERT and encoder-decoder T5/BART, how each evolved, what each can and cannot do, and how to pick one for a task.",
    "published": true,
    "interactiveUrl": "../decks/phase-3-nlp-llm-foundations.html#22"
   },
   {
    "id": "3.5",
    "title": "Tokenizers Deep Dive: BPE, WordPiece, SentencePiece",
    "tags": [],
    "hours": 4,
    "url": "../docs/nlp-llm-foundations/3-5-tokenizers-deep-dive-bpe-wordpiece-sentencepiece",
    "summary": "How subword tokenizers build their vocabularies: byte pair encoding, WordPiece and SentencePiece (Unigram), the trade-off between vocabulary size and sequence length, and why rare words and other languages cost more tokens.",
    "published": true,
    "interactiveUrl": "../decks/phase-3-nlp-llm-foundations.html#28"
   },
   {
    "id": "3.6",
    "title": "Scaling Laws & Emergent Abilities",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-6-scaling-laws-emergent-abilities",
    "summary": "How model quality grows with size, data and compute: Kaplan's power laws, Chinchilla's compute-optimal correction, why many 2026 models train past it, and whether 'emergent abilities' are real or an artifact of how we measure.",
    "published": true,
    "interactiveUrl": "../decks/phase-3-nlp-llm-foundations.html#35"
   },
   {
    "id": "3.7",
    "title": "The 2026 Model Landscape: Open vs. Closed, Size Classes, Choosing a Base Model",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-7-2026-model-landscape-open-vs-closed-size-classes-choosing-a-base-model",
    "summary": "How to choose a base model in 2026: open-weight versus closed API models, what 'open' licenses really allow, frontier, mid-size and small size classes, and a requirements-first process that weighs compliance, quality, cost and team skills together.",
    "published": true,
    "interactiveUrl": "../decks/phase-3-nlp-llm-foundations.html#41"
   }
  ]
 },
 {
  "id": "4",
  "num": 4,
  "slug": "generative-ai-foundations",
  "name": "Generative AI Foundations",
  "title": "Phase 4 — Generative AI Foundations",
  "intro": "Generative vs. discriminative modeling, decoding strategies, multimodal generation, and the responsible-GenAI baseline every later phase builds on.",
  "kind": "Full 7-section",
  "level": "Beginner",
  "prereq": [
   3
  ],
  "chapters": [
   {
    "id": "4.1",
    "title": "What Is Generative AI? Generative vs. Discriminative Models",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-1-what-is-generative-ai-generative-vs-discriminative-models",
    "summary": "What makes a model generative: discriminative models learn to label, generative models learn how the data is spread so they can create new examples; explicit versus implicit density, mode collapse, and the trilemma of quality, diversity and speed.",
    "published": true,
    "interactiveUrl": "../decks/phase-4-generative-ai-foundations.html#4"
   },
   {
    "id": "4.2",
    "title": "Generative Model Families Compared: LLMs, Diffusion Models, GANs, VAEs",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-2-generative-model-families-compared-llms-diffusion-gans-vaes",
    "summary": "The four families behind today's generative AI: autoregressive models, GANs, VAEs and diffusion models, how each one generates, and how they trade off sample quality, diversity and speed.",
    "published": true,
    "interactiveUrl": "../decks/phase-4-generative-ai-foundations.html#9"
   },
   {
    "id": "4.3",
    "title": "How LLMs Generate Text: Decoding Strategies",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-3-how-llms-generate-text-decoding-strategies",
    "summary": "How a language model turns next-token probabilities into text: greedy decoding and beam search, temperature, top-k and top-p sampling, why the most likely text is often repetitive, and how speculative decoding speeds generation without changing the output.",
    "published": true,
    "interactiveUrl": "../decks/phase-4-generative-ai-foundations.html#14"
   },
   {
    "id": "4.4",
    "title": "Multimodal Generative AI: Text-to-Image, Text-to-Video, Speech",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-4-multimodal-generative-ai-text-to-image-text-to-video-speech",
    "summary": "How generative AI goes beyond text: text-to-image diffusion with cross-attention and classifier-free guidance, text-to-video as diffusion over space and time, and token-based speech generation, plus the new risks each brings.",
    "published": true,
    "interactiveUrl": "../decks/phase-4-generative-ai-foundations.html#20"
   },
   {
    "id": "4.5",
    "title": "Context Windows, Memory Limits & Cost/Latency Trade-offs",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-5-context-windows-memory-limits-cost-latency-tradeoffs",
    "summary": "What a context window is and what long context really costs: quadratic attention in prefill, the KV cache in decode, grouped-query attention and FlashAttention, information lost in the middle, and why retrieval often beats stuffing everything in.",
    "published": true,
    "interactiveUrl": "../decks/phase-4-generative-ai-foundations.html#25"
   },
   {
    "id": "4.6",
    "title": "Hallucination: Causes, Types, and Mitigation Strategies (Primer)",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-6-hallucination-causes-types-mitigation-strategies-primer",
    "summary": "Why language models state false things with confidence: intrinsic versus extrinsic hallucination, the statistical floor from rare facts, how right-or-wrong grading rewards guessing, and how self-consistency, grounding and verification reduce the risk.",
    "published": true,
    "interactiveUrl": "../decks/phase-4-generative-ai-foundations.html#31"
   },
   {
    "id": "4.7",
    "title": "Responsible GenAI: Content Safety, Watermarking, Provenance",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-7-responsible-genai-content-safety-watermarking-provenance",
    "summary": "Three layers of responsible generative AI: content safety through red-teaming and moderation classifiers, watermarking that hides a detectable signal in generated content, and provenance records such as C2PA, with what each can and cannot do.",
    "published": true,
    "interactiveUrl": "../decks/phase-4-generative-ai-foundations.html#37"
   }
  ]
 },
 {
  "id": "5",
  "num": 5,
  "slug": "prompt-engineering",
  "name": "Prompt Engineering & LLM Apps",
  "title": "Phase 5 — Prompt Engineering & LLM Application Development",
  "intro": "From zero-shot prompting through schema-enforced structured outputs to your first production LLM app architecture.",
  "kind": "Full 7-section",
  "level": "Intermediate",
  "prereq": [
   4
  ],
  "chapters": [
   {
    "id": "5.1",
    "title": "Prompting Fundamentals: Zero-Shot, Few-Shot, Instruction Following",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-1-prompting-fundamentals-zero-shot-few-shot-instruction-following",
    "summary": "How to communicate a task to a language model without changing its weights: zero-shot and few-shot prompting, why instruction tuning made zero-shot work, and how example choice and order bias the answers.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#4"
   },
   {
    "id": "5.2",
    "title": "Advanced Prompting Patterns: Chain-of-Thought, Self-Consistency, Tree-of-Thought",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-2-advanced-prompting-patterns-chain-of-thought-self-consistency-tree-of-thought",
    "summary": "Prompting patterns for multi-step reasoning: chain-of-thought, zero-shot 'think step by step', self-consistency voting and tree-of-thought search, when each helps, and what it costs.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#9"
   },
   {
    "id": "5.3",
    "title": "Structured Outputs & Tool/Function Calling, the Basics",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-3-structured-outputs-tool-function-calling-basics",
    "summary": "How to get machine-readable output and let models use your functions: why prompted JSON fails, native structured outputs, the tool-calling loop where your code runs the function, and why valid output still needs checking.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#14"
   },
   {
    "id": "5.4",
    "title": "Structured Output Enforcement & Constrained Decoding, Deep Dive",
    "tags": [
     "v3"
    ],
    "hours": 4,
    "url": "../docs/prompt-engineering/5-4-structured-output-enforcement-constrained-decoding-deep-dive",
    "summary": "How constrained decoding guarantees output format: compiling a schema or regular expression into a grammar, masking every disallowed token at each step, the token-boundary and compile-time pitfalls, and why a format guarantee is not a value guarantee.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#19"
   },
   {
    "id": "5.5",
    "title": "System Prompts, Guardrails & Prompt-Injection Defense",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-5-system-prompts-guardrails-prompt-injection-defense",
    "summary": "How system prompts set behavior, why prompt injection lets untrusted text act as instructions, how indirect injection hides in documents and web pages, and the layered defenses: instruction hierarchy, detection, separation and least privilege.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#24"
   },
   {
    "id": "5.6",
    "title": "Prompt Optimization & Evaluation (Versioning, A/B Testing Prompts)",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-6-prompt-optimization-evaluation-versioning-ab-testing",
    "summary": "How to treat prompts like code: versioning, golden test sets, choosing graders including LLM-as-judge and its biases, testing whether a change is real, sizing A/B tests, and automatic prompt optimization.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#29"
   },
   {
    "id": "5.7",
    "title": "Architecture Patterns for Your First LLM App",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-7-architecture-patterns-for-your-first-llm-app",
    "summary": "The layers around a model call in a real LLM application: orchestration, caching, a gateway with fallback, retries, streaming, validation and observability, with the cost and reliability each one buys.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#34"
   },
   {
    "id": "5.8",
    "title": "Prompting vs. Fine-Tuning vs. RAG, A Decision Framework",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-8-prompting-vs-fine-tuning-vs-rag-decision-framework",
    "summary": "How to choose between prompting, retrieval-augmented generation and fine-tuning: what problem each solves, why knowledge belongs in retrieval and behavior in fine-tuning, and how cost changes with volume.",
    "published": true,
    "interactiveUrl": "../decks/phase-5-prompt-engineering.html#39"
   }
  ]
 },
 {
  "id": "6",
  "num": 6,
  "slug": "rag-knowledge-systems",
  "name": "RAG & Knowledge Systems",
  "title": "Phase 6 — Retrieval-Augmented Generation & Knowledge Systems",
  "intro": "Grounding LLMs in real knowledge: vector search, RAG architecture, GraphRAG, semantic caching, and Google Cloud's Open Knowledge Format.",
  "kind": "Full 7-section",
  "level": "Intermediate",
  "prereq": [
   5
  ],
  "chapters": [
   {
    "id": "6.1",
    "title": "Why RAG? The Limits of Parametric Knowledge",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-1-why-rag-limits-of-parametric-knowledge",
    "summary": "Why language models need retrieval: knowledge in the weights is uneven, frozen at training time, untraceable and hard to update, and how retrieval-augmented generation adds a second memory you can update, cite and control.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#4"
   },
   {
    "id": "6.2",
    "title": "Embeddings & Vector Search Foundations",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-2-embeddings-vector-search-foundations",
    "summary": "How semantic search works: embeddings place similar text close together, similarity measures compare them, and approximate nearest-neighbor indexes such as IVF and HNSW trade a little recall for a lot of speed.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#28"
   },
   {
    "id": "6.3",
    "title": "Vector Databases Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-3-vector-databases-compared",
    "summary": "What a vector database adds around an index: updates, metadata filtering, multi-tenancy, hybrid search and operations; how to size memory, when compression costs recall, and how to choose between libraries, extensions and managed services.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#37"
   },
   {
    "id": "6.4",
    "title": "RAG Architecture Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/rag-knowledge-systems/6-4-rag-architecture-deep-dive",
    "summary": "The full RAG pipeline: ingestion and parsing, chunking that keeps facts with their conditions, keyword, dense and hybrid retrieval, reranking, and grounded generation with citations.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#11"
   },
   {
    "id": "6.5",
    "title": "Advanced RAG Patterns",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-5-advanced-rag-patterns",
    "summary": "Patterns that go beyond one search: query rewriting and multi-query fusion, reranking, corrective and self-reflective RAG, hierarchical summaries, GraphRAG and agentic retrieval, and when each is worth its cost.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#77"
   },
   {
    "id": "6.6",
    "title": "Knowledge Graphs + LLMs",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-6-knowledge-graphs-and-llms",
    "summary": "How knowledge graphs complement retrieval: entities and relationships as explicit structure, multi-hop questions answered by traversal with an auditable path, entity resolution, and using LLMs to build and query graphs.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#81"
   },
   {
    "id": "6.7",
    "title": "Caching Infrastructure for GenAI & Agents",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-7-caching-infrastructure-for-genai-and-agents",
    "summary": "Three layers of caching for LLM and RAG systems: provider prompt (prefix) caching, exact-match response caching and semantic caching, how to tune a semantic cache's threshold, and what must never be cached.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#106"
   },
   {
    "id": "6.8",
    "title": "Evaluating RAG Systems: Retrieval Metrics, Faithfulness, RAGAS",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-8-evaluating-rag-systems",
    "summary": "How to measure a RAG system: retrieval metrics (recall, precision, MRR, nDCG), generation metrics (faithfulness, answer relevance, context precision and recall), frameworks such as RAGAS, and building evaluation sets that catch regressions.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#94"
   },
   {
    "id": "6.9",
    "title": "RAG Reference Architecture Blueprint",
    "tags": [],
    "hours": 4,
    "url": "../docs/rag-knowledge-systems/6-9-rag-reference-architecture-blueprint",
    "summary": "A production RAG blueprint: ingestion and indexing pipelines, the online query path, evaluation-gated releases, observability, security and governance, with latency and cost budgets for each stage.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#104"
   },
   {
    "id": "6.10",
    "title": "Open Knowledge Format (OKF): A Portable, Agent-Readable Knowledge Standard",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-10-open-knowledge-format",
    "summary": "The Open Knowledge Format: organizational knowledge as a directory of markdown files with YAML front matter and links, why a shared format removes custom connectors, how to validate and filter a bundle before ingestion, and what OKF leaves out.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html#11"
   },
   {
    "id": "6.11",
    "title": "Interactive Course: RAG from Zero to Production Architecture",
    "tags": [
     "RAG",
     "Interactive",
     "Course"
    ],
    "hours": 6,
    "url": "../docs/rag-knowledge-systems/6-11-interactive-course-rag-zero-to-production",
    "summary": "A 176-slide interactive course that walks the whole RAG stack in 18 modules, from ingestion to production, security and forward deployed engineering, with a diagram on every slide and the top five production anti-patterns for every module.",
    "published": true,
    "interactiveUrl": "../decks/rag-full-course.html"
   }
  ]
 },
 {
  "id": "7",
  "num": 7,
  "slug": "finetuning-alignment",
  "name": "Fine-Tuning & Alignment",
  "title": "Phase 7 — Fine-Tuning, Alignment & Model Customization",
  "intro": "When to fine-tune instead of prompt or retrieve, and how to do it — PEFT, RLHF/DPO, distillation, and deployment.",
  "kind": "Full 7-section",
  "level": "Intermediate",
  "prereq": [
   5
  ],
  "chapters": [
   {
    "id": "7.1",
    "title": "When to Fine-Tune vs. Prompt vs. RAG: A Decision Framework",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-1-fine-tune-vs-prompt-vs-rag-decision-framework",
    "summary": "When fine-tuning is the right tool: the knowledge-versus-behavior test, why facts belong in retrieval, what fine-tuning reliably changes, and how volume and prompt length decide whether it pays.",
    "published": true,
    "interactiveUrl": "../decks/phase-7-finetuning-alignment.html#4"
   },
   {
    "id": "7.2",
    "title": "Full Fine-Tuning vs. Parameter-Efficient Fine-Tuning, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-2-full-fine-tuning-vs-peft-compared",
    "summary": "How fine-tuning is done in practice: full fine-tuning versus parameter-efficient methods, how LoRA learns a small low-rank update, QLoRA on quantized models, and serving many adapters on one base model.",
    "published": true,
    "interactiveUrl": "../decks/phase-7-finetuning-alignment.html#9"
   },
   {
    "id": "7.3",
    "title": "Alignment Techniques Deep Dive: Instruction Tuning, RLHF, RLAIF, DPO",
    "tags": [],
    "hours": 4,
    "url": "../docs/finetuning-alignment/7-3-alignment-techniques-deep-dive",
    "summary": "How models are taught to behave as people want: instruction tuning, reinforcement learning from human feedback with a reward model, AI feedback (RLAIF and constitutions), and direct preference optimization that learns from preference pairs without a reward model.",
    "published": true,
    "interactiveUrl": "../decks/phase-7-finetuning-alignment.html#14"
   },
   {
    "id": "7.4",
    "title": "Domain Adaptation & Continual Pretraining",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-4-domain-adaptation-continual-pretraining",
    "summary": "Adapting a model to a specialist domain or keeping it current: domain-adaptive and task-adaptive pretraining, catastrophic forgetting, replay and other ways to keep old skills, and when retrieval is the cheaper answer.",
    "published": true,
    "interactiveUrl": "../decks/phase-7-finetuning-alignment.html#19"
   },
   {
    "id": "7.5",
    "title": "Model Compression: Distillation, Quantization, Pruning",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-5-model-compression-distillation-quantization-pruning",
    "summary": "Making models smaller and cheaper to run: quantization to fewer bits, pruning unimportant weights, and distillation into a small student, with where each one breaks and how to combine them.",
    "published": true,
    "interactiveUrl": "../decks/phase-7-finetuning-alignment.html#24"
   },
   {
    "id": "7.6",
    "title": "Evaluating & Benchmarking Fine-Tuned Models",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-6-evaluating-benchmarking-fine-tuned-models",
    "summary": "How to tell whether a fine-tune really improved things: target-task metrics, general-capability and safety regressions, confidence intervals, contamination checks, LLM-as-judge biases and human evaluation.",
    "published": true,
    "interactiveUrl": "../decks/phase-7-finetuning-alignment.html#29"
   },
   {
    "id": "7.7",
    "title": "Deployment Considerations for Custom Models",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-7-deployment-considerations-for-custom-models",
    "summary": "Getting a fine-tuned model safely into production: merged models versus many adapters on one base, shadow and canary rollouts, monitoring for drift and regressions, versioning and rollback.",
    "published": true,
    "interactiveUrl": "../decks/phase-7-finetuning-alignment.html#34"
   }
  ]
 },
 {
  "id": "8",
  "num": 8,
  "slug": "agents-foundations",
  "name": "AI Agents: Foundations",
  "title": "Phase 8 — AI Agents: Foundations",
  "intro": "What an agent actually is, the agent loop, tool use, memory, context engineering, and agent UX — the flagship phase most Practitioners come for.",
  "kind": "Full 7-section",
  "level": "Intermediate",
  "prereq": [
   5
  ],
  "chapters": [
   {
    "id": "8.1",
    "title": "What Is an \\\"Agent\\\"? From Classical AI Agents to LLM Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-1-what-is-an-agent-classical-ai-to-llm-agents",
    "summary": "What an agent is: something that senses an environment and acts on it toward a goal, in a loop. The classical PEAS definition, the agent types from reflex to learning, and what an LLM changes (and does not).",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#4"
   },
   {
    "id": "8.2",
    "title": "Anatomy of an LLM Agent: Perception, Reasoning, Memory, Action, Tools",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-2-anatomy-of-an-llm-agent-perception-reasoning-memory-action-tools",
    "summary": "The five parts inside an LLM agent: perception builds the context, reasoning (the LLM) decides, memory keeps what must outlive one call, action turns a decision into a specific call, and tools carry it out.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#9"
   },
   {
    "id": "8.3",
    "title": "The Agent Loop: Plan, Act, Observe, Reflect (ReAct and Beyond)",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-3-the-agent-loop-plan-act-observe-reflect-react-and-beyond",
    "summary": "The agent loop: plan the next step, act, observe the result, and reflect after a failure. How ReAct interleaves reasoning and tool use, why one reasoning pass cannot handle multi-step tasks, and how to stop honestly.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#14"
   },
   {
    "id": "8.4",
    "title": "Tool Use and Function Calling: A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/agents-foundations/8-4-tool-use-and-function-calling-deep-dive",
    "summary": "How agents use tools safely: a tool definition with a name, description and schema; structured calls instead of parsed prose; validation before execution; sending errors back so the model can correct itself; and parallel calls.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#19"
   },
   {
    "id": "8.5",
    "title": "Memory Systems for Agents: A Comparative Deep Dive",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-5-memory-systems-for-agents-compared",
    "summary": "How agents remember beyond one context window: working, episodic, semantic and procedural memory; write and retrieval policies; MemGPT and Generative Agents; and how stale or conflicting memories go wrong.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#24"
   },
   {
    "id": "8.6",
    "title": "Context Engineering for Agents",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/agents-foundations/8-6-context-engineering-for-agents",
    "summary": "Context engineering: choosing what goes into an agent’s limited context at each step. System prompts at the right altitude, tools as context, just-in-time retrieval, and compaction, notes and sub-agents for long tasks.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#29"
   },
   {
    "id": "8.7",
    "title": "Planning and Reasoning Strategies for Agents: A Comparative Map",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-7-planning-and-reasoning-strategies-for-agents",
    "summary": "A map of agent planning strategies on two axes: how far ahead the agent commits (step by step vs a full plan) and the shape of reasoning (chain, tree, graph). Plan-and-execute, re-planning and how to choose by cost and reliability.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#34"
   },
   {
    "id": "8.8",
    "title": "Terminology Untangled: Agent vs. Workflow vs. Assistant vs. Copilot vs. Chatbot",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-8-terminology-untangled-agent-workflow-assistant-copilot-chatbot",
    "summary": "Agent, workflow, assistant, copilot, chatbot: two questions that separate them. Who decides the next step at runtime (code or the model), and how much the system does on its own (answers, suggests, or acts).",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#39"
   },
   {
    "id": "8.9",
    "title": "Conversational and Agent UX Design",
    "tags": [
     "v5"
    ],
    "hours": 3,
    "url": "../docs/agents-foundations/8-9-conversational-and-agent-ux-design",
    "summary": "Designing how people experience agents: setting expectations before the first message, showing status by how long work takes, confirming only risky actions, handling mistakes, and remembering without surprising the user.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#44"
   },
   {
    "id": "8.10",
    "title": "Single-Agent Reference Architecture Blueprint",
    "tags": [],
    "hours": 4,
    "url": "../docs/agents-foundations/8-10-single-agent-reference-architecture-blueprint",
    "summary": "The single-agent blueprint: input guardrails, context and memory, a planning loop with validated tools, confirmation for risky actions, output checks, and logging, assembled into one system and traced end to end.",
    "published": true,
    "interactiveUrl": "../decks/phase-8-agents-foundations.html#49"
   }
  ]
 },
 {
  "id": "9",
  "num": 9,
  "slug": "agentic-frameworks-landscape",
  "name": "Agentic Frameworks Landscape",
  "title": "Phase 9 — Agentic Frameworks Landscape",
  "intro": "A high-level, breadth-first survey of orchestration frameworks, cloud-native agent builders, and the protocol layer — before the site goes deep in Phase 12.",
  "kind": "Survey",
  "level": "Intermediate",
  "prereq": [
   8
  ],
  "chapters": [
   {
    "id": "9.1",
    "title": "Why an Ecosystem Landscape Chapter? How to Read This Phase",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-1-why-an-ecosystem-landscape-chapter-how-to-read-this-phase",
    "summary": "How to read the agent ecosystem: three families (frameworks you import, cloud platforms someone else runs, protocols that let parts talk), what each covers of the single-agent blueprint, and what always stays yours.",
    "published": true,
    "interactiveUrl": "../decks/phase-9-agentic-frameworks-landscape.html#4"
   },
   {
    "id": "9.2",
    "title": "Orchestration Frameworks at a Glance",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-2-orchestration-frameworks-at-a-glance",
    "summary": "Four orchestration frameworks and the idea behind each: LangGraph’s explicit graph, CrewAI’s role-based crews, Microsoft Agent Framework (successor to AutoGen and Semantic Kernel) and the OpenAI Agents SDK’s few primitives with handoffs.",
    "published": true,
    "interactiveUrl": "../decks/phase-9-agentic-frameworks-landscape.html#9"
   },
   {
    "id": "9.3",
    "title": "Cloud-Native Agent Builders at a Glance",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-3-cloud-native-agent-builders-at-a-glance",
    "summary": "The three hyperscaler agent platforms: Amazon Bedrock AgentCore, Microsoft Foundry Agent Service and Google’s Gemini Enterprise Agent Platform (formerly Vertex AI). What a managed platform includes and how its costs compare with running a framework yourself.",
    "published": true,
    "interactiveUrl": "../decks/phase-9-agentic-frameworks-landscape.html#14"
   },
   {
    "id": "9.4",
    "title": "Protocol Layer at a Glance: MCP and A2A in One Page",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page",
    "summary": "The two agent protocols: MCP connects an AI application to tools and data; A2A connects independently built agents to each other. How each works in outline, and why both now sit under the Agentic AI Foundation.",
    "published": true,
    "interactiveUrl": "../decks/phase-9-agentic-frameworks-landscape.html#19"
   },
   {
    "id": "9.5",
    "title": "Open-Source vs. Managed/Proprietary Frameworks: High-Level Trade-offs",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-5-open-source-vs-managed-proprietary-frameworks-hl-trade-offs",
    "summary": "Two separate axes for every framework and platform: open or proprietary code, and self-run or managed operations. The trade-offs that follow (cost model, customization ceiling, switching cost) and how an adapter layer reduces lock-in.",
    "published": true,
    "interactiveUrl": "../decks/phase-9-agentic-frameworks-landscape.html#24"
   },
   {
    "id": "9.6",
    "title": "How to Pick a Starting Framework for Your First Project",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-6-how-to-pick-a-starting-framework-for-your-first-project",
    "summary": "Four questions to choose a starting framework or platform: which cloud you are committed to, which model vendor you build on, whether the first project needs several agents, and whether you are standardized on Microsoft’s stack.",
    "published": true,
    "interactiveUrl": "../decks/phase-9-agentic-frameworks-landscape.html#29"
   },
   {
    "id": "9.7",
    "title": "Landscape Comparison Table",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-7-landscape-comparison-table",
    "summary": "One reference table for the whole phase: every framework, platform and protocol named, who governs it, what changed recently, and where the course goes deeper.",
    "published": true,
    "interactiveUrl": "../decks/phase-9-agentic-frameworks-landscape.html#34"
   }
  ]
 },
 {
  "id": "10",
  "num": 10,
  "slug": "agentic-architectures",
  "name": "Agentic Architectures & Patterns",
  "title": "Phase 10 — Agentic AI Architectures & Design Patterns",
  "intro": "The four core agentic design patterns, hybrid deterministic/non-deterministic orchestration, sandboxing, autonomy levels, and reference architectures.",
  "kind": "Full 7-section",
  "level": "Advanced",
  "prereq": [
   8,
   9
  ],
  "chapters": [
   {
    "id": "10.1",
    "title": "The Four Core Agentic Design Patterns",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-1-the-four-core-agentic-design-patterns",
    "summary": "Andrew Ng’s four agentic design patterns (reflection, tool use, planning and multi-agent collaboration), what each one fixes, and why they compound when combined.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#4"
   },
   {
    "id": "10.2",
    "title": "Reactive vs. Deliberative vs. Hybrid Agent Architectures",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-2-reactive-vs-deliberative-vs-hybrid-agent-architectures",
    "summary": "Three ways to structure an agent’s control: reactive (fast rules, no world model), deliberative (model the world and plan) and hybrid (both, in layers). Where the ideas came from in robotics and how they map onto LLM agents.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#9"
   },
   {
    "id": "10.3",
    "title": "State-Machine & Graph-Based Agent Orchestration",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-3-state-machine-and-graph-based-agent-orchestration",
    "summary": "Orchestrating agents as state machines and graphs: nodes, conditional edges, cycles and shared state; checkpointing so a run can pause for a person and resume; and how LangGraph and AWS Step Functions implement the idea.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#14"
   },
   {
    "id": "10.4",
    "title": "Hybrid Deterministic / Non-Deterministic Orchestration",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-4-hybrid-deterministic-non-deterministic-orchestration",
    "summary": "Deciding, step by step, what to hard-code and what to hand to the model: a deterministic scaffold with non-deterministic islands, a checklist for each step, the failure modes at both extremes, and how to test the result.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#19"
   },
   {
    "id": "10.5",
    "title": "Agent Sandboxing & Code Execution Environments",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-5-agent-sandboxing-and-code-execution-environments",
    "summary": "Why agents that run code need a sandbox, and four ways to build one: OS containers, gVisor, Firecracker microVMs and WebAssembly. What each boundary stops, where it fails, and how production systems combine them.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#24"
   },
   {
    "id": "10.6",
    "title": "Human-in-the-Loop Patterns: Approval Gates, Escalation, and Oversight",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-6-human-in-the-loop-patterns",
    "summary": "Three ways people stay in control of agents: approval gates (a rule always pauses), escalation (the agent asks when unsure) and oversight (after-the-fact review that tunes the other two). Thresholds, timeouts and what to log.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#29"
   },
   {
    "id": "10.7",
    "title": "Error Handling, Self-Correction & Guardrails in Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-7-error-handling-self-correction-and-guardrails-in-agents",
    "summary": "Keeping failures from reaching users: a taxonomy of agent errors, retries with exponential backoff and jitter, schema validation and constrained decoding, validation-driven self-correction, and guardrail frameworks such as NeMo Guardrails and Llama Guard.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#34"
   },
   {
    "id": "10.8",
    "title": "Agent Autonomy Levels (L0-L5 Framework), Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-8-agent-autonomy-levels-l0-l5-framework-compared",
    "summary": "Autonomy levels L0 to L5 for agents, borrowed from SAE J3016 for cars: how much of a task the agent does before a person signs off. The two knobs that set the level, mixed-level systems, and the risks of over- and under-claiming.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#39"
   },
   {
    "id": "10.9",
    "title": "Cost, Latency & Reliability Engineering for Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-9-cost-latency-and-reliability-engineering-for-agents",
    "summary": "Engineering agents to a budget: token and cost accounting across a loop, latency budgets, prompt and semantic caching, model routing and cascades, batching, and reliability with percentiles, SLOs and error budgets.",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#44"
   },
   {
    "id": "10.10",
    "title": "Reference Architectures: RAG Agent, Tool-Using Agent, and Autonomous Research Agent",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-architectures/10-10-reference-architectures-rag-tool-using-and-autonomous-research-agents",
    "summary": "Three reference architectures that put Phase 10 together: a RAG agent (retrieve, grade, generate, check), a tool-using agent (route, validate, gate by action class, retry, execute) and an autonomous research agent (plan, search, reflect, report, under a budget).",
    "published": true,
    "interactiveUrl": "../decks/phase-10-agentic-architectures.html#49"
   }
  ]
 },
 {
  "id": "11",
  "num": 11,
  "slug": "multi-agent-systems",
  "name": "Multi-Agent Systems",
  "title": "Phase 11 — Multi-Agent Systems & Orchestration",
  "intro": "Why and how to decompose work across multiple agents: topologies, communication protocols, coordination, and shared state.",
  "kind": "Full 7-section",
  "level": "Advanced",
  "prereq": [
   10
  ],
  "chapters": [
   {
    "id": "11.1",
    "title": "Why Multi-Agent? Decomposition, Specialization, and Parallelism",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-1-why-multi-agent-decomposition-specialization-parallelism",
    "summary": "When to split one agent into several: the three justifications (decomposition, specialization, parallelism), what splitting costs (coordination, token multiplication, drift), and a decision procedure to check before building.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#4"
   },
   {
    "id": "11.2",
    "title": "Multi-Agent Topologies, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-2-multi-agent-topologies-compared",
    "summary": "Five ways to wire agents together (hierarchical, pipeline, mesh, debate and voting, blackboard), how their communication links grow, how each fails, and how they combine.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#9"
   },
   {
    "id": "11.3",
    "title": "Agent Communication Protocols and Message Passing",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-3-agent-communication-protocols-and-message-passing",
    "summary": "What agents actually send each other: structured versus natural-language payloads, synchronous versus asynchronous timing, message envelopes (correlation IDs, deadlines, idempotency keys), MCP and A2A one level deeper, and common failures.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#14"
   },
   {
    "id": "11.4",
    "title": "Role Design & Prompt Specialization for Sub-Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-4-role-design-and-prompt-specialization-for-sub-agents",
    "summary": "Designing sub-agent roles: the system prompt as the role, its four parts (scope, tools, output format, boundaries), what personas do and don’t achieve, role drift and scope creep, the orchestrator’s different prompt, and scaling effort.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#19"
   },
   {
    "id": "11.5",
    "title": "Coordination, Consensus & Conflict Resolution Among Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-5-coordination-consensus-and-conflict-resolution-among-agents",
    "summary": "Keeping several agents from colliding and resolving their disagreements: locks, leases and turn-taking; voting, quorums and weights; debate and judges; why agreement is not correctness; and escalation rules for splits.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#24"
   },
   {
    "id": "11.6",
    "title": "Shared Memory & State Management Across Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-6-shared-memory-and-state-management-across-agents",
    "summary": "When agents share state: the lost-update problem, pessimistic locks, optimistic version checks, merge functions and reducers, when stale reads are fine, and how working memory, shared state and long-term memory differ.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#29"
   },
   {
    "id": "11.7",
    "title": "Multi-Agent Orchestration Frameworks, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-7-multi-agent-orchestration-frameworks-compared",
    "summary": "How LangGraph, CrewAI, Microsoft Agent Framework and the OpenAI Agents SDK handle the five multi-agent dimensions from this phase: topology, communication, roles, consensus and shared state. What each ships and the gaps they share.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#34"
   },
   {
    "id": "11.8",
    "title": "Multi-Agent Reference Architecture Blueprints",
    "tags": [],
    "hours": 4,
    "url": "../docs/multi-agent-systems/11-8-multi-agent-reference-architecture-blueprints",
    "summary": "Three multi-agent blueprints that combine this phase’s choices: a hierarchical regulatory-filing compiler with a synchronous join, an adverse-media adjudicator using debate and a judge, and a case-capacity ledger handling shared-state contention.",
    "published": true,
    "interactiveUrl": "../decks/phase-11-multi-agent-systems.html#39"
   }
  ]
 },
 {
  "id": "12",
  "num": 12,
  "slug": "agentic-frameworks-protocols-deep-dive",
  "name": "Frameworks & Protocols (Deep Dive)",
  "title": "Phase 12 — Agentic AI Tooling, Frameworks & Protocols (Deep Dive)",
  "intro": "The Phase 9 landscape survey, now with implementation depth: LangGraph, CrewAI, AutoGen, MCP, A2A, and the wider tool ecosystem.",
  "kind": "Full 7-section",
  "level": "Advanced",
  "prereq": [
   9,
   10
  ],
  "chapters": [
   {
    "id": "12.1",
    "title": "Framework Landscape Recap & Selection Criteria",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-1-framework-landscape-recap-and-selection-criteria",
    "summary": "Choosing an agent framework you can defend: maturity and release-health signals, ecosystem and governance, total cost of ownership, regulated-industry requirements, and a reproducible weighted scorecard.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#4"
   },
   {
    "id": "12.2",
    "title": "LangChain & LangGraph: A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-2-langchain-and-langgraph-deep-dive",
    "summary": "LangGraph as a durable agent runtime: typed state and reducers, nodes and conditional edges, checkpointers, interrupts for human approval, and how LangChain 1.0 agents and middleware sit on top.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#10"
   },
   {
    "id": "12.3",
    "title": "CrewAI: A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-3-crewai-deep-dive",
    "summary": "CrewAI’s two building blocks: Crews (role-based agents that collaborate on tasks) and Flows (event-driven, stateful control with start, listen and router steps), how they combine, and how to make crews reviewable.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#15"
   },
   {
    "id": "12.4",
    "title": "Microsoft Agent Framework (AutoGen & Semantic Kernel): A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-4-microsoft-agent-framework-autogen-semantic-kernel-deep-dive",
    "summary": "Microsoft Agent Framework, the successor to AutoGen and Semantic Kernel: agents, graph-based workflows with conditional edges, checkpointing, middleware, multi-agent orchestration patterns, declarative YAML, and MCP and A2A support.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#20"
   },
   {
    "id": "12.5",
    "title": "OpenAI Agents SDK & Responses API: A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-5-openai-agents-sdk-and-responses-api-deep-dive",
    "summary": "OpenAI’s agent stack after the Assistants API: the Responses API, and the Agents SDK’s small set of primitives (agents, tools, handoffs and agents-as-tools, guardrails, sessions, tracing), plus its 2026 harness and sandbox agents.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#25"
   },
   {
    "id": "12.6",
    "title": "Model Context Protocol (MCP): Deep Dive & Architecture",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-6-model-context-protocol-mcp-deep-dive-and-architecture",
    "summary": "MCP in depth: hosts, clients and servers; tools, resources and prompts; transports and authorization; the 2026-07-28 stateless revision; and how to secure and operate MCP servers in an enterprise.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#30"
   },
   {
    "id": "12.7",
    "title": "Agent-to-Agent (A2A) Protocols & Interoperability Standards",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-7-agent-to-agent-a2a-protocols-and-interoperability-standards",
    "summary": "A2A v1.0 in depth: agent cards for discovery and trust, tasks and their states, messages and artifacts, streaming and push notifications, transports and security, and how A2A fits with MCP, payments extensions and the Agentic AI Foundation.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#35"
   },
   {
    "id": "12.8",
    "title": "The Wider Tool Ecosystem: Vector Stores, Orchestration, Observability",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-8-the-wider-tool-ecosystem-vector-stores-orchestration-observability",
    "summary": "The layers around an agent framework: vector stores and retrieval, durable execution and workflow engines, model and MCP gateways, and observability with OpenTelemetry GenAI conventions and tools such as Langfuse, Phoenix and Datadog.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#40"
   },
   {
    "id": "12.9",
    "title": "Framework Comparison Matrix",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-frameworks-protocols-deep-dive/12-9-framework-comparison-matrix",
    "summary": "One dated matrix for Phase 12: LangGraph, CrewAI, Microsoft Agent Framework and the OpenAI Agents SDK compared on control flow, durability, human approval, MCP and A2A support, tracing, licensing and managed options.",
    "published": true,
    "interactiveUrl": "../decks/phase-12-frameworks-protocols-deep-dive.html#45"
   }
  ]
 },
 {
  "id": "13",
  "num": 13,
  "slug": "build-your-own-llm-and-slm",
  "name": "Build Your Own LLM / SLM",
  "title": "Phase 13 — Building Your Own Language Models: LLMs & SLMs",
  "intro": "An optional, advanced infrastructure track: pretraining data pipelines, distributed training, synthetic data, inference optimization, and SLMs — for readers who need to build, not just fine-tune, a model.",
  "kind": "Advanced track",
  "level": "Expert",
  "prereq": [
   2,
   7
  ],
  "chapters": [
   {
    "id": "13.1",
    "title": "Why Build Your Own Model? Build vs Buy vs Fine-Tune",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-1-why-build-your-own-model-build-vs-buy-vs-fine-tune",
    "summary": "When training your own language model is worth it, and when buying an API or adapting an open model is better: the deciding questions, a three-year cost comparison, and the ladder from prompting to pretraining.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#4"
   },
   {
    "id": "13.2",
    "title": "Pretraining Data Pipelines",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-2-pretraining-data-pipelines",
    "summary": "How raw text becomes pretraining data: collection and licensing, extraction, deduplication (exact and MinHash), quality filtering, personal-data scrubbing, mixing and provenance, with today’s open datasets as reference points.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#9"
   },
   {
    "id": "13.3",
    "title": "Tokenizer Design & Training for a New Model",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-3-tokenizer-design-and-training-for-a-new-model",
    "summary": "Designing and training a tokenizer for a new model: byte-level BPE, vocabulary size trade-offs, domain fertility, number and whitespace handling, special tokens, and why a tokenizer is effectively permanent once training starts.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#14"
   },
   {
    "id": "13.4",
    "title": "Architecture Choices: Dense vs Mixture-of-Experts",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-4-model-architecture-design-choices-dense-vs-moe",
    "summary": "The main architecture choices for a new model, focusing on dense versus mixture-of-experts: total versus active parameters, routers and load balancing, memory versus compute, and the attention and normalization choices that come with them.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#19"
   },
   {
    "id": "13.5",
    "title": "Distributed Training Infrastructure",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-5-distributed-training-infrastructure",
    "summary": "How large models are trained across many GPUs: memory per parameter, data parallelism, ZeRO and FSDP sharding, tensor, pipeline and expert parallelism, networking, checkpointing and failure handling.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#24"
   },
   {
    "id": "13.6",
    "title": "The Pretraining Run: Compute, Hyperparameters & Curriculum",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-6-the-pretraining-run-curriculum-hyperparameters-compute-budgeting",
    "summary": "Planning and running pretraining: compute budgets with 6ND, compute-optimal versus over-trained models, learning-rate schedules, batch size, data curricula and annealing, and monitoring a run for divergence and overfitting.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#29"
   },
   {
    "id": "13.7",
    "title": "Synthetic Data Generation & Data Distillation",
    "tags": [
     "v3/v4"
    ],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-7-synthetic-data-generation-and-data-distillation",
    "summary": "Generating training data with models: teacher-generated examples, verification and filtering, diversity, deduplication and decontamination, data distillation from larger models, licence terms and the risks of training on model output.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#34"
   },
   {
    "id": "13.8",
    "title": "Post-Training Your Base Model: SFT, DPO & Model Cards",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-8-post-training-your-base-model-sft-rlhf-dpo-recap-and-model-cards",
    "summary": "Turning a base model into a usable one: supervised fine-tuning, preference optimization (RLHF, DPO and verifier-based reinforcement learning), safety training, and documenting the result in a model card.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#39"
   },
   {
    "id": "13.9",
    "title": "Evaluating a Newly Trained Base Model",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-9-evaluating-a-newly-trained-base-model",
    "summary": "How to evaluate a newly trained base model: held-out perplexity, log-likelihood scoring of benchmarks, few-shot evaluation, domain suites, contamination checks, and comparing fairly against open baselines.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#44"
   },
   {
    "id": "13.10",
    "title": "Inference Optimization & Speculative Decoding",
    "tags": [
     "v3"
    ],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-10-inference-optimization-and-speculative-decoding",
    "summary": "Making a model fast and cheap to serve: the KV cache and its memory, batching and paged attention, quantization to 8 and 4 bits, speculative decoding (draft models, EAGLE-3, multi-token prediction) and the serving engines that implement them.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#49"
   },
   {
    "id": "13.11",
    "title": "Small Language Models: What, Why and When",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-11-small-language-models-slms-what-why-and-when",
    "summary": "What small language models are, why they matter (cost, latency, privacy, edge), which tasks they handle well, how to route between small and large models, and the 2026 SLM landscape.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#54"
   },
   {
    "id": "13.12",
    "title": "Building SLMs: Distillation, Pruning & Edge Deployment",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-12-building-slms-distillation-pruning-edge-deployment",
    "summary": "Three ways to make a small model from a large one, distillation, pruning and quantization, plus how to package and deploy small models to servers, laptops and phones.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#59"
   },
   {
    "id": "13.13",
    "title": "LLM vs SLM: Comparison Table",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-13-llm-vs-slm-comparison-table",
    "summary": "One table comparing frontier LLM APIs, self-hosted open LLMs, self-hosted SLMs and on-device SLMs on quality, cost, latency, deployment, control and best uses, with a method to filter and score them for your team.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#64"
   },
   {
    "id": "13.14",
    "title": "Case Study: A Small Domain Model, End to End",
    "tags": [],
    "hours": 4,
    "url": "../docs/build-your-own-llm-and-slm/13-14-case-study-blueprint-standing-up-a-small-domain-specific-model-end-to-end",
    "summary": "A blueprint for standing up a small domain-specific model end to end: framing, data, tokenizer, training, evaluation, post-training, deployment, governance and the gates between them, run in miniature in the notebook.",
    "published": true,
    "interactiveUrl": "../decks/phase-13-build-your-own-llm-slm.html#69"
   }
  ]
 },
 {
  "id": "14",
  "num": 14,
  "slug": "hyperscaler-platforms",
  "name": "Hyperscaler AI Platforms",
  "title": "Phase 14 — Hyperscaler AI & Agentic Platforms: High-Level Foundations",
  "intro": "A breadth-first survey of Google Cloud, AWS, Microsoft, Oracle, and other hyperscaler AI/agentic platforms — before Phase 15's enterprise decisions.",
  "kind": "Survey",
  "level": "Intermediate",
  "prereq": [
   5
  ],
  "chapters": [
   {
    "id": "14.1",
    "title": "Why Hyperscaler Platforms Matter for Enterprise Agentic AI",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-1-why-hyperscaler-platforms-matter-for-enterprise-agentic-ai",
    "summary": "What a cloud AI platform gives an enterprise agent system (models, runtime, tools, memory, retrieval, identity, policy, observability, evaluation, residency and networking), what stays your responsibility, and how the four big platforms are organized.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#4"
   },
   {
    "id": "14.2",
    "title": "Google Cloud: AI & Agentic Foundations",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-2-google-cloud-ai-and-agentic-foundations",
    "summary": "Google Cloud’s agent stack in 2026: Gemini Enterprise Agent Platform (the evolution of Vertex AI) for building, scaling, governing and optimizing agents, the Agent Development Kit and Agent Studio, agent identity, registry and gateway, and the Gemini Enterprise app for employees.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#9"
   },
   {
    "id": "14.3",
    "title": "AWS: AI & Agentic Foundations",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-3-aws-ai-and-agentic-foundations",
    "summary": "AWS’s agent stack in 2026: Amazon Bedrock for models and guardrails, and Bedrock AgentCore for running agents built with any framework (Runtime and harness, Gateway, Memory, Identity, Policy in Cedar, Observability, Evaluations, Registry), plus regulated-region availability.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#14"
   },
   {
    "id": "14.4",
    "title": "Microsoft: AI & Agentic Foundations",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-4-microsoft-ai-and-agentic-foundations",
    "summary": "Microsoft’s agent stack in 2026: Microsoft Foundry (models, Foundry Agent Service, hosted agents, tools and toolboxes, guardrails, evaluations and Insights), Microsoft Entra Agent ID, Microsoft Agent Framework, Copilot Studio and Microsoft 365 Copilot for employees.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#19"
   },
   {
    "id": "14.5",
    "title": "Oracle: AI & Agentic Foundations",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-5-oracle-ai-and-agentic-foundations",
    "summary": "Oracle’s agent stack in 2026: OCI Enterprise AI and OCI Generative AI for models and agents, and agents built into Oracle AI Database 26ai (Select AI Agent, Private Agent Factory, MCP server, Unified Memory Core) with Deep Data Security enforcing end-user access rules in the database.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#24"
   },
   {
    "id": "14.6",
    "title": "Other Notable Platforms",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-6-other-notable-platforms-brief-pointers",
    "summary": "Brief pointers to other platforms where enterprise agents run: data platforms (Databricks, Snowflake), application platforms (Salesforce, ServiceNow, SAP) and enterprise specialists (IBM), and how they connect to a main cloud platform.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#29"
   },
   {
    "id": "14.7",
    "title": "Hyperscaler Comparison Matrix",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-7-hyperscaler-comparison-matrix",
    "summary": "One dated matrix comparing Google Cloud, AWS, Microsoft and Oracle on agent platform, models, build tools, agent governance, business-user surface and data gravity, with a method to filter by your existing estate.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#34"
   },
   {
    "id": "14.8",
    "title": "Multi-Cloud & Portability for Agentic AI",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-8-multi-cloud-and-portability-considerations-for-agentic-ai",
    "summary": "Designing agent systems that can move or span clouds: what is portable and what is not, a provider-neutral interface with adapters, open standards (MCP, A2A, OpenTelemetry), data and identity federation, and estimating the cost of leaving.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#39"
   },
   {
    "id": "14.9",
    "title": "Choosing a Hyperscaler: A Decision Framework",
    "tags": [],
    "hours": 2,
    "url": "../docs/hyperscaler-platforms/14-9-choosing-a-hyperscaler-a-decision-framework",
    "summary": "A decision framework for choosing an agent platform: hard gates (residency, certifications, private networking), weighted scoring on estate fit, models, tooling, governance, skills and commercials, sensitivity testing, proofs of concept and a dated decision record.",
    "published": true,
    "interactiveUrl": "../decks/phase-14-hyperscaler-platforms.html#44"
   }
  ]
 },
 {
  "id": "15",
  "num": 15,
  "slug": "enterprise-agentops-governance",
  "name": "Enterprise AgentOps & Governance",
  "title": "Phase 15 — Enterprise Agentic AI: Governance, Security, Evaluation & Operations",
  "intro": "The AgentOps/LLMOps lifecycle, multi-layered evaluation, security, identity/OAuth, gateway/router patterns, governance, FinOps, and AI product strategy.",
  "kind": "Full 7-section",
  "level": "Advanced",
  "prereq": [
   10,
   14
  ],
  "chapters": [
   {
    "id": "15.1",
    "title": "The AgentOps Lifecycle: Dev → Eval → Deploy → Monitor → Improve",
    "tags": [],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-1-the-agentops-llmops-lifecycle-dev-eval-deploy-monitor-improve",
    "summary": "The AgentOps lifecycle for production agents: versioning everything that changes behavior, offline gates, staged rollout with canaries and automatic rollback, monitoring, incident response, and feeding production failures back into development.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#4"
   },
   {
    "id": "15.2",
    "title": "Evaluating Agentic Systems: The Testing Pyramid",
    "tags": [
     "v3/v4"
    ],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-2-evaluating-agentic-systems-the-multi-layered-testing-pyramid",
    "summary": "A layered testing strategy for agents: unit tests for tools, component tests for prompts and parsers, trajectory tests, end-to-end tests with simulated users, red-team suites and online evaluation, with the cost and purpose of each layer.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#9"
   },
   {
    "id": "15.3",
    "title": "Observability, SLOs & Tracing for Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-3-observability-and-tracing-for-agents",
    "summary": "Operating agents with observability: what to trace, service-level indicators and objectives for agents, error budgets and burn-rate alerts, input and output drift detection, dashboards, and privacy in traces.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#14"
   },
   {
    "id": "15.4",
    "title": "Security for Agentic AI",
    "tags": [],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-4-security-for-agentic-ai",
    "summary": "Securing agents with the OWASP Top 10 for Agentic Applications (2026): goal hijack, tool misuse, identity abuse, supply chain, code execution, memory poisoning, inter-agent communication, cascading failures, human-trust exploitation and rogue agents, with threat modeling and red teaming.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#19"
   },
   {
    "id": "15.5",
    "title": "Identity, Access & Permissions for Agents",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-5-identity-access-and-permissions-for-agents",
    "summary": "Identity and access for agents: agent identities, acting on behalf of a user versus acting autonomously, scoped short-lived tokens, token exchange for downstream services, least privilege, just-in-time access, and auditing who did what.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#24"
   },
   {
    "id": "15.6",
    "title": "LLM Gateway & Router Patterns",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-6-llm-gateway-and-router-patterns",
    "summary": "The LLM gateway pattern: one entry point for model traffic that authenticates teams, routes by task and data sensitivity, enforces budgets and rate limits, redacts personal data, caches, falls back across providers and logs everything.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#29"
   },
   {
    "id": "15.7",
    "title": "Governance, Risk & Compliance: NIST AI RMF, ISO 42001, EU AI Act",
    "tags": [],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-7-governance-risk-and-compliance-nist-ai-rmf-iso-42001-eu-ai-act",
    "summary": "AI governance for agents: an AI inventory and risk tiering, the NIST AI Risk Management Framework (and its 2026 draft revision), ISO/IEC 42001 management systems, the EU AI Act timeline after the 2026 AI Omnibus, sector rules for finance and health, and one control set mapped to all of them.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#34"
   },
   {
    "id": "15.8",
    "title": "Cost Management & FinOps for Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-8-cost-management-and-finops-for-agentic-systems",
    "summary": "Managing agent costs: cost per completed task as the unit metric, why input tokens dominate agent runs, the main levers (routing, prompt caching, context trimming, retrieval of passages, smaller models for checks), budgets, showback and checking quality after every saving.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#39"
   },
   {
    "id": "15.9",
    "title": "Responsible AI & Human Oversight for Autonomous Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-9-responsible-ai-and-human-oversight-for-autonomous-agents",
    "summary": "Responsible AI for autonomous agents: autonomy tiers by impact and reversibility, designing meaningful human oversight, fairness monitoring of outcomes, transparency to affected people, contestability, and kill switches.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#44"
   },
   {
    "id": "15.10",
    "title": "Enterprise Reference Architecture",
    "tags": [],
    "hours": 4,
    "url": "../docs/enterprise-agentops-governance/15-10-enterprise-reference-architecture",
    "summary": "An enterprise reference architecture for agents: channels, agent runtime, model and MCP gateways, retrieval and memory, identity, policy, observability, evaluation, registry and governance, with conformance rules checked automatically.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#49"
   },
   {
    "id": "15.11",
    "title": "AI Product Strategy: Business Case, ROI & Build-Measure-Learn",
    "tags": [
     "v5"
    ],
    "hours": 3,
    "url": "../docs/enterprise-agentops-governance/15-11-ai-product-strategy-business-case-roi-modeling-and-build-measure-learn",
    "summary": "Treating agents as products: framing outcomes, building a business case with adoption curves and sensitivity analysis, defining success metrics, running pilots and A/B tests, and updating the case with evidence in a build-measure-learn loop.",
    "published": true,
    "interactiveUrl": "../decks/phase-15-enterprise-agentops-governance.html#54"
   }
  ]
 },
 {
  "id": "16",
  "num": 16,
  "slug": "domain-deep-dives",
  "name": "Domain Deep Dives",
  "title": "Phase 16 — Domain Deep Dives",
  "intro": "Capstone-depth modules that go beyond the standard use-case grid: domain-native regulatory constraints, data realities and reference workflows for three regulated industries.",
  "kind": "Capstone depth",
  "level": "Advanced",
  "prereq": [
   15
  ],
  "chapters": [
   {
    "id": "16.1",
    "title": "Finance: Regulated Agentic Workflows, Model Risk & Market Data",
    "tags": [],
    "hours": 3
   },
   {
    "id": "16.1.1",
    "title": "Financial Services Regulatory Landscape for Agentic AI",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/finance/16-1-1-financial-services-regulatory-landscape-for-agentic-ai",
    "summary": "The rules that shape agentic AI in banks, insurers and asset managers in 2026: US model risk guidance (SR 26-2, which replaced SR 11-7), fair lending and conduct rules, the EU AI Act and DORA, and Singapore’s new MAS AI risk guidelines, mapped to one set of controls.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#4"
   },
   {
    "id": "16.1.2",
    "title": "Research Copilot Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/finance/16-1-2-research-copilot-agent",
    "summary": "A research copilot for analysts reads filings, transcripts and research, answers with citations, and checks every number against its source before an analyst sees it.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#9"
   },
   {
    "id": "16.1.3",
    "title": "Underwriting Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/finance/16-1-3-underwriting-agent",
    "summary": "An underwriting agent gathers documents, extracts facts and scores applications with transparent factors, produces adverse-action reasons, and sends borderline cases to underwriters, with fairness monitoring throughout.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#14"
   },
   {
    "id": "16.1.4",
    "title": "Fraud-Investigation Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/finance/16-1-4-fraud-investigation-agent",
    "summary": "A fraud-investigation agent links accounts through shared devices, IPs and payees, gathers evidence across systems and drafts a case narrative that cites every fact, while investigators decide and file reports.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#19"
   },
   {
    "id": "16.1.5",
    "title": "Compliance-Monitoring Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/finance/16-1-5-compliance-monitoring-agent",
    "summary": "A compliance-monitoring agent reviews communications and activity for conduct risks (off-channel moves, promissory language, concealment, pressure), measured by precision and recall, with reviewers deciding.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#24"
   },
   {
    "id": "16.1.6",
    "title": "Quantitative Backtesting & Algorithmic Execution Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/finance/16-1-6-quantitative-backtesting-and-algorithmic-execution-agent",
    "summary": "Agents can speed up quant research and propose trades, but backtests are easy to fool and markets punish errors in milliseconds. This chapter covers honest backtesting and deterministic pre-trade controls around execution agents.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#29"
   },
   {
    "id": "16.2",
    "title": "Healthcare: Clinical Safety, PHI Handling & Care-Pathway Agents",
    "tags": [],
    "hours": 3
   },
   {
    "id": "16.2.1",
    "title": "Healthcare Regulatory Landscape: HIPAA, FDA SaMD & Clinical Safety",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/healthcare/16-2-1-healthcare-regulatory-landscape-hipaa-fda-samd-clinical-safety",
    "summary": "The rules that shape agentic AI in healthcare: HIPAA privacy and security, FDA regulation of AI-enabled device software (and when clinical decision support is not a device), CMS interoperability rules, the EU AI Act and MDR, and clinical safety practice.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#34"
   },
   {
    "id": "16.2.2",
    "title": "Clinical Documentation Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/healthcare/16-2-2-clinical-documentation-agent",
    "summary": "Ambient scribes turn a visit conversation into a draft note. The danger is content nobody said. This chapter covers capture, drafting, faithfulness checks against the transcript and clinician sign-off.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#39"
   },
   {
    "id": "16.2.3",
    "title": "Prior-Authorization Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/healthcare/16-2-3-prior-authorization-agent",
    "summary": "A prior-authorization agent checks a request against a payer’s coverage criteria, assembles the evidence for each criterion, tracks decision deadlines and submits through FHIR APIs, with clinicians confirming medical necessity.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#44"
   },
   {
    "id": "16.2.4",
    "title": "Care-Coordination Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/healthcare/16-2-4-care-coordination-agent",
    "summary": "Care coordination agents turn care plans into tasks with owners and dates, watch them across teams after discharge, and escalate gaps by risk, so fewer patients fall through the cracks.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#49"
   },
   {
    "id": "16.2.5",
    "title": "Clinical-Trial-Matching Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/healthcare/16-2-5-clinical-trial-matching-agent",
    "summary": "A trial-matching agent turns free-text eligibility criteria into checks, screens patients against them and explains which criteria each patient misses, so coordinators can confirm matches faster.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#54"
   },
   {
    "id": "16.3",
    "title": "Telecom: Network Operations, Assurance & Service Agents",
    "tags": [],
    "hours": 3
   },
   {
    "id": "16.3.1",
    "title": "Network Operations & AIOps Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/telecom/16-3-1-network-operations-and-aiops-agent",
    "summary": "Network operations agents correlate alarm storms to root causes using topology, propose fixes from runbooks and close the loop automatically only for low-risk, approved actions, the path operators follow toward TM Forum Level 4 autonomous networks.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#59"
   },
   {
    "id": "16.3.2",
    "title": "Customer-Care Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/telecom/16-3-2-customer-care-agent",
    "summary": "Telecom care agents explain bills, add services and diagnose outages through account and network APIs, verify identity before changes and escalate high-risk requests such as SIM swaps to people.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#64"
   },
   {
    "id": "16.3.3",
    "title": "Churn-Prevention Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/telecom/16-3-3-churn-prevention-agent",
    "summary": "Churn agents decide who gets a retention offer. Ranking by churn risk wastes money on customers who would leave or stay anyway; ranking by uplift, measured with control groups, targets the persuadable.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#69"
   },
   {
    "id": "16.3.4",
    "title": "Field-Service Dispatch Agent",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/telecom/16-3-4-field-service-dispatch-agent",
    "summary": "Field-service agents assign jobs to technicians by skill, location and SLA, explain the plan in plain language and let dispatchers override, combining optimizers with local knowledge.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#74"
   },
   {
    "id": "16.3.5",
    "title": "TM Forum Open API & CAMARA Integration",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/telecom/16-3-5-tm-forum-open-api-integration",
    "summary": "TM Forum Open APIs (product catalog, ordering, trouble tickets, service orders) and CAMARA network APIs (such as SIM swap) give agents standard, vendor-neutral tools; wrapped as MCP tools, every call gets identity and an audit trail.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#79"
   },
   {
    "id": "16.3.6",
    "title": "Network Slice Management & SLA Optimization",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/telecom/16-3-6-network-slice-management-and-sla-optimization",
    "summary": "Network slices give customers dedicated virtual networks with SLAs. An agent forecasts SLA breaches, adds capacity early within guardrails that protect other slices, and escalates when limits are reached.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#84"
   },
   {
    "id": "16.4",
    "title": "Cross-Domain Patterns & Lessons Learned",
    "tags": [],
    "hours": 1,
    "url": "../docs/domain-deep-dives/16-4-cross-domain-patterns-and-lessons-learned",
    "summary": "The 15 domain agents in this phase share a small set of patterns: evidence trails, human review, deterministic limits, standard APIs, monitors and grounded citations. Build them once as platform capabilities and let domain teams focus on domain logic.",
    "published": true,
    "interactiveUrl": "../decks/phase-16-domain-deep-dives.html#89"
   }
  ]
 },
 {
  "id": "17",
  "num": 17,
  "slug": "frontier-topics",
  "name": "Advanced & Frontier Topics",
  "title": "Phase 17 — Advanced & Frontier Agentic AI Topics",
  "intro": "Where agentic AI is heading: long-horizon agents, multimodal/embodied agents, self-improvement, agent economies, and frontier safety.",
  "kind": "Full 7-section",
  "level": "Expert",
  "prereq": [
   11,
   15
  ],
  "chapters": [
   {
    "id": "17.1",
    "title": "Autonomous, Long-Horizon Agents",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-1-autonomous-long-horizon-agents",
    "summary": "Agents that work for hours or days: how capability is measured as a time horizon, why reliability compounds over many steps, and the engineering that makes long tasks feasible (checkpoints, verification, memory, budgets and human check-ins).",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#4"
   },
   {
    "id": "17.2",
    "title": "Multimodal Agents: Vision, Voice, Computer Use & Browser Use",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-2-multi-modal-agents-vision-voice-computer-use-browser-use-agents",
    "summary": "Agents that see, hear and operate software: vision and document understanding, real-time voice agents, and computer-use and browser-use agents that click and type, with their benchmarks, failure modes and the controls they need.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#9"
   },
   {
    "id": "17.3",
    "title": "Bridge to Embodied AI & Robotics-Adjacent Workflows",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-3-bridge-to-embodied-ai-and-robotics-adjacent-agentic-workflows",
    "summary": "Where agentic AI meets the physical world: robots and devices directed by language models, vision-language-action models, the sim-to-real gap, and deterministic safety envelopes, with enterprise touchpoints such as warehouses, labs and hospital logistics.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#14"
   },
   {
    "id": "17.4",
    "title": "Self-Improving Agents & Automated Prompt Optimization",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-4-self-improving-agents-and-automated-prompt-tool-optimization",
    "summary": "Agents that improve themselves: automated prompt and tool optimization (for example DSPy and GEPA), learning from production feedback, skill libraries, and the guardrails that keep self-improvement honest: trusted evaluators, held-out tests and human review.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#19"
   },
   {
    "id": "17.5",
    "title": "Agent Economies & Multi-Agent Marketplaces",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-5-agent-economies-and-multi-agent-marketplaces",
    "summary": "Agents that buy, sell and hire other agents: marketplaces and discovery, reputation, agent payments and commerce protocols (AP2, ACP, UCP and others), signed mandates that limit spending, and the risks for banks as both providers and gatekeepers.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#24"
   },
   {
    "id": "17.6",
    "title": "Reasoning Models & Test-Time Compute",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-6-reasoning-models-and-test-time-compute-impact-on-agent-design",
    "summary": "Reasoning models and test-time compute: spending more computation at inference (longer thinking, sampling and voting, search, verification) to get better answers, how accuracy scales and plateaus, and what it means for agent design, cost and latency.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#29"
   },
   {
    "id": "17.7",
    "title": "AI Safety & Alignment for Autonomous Agents: A Frontier Risk Primer",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-7-ai-safety-and-alignment-for-autonomous-agentic-systems-frontier-risk-primer",
    "summary": "A frontier-risk primer for autonomous agents: misalignment and specification gaming, deception and sandbagging, monitoring and control of agent actions, frontier safety frameworks and evaluations, and what enterprises can do today.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#34"
   },
   {
    "id": "17.8",
    "title": "Simulation & Evaluation Environments for Agents",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-8-simulation-and-evaluation-environments-for-agents",
    "summary": "Environments for testing and training agents: the reset-step-reward interface, sandboxed replicas of enterprise systems, simulated users, benchmark suites, variance across seeds, contamination, and using environments for reinforcement learning.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#39"
   },
   {
    "id": "17.9",
    "title": "Emerging Standards & the Road Ahead (Living Page)",
    "tags": [],
    "hours": 4,
    "url": "../docs/frontier-topics/17-9-emerging-standards-and-the-road-ahead-living-page",
    "summary": "A living map of the standards shaping agentic AI in December 2026: protocols (MCP, A2A), payments and commerce (AP2, ACP, UCP), observability (OpenTelemetry GenAI), security (OWASP agentic list), governance (NIST AI RMF, ISO/IEC 42001, EU AI Act) and the bodies that steward them, with a method for keeping it current.",
    "published": true,
    "interactiveUrl": "../decks/phase-17-frontier-topics.html#44"
   }
  ]
 },
 {
  "id": "18",
  "num": 18,
  "slug": "capstones-and-contributing",
  "name": "Capstones & Contribution",
  "title": "Phase 18 — Capstones, Projects & Contribution Path",
  "intro": "End-to-end capstone builds per domain, a portfolio rubric, certification mapping, and how to contribute new chapters as the site grows.",
  "kind": "Mixed",
  "level": "Mixed",
  "prereq": [
   8
  ],
  "chapters": [
   {
    "id": "18.0",
    "title": "Foundation to Production Ready: The Complete Journey",
    "tags": [],
    "hours": 1,
    "url": "../docs/capstones-and-contributing/18-0-foundations-to-production-the-complete-journey",
    "summary": "The whole curriculum in one chapter: how data, models, language models, prompting, RAG, fine-tuning and agents fit together, the key decision at each stage, and the checks that make a system production ready.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#4"
   },
   {
    "id": "18.1",
    "title": "Evals: Measuring AI Systems You Can Trust",
    "tags": [],
    "hours": 3,
    "url": "../docs/capstones-and-contributing/18-1-evals-measuring-ai-systems-you-can-trust",
    "summary": "How to build evaluations for LLM apps and agents: tasks, trials, graders and transcripts; code-based, model-based and human grading; pass@k and pass^k; calibrating LLM judges; offline and online evals; and gating releases in CI.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#10"
   },
   {
    "id": "18.2",
    "title": "The Forward Deployed Engineer",
    "tags": [],
    "hours": 3,
    "url": "../docs/capstones-and-contributing/18-2-the-forward-deployed-engineer",
    "summary": "The forward deployed engineer (FDE): where the role came from, what FDEs do in an AI deployment from discovery to production, the skills it needs, how it differs from neighboring roles, and how to prepare for it.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#16"
   },
   {
    "id": "18.3",
    "title": "Capstone Project Briefs: One End-to-End Agent Build per Domain",
    "tags": [],
    "hours": 3,
    "url": "../docs/capstones-and-contributing/18-3-capstone-project-briefs",
    "summary": "Four capstone briefs, one per domain plus a cross-domain copilot, each with the same sections: problem, users, scope, data, tools, controls, evals and milestones. A shared scaffold gets every capstone running on day one.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#22"
   },
   {
    "id": "18.4",
    "title": "Build-Along Tutorials",
    "tags": [],
    "hours": 3,
    "url": "../docs/capstones-and-contributing/18-4-build-along-tutorials",
    "summary": "A guided build of a policy assistant in five stages: bare model, retrieval with citations, refusal without a source, tools with confirmation and an injection guard, and a final fix before a release gate. The same eval set is scored after every stage.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#28"
   },
   {
    "id": "18.5",
    "title": "Portfolio & Assessment Rubric",
    "tags": [],
    "hours": 3,
    "url": "../docs/capstones-and-contributing/18-5-portfolio-and-assessment-rubric",
    "summary": "How capstones are assessed: six weighted criteria with four levels each, four must-pass gates that no score can buy back, feedback that targets the weakest criterion, and reviewer calibration with Cohen’s kappa.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#34"
   },
   {
    "id": "18.6",
    "title": "Certification & External Learning-Path Mapping",
    "tags": [],
    "hours": 1,
    "url": "../docs/capstones-and-contributing/18-6-certification-and-external-learning-path-mapping",
    "summary": "How this course maps to current AI certifications from AWS, Microsoft, Google Cloud, Databricks, NVIDIA and IAPP, which ones fit builders, leaders and governance roles, and what retired in 2026.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#40"
   },
   {
    "id": "18.7",
    "title": "Contribution Guide: How New Chapters and Use Cases Get Added",
    "tags": [],
    "hours": 1,
    "url": "../docs/capstones-and-contributing/18-7-contribution-guide",
    "summary": "How chapters and use cases get added to Regenesis Learn: propose in an issue, write on a branch from the learner-first template, add an executed notebook and deck module, lint and build locally, open a pull request, and pass review. Every merge deploys automatically.",
    "published": true,
    "interactiveUrl": "../decks/phase-18-production-evals-fde.html#46"
   }
  ]
 }
];

export const ROLES = [
 {
  "id": "data-scientist",
  "title": "Data Scientist",
  "family": "Data & Modeling",
  "does": "EDA, feature engineering, classical ML model selection/tuning, translating findings into business recommendations",
  "core": [
   "P1",
   "2.1",
   "2.2",
   "4.1"
  ],
  "certs": [
   "AWS Certified Machine Learning Engineer – Associate",
   "Google Cloud Professional Machine Learning Engineer",
   "Azure Data Scientist Associate (DP-100)"
  ]
 },
 {
  "id": "data-engineer",
  "title": "Data Engineer (AI-Focused)",
  "family": "Data & Modeling",
  "does": "Builds/maintains ingestion pipelines, feature stores, and the plumbing feeding training data and RAG corpora",
  "core": [
   "1.7",
   "6.2",
   "6.3",
   "6.4",
   "6.7",
   "13.2"
  ],
  "certs": [
   "Google Cloud Professional Data Engineer",
   "AWS Certified Data Engineer – Associate (general data-eng certs — complementary, not AI-specific)"
  ]
 },
 {
  "id": "genai-engineer",
  "title": "Generative AI Engineer / LLM App Developer",
  "family": "Building",
  "does": "Builds production LLM-powered apps: prompt pipelines, RAG integration, vector DB wiring, output validation",
  "core": [
   "P3",
   "P4",
   "P5",
   "P6",
   "15.2"
  ],
  "certs": [
   "AWS Certified AI Practitioner",
   "Google Cloud Generative AI Leader",
   "Azure AI Engineer Associate (AI-102)",
   "Databricks Certified Generative AI Engineer Associate"
  ]
 },
 {
  "id": "prompt-engineer",
  "title": "Prompt Engineer",
  "note": "increasingly folded into GenAI Engineer",
  "family": "Building",
  "does": "Prompt design, testing, versioning, few-shot curation, guardrail authoring",
  "core": [
   "P5"
  ],
  "certs": [
   "Same as Generative AI Engineer"
  ]
 },
 {
  "id": "foundation-model-engineer",
  "title": "LLM / Foundation Model Engineer",
  "family": "Data & Modeling",
  "does": "Pretrains and fine-tunes base models; manages distributed training infra; evaluates base-model quality",
  "core": [
   "P2",
   "P7",
   "P13"
  ],
  "certs": [
   "NVIDIA-Certified Associate: Generative AI",
   "Databricks Certified Generative AI Engineer Associate (partial)",
   "A cloud ML-engineer cert as infra baseline"
  ]
 },
 {
  "id": "agent-developer",
  "title": "AI Agent Developer / Agentic AI Engineer",
  "family": "Agentic",
  "does": "Builds single-agent and tool-using agents; implements memory/context management; integrates a framework",
  "core": [
   "P8",
   "P9",
   "P10",
   "12.1",
   "12.2",
   "12.6"
  ],
  "certs": [
   "No dedicated agentic-AI certification exists industry-wide yet (verified 2026) — closest proxies are framework-specific learning paths (LangChain Academy, CrewAI) and cloud agent-builder training paths"
  ]
 },
 {
  "id": "multi-agent-architect",
  "title": "Multi-Agent Systems Architect",
  "family": "Agentic",
  "does": "Designs multi-agent topologies, inter-agent protocols, coordination/consensus strategies at scale",
  "core": [
   "P10",
   "P11",
   "P12"
  ],
  "certs": [
   "Same as Agent Developer, plus a general architecture credential (e.g. TOGAF) at enterprise-architect level"
  ]
 },
 {
  "id": "solutions-architect",
  "title": "AI Solutions / Enterprise Architect",
  "family": "Enterprise",
  "does": "End-to-end architecture spanning model, data, agent, and platform layers; hyperscaler selection; landing-zone design",
  "core": [
   "P14",
   "P15",
   "16.1"
  ],
  "certs": [
   "Google Cloud Generative AI Leader + Professional Cloud Architect",
   "AWS Certified AI Practitioner + Solutions Architect Professional",
   "Azure AI Engineer Associate + Solutions Architect Expert",
   "OCI AI Foundations Associate + OCI Generative AI Professional"
  ]
 },
 {
  "id": "agentops-engineer",
  "title": "MLOps / LLMOps / AgentOps Engineer",
  "family": "Enterprise",
  "does": "CI/CD for models and agents, evaluation pipelines, observability, FinOps",
  "core": [
   "15.1",
   "15.2",
   "15.3",
   "15.6",
   "15.8"
  ],
  "certs": [
   "Databricks Certified Generative AI Engineer Associate",
   "A cloud ML-engineer cert",
   "General SRE/DevOps certs as complementary background"
  ]
 },
 {
  "id": "platform-engineer",
  "title": "AI Platform / Infrastructure Engineer",
  "family": "Enterprise",
  "does": "GPU/TPU cluster management, distributed-training infra, inference-serving optimization",
  "core": [
   "2.8",
   "13.5",
   "13.10"
  ],
  "certs": [
   "NVIDIA-Certified Associate: Generative AI",
   "NVIDIA AI infrastructure training",
   "Cloud architect-level certs"
  ]
 },
 {
  "id": "security-engineer",
  "title": "AI Security Engineer / Red-Teamer",
  "family": "Governance",
  "does": "Adversarial testing, prompt-injection defense, execution-sandboxing review, vulnerability benchmarking",
  "core": [
   "10.5",
   "15.2",
   "15.4"
  ],
  "certs": [
   "OWASP Top 10 for LLM Applications training/certificate",
   "CISSP, OSCP as complementary background — no mature AI-specific security cert exists industry-wide yet"
  ]
 },
 {
  "id": "grc-specialist",
  "title": "AI Governance, Risk & Compliance Specialist",
  "family": "Governance",
  "does": "Regulatory mapping (EU AI Act, NIST AI RMF, ISO 42001), risk assessments, model-risk management",
  "core": [
   "1.9",
   "15.6",
   "15.7",
   "15.9"
  ],
  "certs": [
   "IAPP AI Governance Professional (AIGP)",
   "ISO/IEC 42001 Lead Implementer or Lead Auditor",
   "NIST AI RMF practitioner training"
  ]
 },
 {
  "id": "responsible-ai-lead",
  "title": "Responsible AI / AI Ethics Lead",
  "family": "Governance",
  "does": "Bias/fairness audits, human-oversight design, ethics-review processes",
  "core": [
   "1.9",
   "15.9"
  ],
  "certs": [
   "Same governance certs as GRC Specialist",
   "A university Responsible AI specialization"
  ]
 },
 {
  "id": "product-manager",
  "title": "AI Product Manager",
  "family": "Product",
  "does": "Defines agentic-product requirements, prioritizes use cases, owns the business case/ROI, cross-functional coordination",
  "core": [
   "P0",
   "5.7",
   "5.8",
   "15.11",
   "16.1"
  ],
  "certs": [
   "Google Cloud Generative AI Leader",
   "An AI-focused product-management certificate program",
   "General PM credentials (CSPO, etc.) as complementary background"
  ]
 },
 {
  "id": "domain-specialist",
  "title": "Domain-Specific AI Specialist",
  "note": "Quant AI Engineer, Clinical AI Specialist, Network AI Engineer",
  "family": "Product",
  "does": "Applies the full agentic stack to one regulated domain's workflows",
  "core": [
   "P5",
   "P6",
   "P7",
   "P8",
   "P9",
   "P10",
   "P11",
   "P12",
   "P16",
   "15.6",
   "15.7"
  ],
  "certs": [
   "One hyperscaler AI cert (any provider) plus a domain credential — a finance/AI credential for Quant roles, HIMSS-style health-IT credentials for Clinical AI, TM Forum certifications for Telco"
  ]
 }
];

export const TRACKS = [
 {
  "id": "foundations",
  "name": "Foundations Track",
  "for": "New to AI",
  "blurb": "Understand AI/ML concepts from the ground up before touching anything agentic.",
  "phases": [
   0,
   1,
   2,
   3,
   4,
   5,
   6
  ]
 },
 {
  "id": "practitioner",
  "name": "Practitioner / Builder Track",
  "for": "Some ML/GenAI experience",
  "blurb": "Straight at agent design, frameworks and multi-agent systems. Phase 13 is an optional detour, not a stop.",
  "phases": [
   5,
   6,
   7,
   8,
   9,
   10,
   11,
   12,
   18
  ]
 },
 {
  "id": "architect",
  "name": "Advanced / Architect Track",
  "for": "Already building agentic systems",
  "blurb": "Platform selection, governance depth and domain-specific patterns for enterprise-grade systems.",
  "phases": [
   10,
   11,
   12,
   13,
   14,
   15,
   16,
   17
  ]
 }
];

export const COHORTS = [
 {
  "id": "c1",
  "title": "Agentic Architectures — Spring Cohort",
  "phases": [
   8,
   10,
   11
  ],
  "starts": "2026-09-07",
  "weeks": 8,
  "seats": 24,
  "taken": 19,
  "cadence": "Tue & Thu · 18:00–19:30 IST",
  "lead": "Practitioner track"
 },
 {
  "id": "c2",
  "title": "Enterprise AgentOps & Governance",
  "phases": [
   14,
   15
  ],
  "starts": "2026-09-21",
  "weeks": 6,
  "seats": 18,
  "taken": 7,
  "cadence": "Wed · 17:00–19:00 IST",
  "lead": "Architect track"
 },
 {
  "id": "c3",
  "title": "Foundations Intensive",
  "phases": [
   0,
   1,
   2,
   3
  ],
  "starts": "2026-10-05",
  "weeks": 10,
  "seats": 30,
  "taken": 12,
  "cadence": "Mon & Fri · 19:00–20:30 IST",
  "lead": "Foundations track"
 },
 {
  "id": "c4",
  "title": "Build Your Own SLM — Lab Cohort",
  "phases": [
   13
  ],
  "starts": "2026-11-02",
  "weeks": 7,
  "seats": 12,
  "taken": 11,
  "cadence": "Sat · 10:00–13:00 IST",
  "lead": "Advanced lab"
 }
];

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
    "summary": "Concept chapters on this site follow one of three section templates, depending on when the phase was written. Phases 1 through 7 use a seven-section template. Phase 8 onward (8, 10 through 13, and 15 through 18) uses a newer six-section template that goes broader and deeper on fewer sections. Phases 9 and 14 use a separate, lighter four-section template, covered near the bottom of this page. Knowing which shape a chapter uses means you can jump straight to the section you need instead of reading top to bottom every time.",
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
    "summary": "Artificial intelligence is the field of building systems that do things we've historically assumed require human intelligence: recognizing a face, holding a conversation, deciding a next move. The odd thing about the label is that it keeps moving. Optical character recognition, chess engines, and spam filters were all once called \"AI,\" and almost nobody calls them that today, because once a task is reliably automated it quietly gets reclassified as \"just software\" (sometimes called the *AI effect*). That's also why AI has a reputation for overpromising: twice in its history, funding and interest collapsed (two \"AI winters\") after the field's ambitions outran what the era's compute and data could support. The systems people mean when they say \"AI\" in 2026 are still **narrow**: extremely capable at specific tasks, not generally intelligent the way a human is. Think of AI's history less as one continuous invention and more like a relay race, where each runner hands off the baton once the previous approach hits its ceiling.",
    "published": true,
    "presentationUrl": "../slides/1.1-What-Is-AI-Slides.pptx"
   },
   {
    "id": "1.2",
    "title": "A Taxonomy of AI: Rule-Based, Machine Learning, Deep Learning, Generative, and Agentic",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-2-taxonomy-of-ai",
    "summary": "The five terms from 1.1's timeline (rule-based AI, machine learning, deep learning, generative AI, agentic AI; folding 1.1's separate rule-based and expert-systems eras into one rule-based layer, and its statistical-ML era into machine learning) aren't five competing technologies. They're five layers, each a narrower specialization of the one below it: rule-based systems run any human-authored logic, machine learning narrows that to logic learned from data, deep learning narrows further to logic learned without hand-built features, generative AI narrows further still to systems that produce new content rather than a label, and agentic AI narrows the most by choosing its own sequence of actions. It's similar to medical specialization: a general practitioner can treat a wide range of conditions; a subspecialist treats a narrower set, but goes deeper on each one. A real production system today usually stacks several of these layers together rather than picking just one.",
    "published": true,
    "presentationUrl": "../slides/1.2-Taxonomy-of-AI-Slides.pptx"
   },
   {
    "id": "1.3",
    "title": "Machine Learning Foundations: Supervised, Unsupervised, and Reinforcement Learning",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-3-ml-foundations",
    "summary": "Chapter 1.2 named \"machine learning\" as one layer in the AI taxonomy: logic learned from data via a loss function and an optimizer. This chapter opens that layer up. What a model learns from, and how it's told whether it's doing well, splits into three paradigms: supervised learning (learn from labeled examples), unsupervised learning (find structure with no labels at all), and reinforcement learning (learn from a reward signal earned by acting in an environment). Most production ML systems combine more than one of these, often in the same pipeline.",
    "published": true,
    "presentationUrl": "../slides/1.3-ML-Foundations-Slides.pptx"
   },
   {
    "id": "1.4",
    "title": "Core ML Concepts: Features, Train/Validation/Test, Bias-Variance, and Overfitting",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-4-core-ml-concepts",
    "summary": "A model isn't graded on how well it fits the data it trained on. It's graded on how well it performs on data it has never seen, and those two numbers can be wildly different. This chapter covers the vocabulary for managing that gap: features (the inputs a model actually sees), train/validation/test splits (how you get an honest read on unseen-data performance before it matters), and the bias-variance tradeoff (the mathematical reason a model can fail in two opposite directions, underfitting or overfitting, and why fixing one risk tends to worsen the other).",
    "published": true,
    "presentationUrl": "../slides/1.4-Core-ML-Concepts-Slides.pptx"
   },
   {
    "id": "1.5",
    "title": "Classical ML Algorithms Landscape: A Comparison",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-5-classical-ml-algorithms",
    "summary": "Before deep learning, and still very much in production today, a handful of classical algorithm families cover most tabular machine learning problems: linear models, decision trees, ensembles of trees, k-nearest neighbors, support vector machines, and Naive Bayes. None of them is universally \"best.\" Each makes a different structural assumption about how inputs map to outputs, called an inductive bias, and that assumption is what determines whether it fits a given problem well, how interpretable it is, and where it sits on chapter 1.4's bias-variance spectrum. Choosing among them is a practical decision driven by data size, feature types, interpretability requirements, and how much non-linearity the true relationship actually has.",
    "published": true,
    "presentationUrl": "../slides/1.5-Classical-ML-Algorithms-Slides.pptx"
   },
   {
    "id": "1.6",
    "title": "Evaluation Metrics: Accuracy, Precision/Recall, F1, ROC-AUC, and RMSE",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-6-evaluation-metrics",
    "summary": "A model's performance is not one number, it is several, and picking the wrong one hides real failures. Accuracy is the most intuitive metric and the easiest to get badly wrong, because it falls apart on the imbalanced data that shows up constantly in fraud, disease screening, and churn. Precision and recall separate two different kinds of mistakes, false alarms and missed cases, and F1 balances them into one number when both matter about equally. ROC-AUC summarizes how well a model ranks positives above negatives across every possible decision threshold. RMSE plays a similar role for regression, where the target is a number rather than a class. Choosing a metric is choosing what kind of error the business actually cares about most.",
    "published": true,
    "presentationUrl": "../slides/1.6-Evaluation-Metrics-Slides.pptx"
   },
   {
    "id": "1.7",
    "title": "Data Foundations: Pipelines, Feature Engineering, and Data Quality",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-7-data-foundations",
    "summary": "Most real-world machine learning problems are data problems, not algorithm problems. Before any model in chapter 1.5 can be trained, raw data has to survive a pipeline: cleaning, encoding, scaling, and validation, each stage capable of silently corrupting what the model eventually learns. Feature engineering turns raw fields into model-ready inputs. Data quality issues, missing values, duplicates, and mismatches between how a feature is computed for training versus serving, degrade a model without ever throwing an error, which is exactly what makes them dangerous.",
    "published": true,
    "presentationUrl": "../slides/1.7-Data-Foundations-Slides.pptx"
   },
   {
    "id": "1.8",
    "title": "Math Refresher for AI: Linear Algebra, Probability, Statistics, and Optimization",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-8-math-refresher",
    "summary": "Four areas of math do essentially all the work behind every chapter so far and every chapter still to come. Linear algebra is the language a model's inputs and parameters are written in. Probability is how a model expresses and reasons about uncertainty. Statistics is how a practitioner decides whether a result is real or noise. Optimization is the mechanism, almost always gradient descent, by which a model actually learns. None of this requires proving theorems; it requires knowing what each tool is for well enough to recognize when a result is suspicious.",
    "published": true,
    "presentationUrl": "../slides/1.8-Math-Refresher-Slides.pptx"
   },
   {
    "id": "1.9",
    "title": "Ethics & Responsible AI Foundations: Bias, Fairness, and Explainability",
    "tags": [],
    "hours": 3,
    "url": "../docs/ai-ml-foundations/1-9-ethics-responsible-ai",
    "summary": "A model trained on data that reflects historical or societal bias reproduces that bias, and can amplify it through feedback loops that neither an accuracy metric nor a training log will surface. Fairness is not one property a model either has or lacks: there are several mathematically reasonable definitions of \"fair,\" and when groups have different base rates, some of the most natural ones are provably impossible to satisfy at the same time. Explainability closes the loop by giving stakeholders, developers, auditors, and the people a decision affects, a way to see why a model produced a specific output, which is necessary for debugging, trust, and increasingly, for regulatory compliance.",
    "published": true,
    "presentationUrl": "../slides/1.9-Ethics-Responsible-AI-Slides.pptx"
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
    "summary": "A neural network is built from a simple unit, the perceptron, that takes a weighted sum of its inputs, adds a bias, and passes the result through an activation function. One perceptron alone can only separate data with a straight line, so it cannot even learn the XOR function. Stacking perceptrons into layers, an architecture called a multilayer perceptron (MLP), and giving each unit a nonlinear activation function, lets the network bend that straight line into an arbitrarily complex decision boundary. This single change, adding a hidden layer with a nonlinearity, is the mechanical difference between a model that can only draw lines and one that, per the universal approximation theorem, can approximate essentially any continuous function given enough hidden units.",
    "published": true,
    "presentationUrl": "../slides/2.1-Neural-Networks-101-Slides.pptx"
   },
   {
    "id": "2.2",
    "title": "Backpropagation & Optimization: How Networks Actually Learn",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-2-backpropagation-optimization",
    "summary": "Chapter 2.1 covered the forward pass: features go in, a prediction comes out. Backpropagation is how a network learns from being wrong. It runs the chain rule backward through the network, starting at the loss and working toward the input layer, to compute exactly how much each individual weight contributed to the error. Gradient descent then nudges every weight in the direction that reduces that error. Plain gradient descent is slow and easily gets stuck, so in practice almost nobody uses it unmodified: momentum smooths the update direction using recent history, and Adam, the most widely used optimizer in deep learning today, adapts the step size separately for every single parameter.",
    "published": true,
    "presentationUrl": "../slides/2.2-Backpropagation-Optimization-Slides.pptx"
   },
   {
    "id": "2.3",
    "title": "Convolutional Neural Networks: Architecture & Use Cases",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-3-convolutional-neural-networks",
    "summary": "The fully connected MLP from 2.1 treats every input feature as independent, which is wasteful for images: a photo's pixels have spatial structure, and the pattern that makes something an edge or a texture looks the same whether it appears in the top-left or bottom-right corner. A convolutional neural network (CNN) exploits that structure with a small filter that slides across the entire image, reusing the same weights at every position instead of learning a separate weight for every pixel location. This parameter sharing makes CNNs dramatically more efficient than a fully connected network on image-like data, and stacking convolution and pooling layers builds a hierarchy of features automatically, from edges, to textures, to object parts, to whole objects.",
    "published": true,
    "presentationUrl": "../slides/2.3-Convolutional-Neural-Networks-Slides.pptx"
   },
   {
    "id": "2.4",
    "title": "Sequence Models Before Transformers: RNN, LSTM, GRU",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-4-sequence-models-rnn-lstm-gru",
    "summary": "A CNN (2.3) exploits spatial structure by reusing a filter across positions in an image. A recurrent neural network (RNN) applies the same idea to time: it reuses the same weights at every step of a sequence, carrying a running summary forward from one step to the next called the hidden state. This makes RNNs a natural fit for text, time series, and sensor data, anything where order matters. Plain RNNs struggle to remember information from many steps earlier, because backpropagating through a long sequence multiplies the same shrinking or growing gradient factor from chapter 2.2 many times over. LSTM and GRU cells add gating mechanisms specifically designed to keep that gradient flowing over long sequences, which is why they, not plain RNNs, were the practical default for sequence modeling for two decades before the Transformer (2.5).",
    "published": true,
    "presentationUrl": "../slides/2.4-Sequence-Models-Slides.pptx"
   },
   {
    "id": "2.5",
    "title": "The Transformer Architecture: A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/deep-learning-foundations/2-5-transformer-architecture",
    "summary": "An RNN (2.4), even with LSTM or GRU gating, still processes a sequence one step at a time: step 50 cannot start until step 49 finishes, and information connecting two distant positions still has to travel through every step in between. The Transformer removes recurrence entirely and replaces it with **self-attention**: every position looks directly at every other position in a single step, so the path length between any two positions is constant regardless of distance, and every position in a sequence can be processed in parallel during training. Because attention alone has no built-in sense of order, a **positional encoding** is added to each token's representation so the model can recover word order. **Multi-head attention** runs several attention computations in parallel with different learned projections, letting the model attend to different kinds of relationships (say, syntactic agreement and topical relevance) at once. Stacked layers of attention and a position-wise feedforward network, each wrapped in a residual connection (2.3) and layer normalization, form the encoder and decoder stacks that make up the full architecture (Vaswani et al., 2017).",
    "published": true,
    "presentationUrl": "../slides/2.5-Transformer-Architecture-Slides.pptx"
   },
   {
    "id": "2.6",
    "title": "Transfer Learning & the Pretrain-Then-Adapt Paradigm",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-6-transfer-learning-pretrain-then-adapt",
    "summary": "Training a large network from scratch, an AlexNet-scale CNN (2.3) or a Transformer (2.5), needs huge labeled datasets and enormous compute. **Transfer learning** avoids repeating that cost by starting from a model already trained on a large source task and adapting it to a new target task, rather than starting from randomly initialized weights. Two main strategies exist: **feature extraction** freezes the pretrained weights and trains only a new final layer on the target data, while **fine-tuning** continues training some or all of the pretrained weights on the target task, usually with a smaller learning rate so the model adjusts without destroying what it already learned. Naively continuing to train on a new task risks **catastrophic forgetting**, where performance on the original task degrades as the new task overwrites earlier learning. This same pattern, pretrain on a large, general dataset, then adapt to a smaller, specific one, is the paradigm behind both modern computer vision, where ImageNet-pretrained backbones are standard starting points, and modern language models, where BERT and GPT-style models are pretrained on massive unlabeled text and then adapted to downstream tasks.",
    "published": true,
    "presentationUrl": "../slides/2.6-Transfer-Learning-Slides.pptx"
   },
   {
    "id": "2.7",
    "title": "Deep Learning Frameworks Compared: PyTorch, TensorFlow, and JAX",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-7-deep-learning-frameworks-compared",
    "summary": "Every network described so far in this phase, from a two-layer MLP (2.1) to a full Transformer (2.5), needs to actually be implemented, trained on real hardware, and have its gradients computed correctly for backpropagation (2.2) to work. A **deep learning framework** provides three things that make this practical: **automatic differentiation** (computing exact gradients of arbitrary differentiable code without hand-deriving them), GPU-accelerated tensor operations, and pre-built layers and optimizers. The three dominant frameworks take different design approaches. **PyTorch** runs eagerly, executing operations immediately in ordinary Python, which makes it easy to debug and has made it the default in research. **TensorFlow** now also runs eagerly by default but retains strong tooling for compiling models into optimized graphs and deploying them to servers, mobile, and browsers. **JAX** takes a functional approach, offering composable transformations, most notably automatic differentiation and just-in-time compilation, that can be combined in ways the other two do not support as directly. All three exist to do the same underlying job: mechanize the chain rule so nobody has to re-derive backpropagation by hand for every new architecture.",
    "published": true,
    "presentationUrl": "../slides/2.7-Deep-Learning-Frameworks-Slides.pptx"
   },
   {
    "id": "2.8",
    "title": "Hardware for AI: GPUs, TPUs, and Training vs. Inference Compute Economics",
    "tags": [],
    "hours": 3,
    "url": "../docs/deep-learning-foundations/2-8-hardware-for-ai-gpus-tpus-compute-economics",
    "summary": "Every framework in chapter 2.7 ultimately runs its forward pass, backward pass, and optimizer step (2.2) as matrix multiplications on physical hardware, and the choice of hardware changes what a model costs to train and to run. **GPUs**, originally built for graphics, became the default deep learning accelerator because their thousands of simple parallel cores suit the same matrix operation repeated across many data points at once; modern GPUs also add dedicated Tensor Cores for fast mixed-precision matrix multiply-accumulate. **TPUs** are Google's custom chips, built around a systolic array purpose-designed for matrix multiplication, trading general-purpose flexibility for efficiency on exactly the operations deep learning needs most. Training and inference stress this hardware differently: large-batch training tends to be compute-bound, while small-batch inference tends to be memory-bandwidth-bound, and because inference runs continuously against live traffic while training is a comparatively bounded, front-loaded cost, inference typically dominates a widely-deployed model's total lifetime compute cost.",
    "published": true,
    "presentationUrl": "../slides/2.8-Hardware-for-AI-Slides.pptx"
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
    "summary": "Every model in this curriculum from Phase 2 onward, from a small MLP to a full Transformer, computes on numbers, not text. **Tokenization** is the process of breaking raw text into a sequence of discrete units (words, sub-words, or characters), each assigned an integer ID from a fixed vocabulary. **Embeddings** then replace each ID with a dense vector of learned numbers, so that tokens used in similar contexts end up with similar vectors. This is the bridge between \"the customer's account was overdrawn\" as a string of characters and the numeric tensor a neural network actually consumes. The useful property that falls out of this is **vector semantics**: once words live in a vector space, similarity, analogy, and even simple arithmetic between word meanings become geometric operations, like measuring the angle between two arrows, rather than symbolic rules.",
    "published": true,
    "presentationUrl": "../slides/3.1-NLP-Fundamentals-Slides.pptx"
   },
   {
    "id": "3.2",
    "title": "From Word2Vec to Contextual Embeddings (BERT-Era Shift)",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-2-word2vec-to-contextual-embeddings-bert-era-shift",
    "summary": "Chapter 3.1 introduced the embedding matrix but left open how it is actually trained, and flagged its central limitation: one fixed vector per token regardless of context. **Word2Vec** (Mikolov et al., 2013) answered the training question first, turning the distributional hypothesis into a concrete, efficient prediction task, and became the default way to produce **static embeddings** for years. The context limitation remained until representations shifted from a fixed lookup table to a **function of the whole input sequence**: first ELMo's bidirectional LSTMs (2018), then, decisively, BERT's bidirectional Transformer encoder (2018-2019). A **contextual embedding** is not looked up, it is computed fresh for every occurrence of a token from its surrounding words, which is why \"bank\" gets different vectors in \"river bank\" and \"bank account\" once a model actually reads the sentence around it.",
    "published": true,
    "presentationUrl": "../slides/3.2-Word2Vec-to-Contextual-Slides.pptx"
   },
   {
    "id": "3.3",
    "title": "Language Modeling Objectives: Causal LM vs. Masked LM vs. Seq2Seq",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-3-language-modeling-objectives-causal-masked-seq2seq",
    "summary": "Chapter 3.2 established that BERT-style models compute contextual representations from a whole sequence, but did not say exactly what task they are trained to perform while doing it. There are three dominant **language modeling objectives**, and the choice between them is the single biggest factor in what a model ends up naturally good at. **Causal (autoregressive) language modeling** predicts each next token from only the tokens before it, which is what makes open-ended text generation possible. **Masked language modeling** hides random tokens and predicts them from full bidirectional context, which produces strong representations for understanding tasks but no natural way to generate new text. **Sequence-to-sequence (seq2seq)** modeling reads one full sequence with a bidirectional encoder and generates a separate output sequence with a causal decoder, which is the natural fit for transformation tasks like translation and summarization. Chapter 3.4 covers the model families (GPT, BERT, T5) built around exactly these three objectives.",
    "published": true,
    "presentationUrl": "../slides/3.3-Language-Modeling-Objectives-Slides.pptx"
   },
   {
    "id": "3.4",
    "title": "Evolution of LLMs: GPT / BERT / T5 Families, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-4-evolution-of-llms-gpt-bert-t5-families-compared",
    "summary": "Chapter 3.3 covered three language modeling objectives in the abstract. This chapter covers the actual model families each objective produced, and how each family evolved. **GPT** is a decoder-only architecture built on causal language modeling, evolving from GPT-1's proof that pretraining plus fine-tuning works for generation, through GPT-2 and GPT-3's discovery that scale alone unlocks zero-shot and few-shot task transfer, to GPT-4's multimodal, alignment-tuned form. **BERT** is an encoder-only architecture built on masked language modeling, evolving through RoBERTa (more data and compute, a dropped auxiliary objective), ALBERT (parameter-sharing for efficiency), and DeBERTa (a refined attention mechanism), all aimed at stronger fixed-input understanding rather than generation. **T5** and **BART** are encoder-decoder architectures built on seq2seq objectives, converging on the idea that every task, including classification, can be framed as generating text from text. The architecture a team picks is rarely a free choice, it is largely determined by which of these three families' pretraining objective matches the task.",
    "published": true,
    "presentationUrl": "../slides/3.4-GPT-BERT-T5-Families-Slides.pptx"
   },
   {
    "id": "3.5",
    "title": "Tokenizers Deep Dive: BPE, WordPiece, SentencePiece",
    "tags": [],
    "hours": 4,
    "url": "../docs/nlp-llm-foundations/3-5-tokenizers-deep-dive-bpe-wordpiece-sentencepiece",
    "summary": "Chapter 3.1 introduced tokenization as a pipeline step without specifying how a tokenizer actually builds its vocabulary. This chapter covers the three subword segmentation algorithms behind nearly every production tokenizer in use today. **Byte Pair Encoding (BPE)** starts from individual characters (or bytes) and repeatedly merges whichever adjacent pair occurs most frequently in the training corpus, a purely frequency-driven, bottom-up process; GPT-family models use a byte-level variant that guarantees any input string is encodable with no unknown-token fallback ever required. **WordPiece** follows the same bottom-up merge structure as BPE but scores each candidate merge by how much it increases the training corpus's likelihood rather than by raw frequency alone, and is the tokenizer BERT uses. **SentencePiece** is a tokenizer framework, not a single algorithm: it treats input as a raw stream of characters, including whitespace as an ordinary symbol, which makes it language-independent, and it can run either BPE-style merging or a genuinely different algorithm, the Unigram language model tokenizer, which starts from a large candidate vocabulary and prunes it down rather than building it up. T5, mT5, ALBERT, and XLNet use SentencePiece. The choice between these algorithms is rarely visible to a model's end user, but it shapes vocabulary size, sequence length, out-of-vocabulary robustness, and multilingual behavior in ways that matter operationally.",
    "published": true,
    "presentationUrl": "../slides/3.5-Tokenizers-Deep-Dive-Slides.pptx"
   },
   {
    "id": "3.6",
    "title": "Scaling Laws & Emergent Abilities",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-6-scaling-laws-emergent-abilities",
    "summary": "Chapter 3.4 covered how model families differ architecturally. This chapter covers a separate question: given a fixed amount of training compute, how should it be spent, and does scaling a model up ever change its behavior in kind, not just in degree. Kaplan et al. (2020) found that a language model's test loss falls as a smooth power law in model size, dataset size, and compute, holding across many orders of magnitude, and their results were initially read as favoring larger models trained on comparatively less data. Chinchilla (Hoffmann et al., 2022) corrected this: compute-optimal training scales model size and training data roughly together rather than favoring size, and many contemporary large models, trained under the earlier heuristic, were undertrained relative to their size. A 70-billion-parameter Chinchilla model trained on proportionally more data outperformed the 280-billion-parameter Gopher model trained under the older heuristic, using the same training compute budget. Separately, Wei et al. (2022) documented **emergent abilities**: specific capabilities, such as certain multi-step arithmetic tasks, that appear only above a scale threshold rather than improving smoothly as scale increases. A widely discussed follow-up (Schaefer et al., 2023) argues that at least some of this apparent emergence is an artifact of the evaluation metric used rather than a genuine change in the underlying model, an important and still-debated distinction for anyone deciding how to evaluate a model before deploying it.",
    "published": true,
    "presentationUrl": "../slides/3.6-Scaling-Laws-Emergent-Abilities-Slides.pptx"
   },
   {
    "id": "3.7",
    "title": "The 2026 Model Landscape: Open vs. Closed, Size Classes, Choosing a Base Model",
    "tags": [],
    "hours": 3,
    "url": "../docs/nlp-llm-foundations/3-7-2026-model-landscape-open-vs-closed-size-classes-choosing-a-base-model",
    "summary": "Chapter 3.4 covered how model families differ by architecture and training objective. This chapter covers a separate, practical question: how a team actually chooses a specific model to deploy, across three related dimensions. **Open versus closed** describes whether a model's trained weights can be downloaded and self-hosted (open-weight) or are usable only through a vendor's API (closed). Closed frontier models, from vendors such as OpenAI, Anthropic, and Google, are accessed entirely through an API, with the vendor controlling hosting and versioning. Open-weight models, from vendors such as Meta, DeepSeek, Alibaba's Qwen team, and Mistral, can be downloaded and run on infrastructure the deploying organization controls, but \"open-weight\" is not synonymous with \"unrestricted\": license terms vary considerably, from genuinely permissive licenses like Apache 2.0 or MIT to conditional community licenses. Meta's Llama 4 license, for example, requires requesting a separate license from Meta if a licensee's products or services exceeded 700 million monthly active users as of the Llama 4 release date. **Size class** is a second, largely independent dimension: frontier or flagship models offer the highest capability at the highest cost and latency, mid-size models trade some capability for lower cost and self-hosting feasibility, and small or edge models trade further capability for the ability to run on limited hardware, including on-device. Choosing a base model means deciding across openness, size class, and licensing together, not any one dimension alone.",
    "published": true,
    "presentationUrl": "../slides/3.7-2026-Model-Landscape-Slides.pptx"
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
    "summary": "Chapter 1.2 introduced generative AI as one layer in the AI taxonomy: systems that produce new content rather than a label. This chapter opens up what \"generative\" actually means mechanically. A **discriminative model** learns a direct mapping from input to output, typically approximating P(label given input), and never represents how the input data itself was produced. A **generative model** instead learns, explicitly or implicitly, something about the distribution the data itself came from, which is what lets it sample new, never-before-seen examples rather than only label existing ones. This single distinction is why a discriminative fraud classifier can tell you a transaction looks suspicious but cannot produce a new synthetic transaction, while a generative model can produce entirely new text, images, or data that never previously existed. Generative models further split into **explicit-density** models, which compute a real probability for each output they produce (an autoregressive LLM, covered in Phase 3), and **implicit-density** models, which learn only to sample convincingly without ever computing an explicit probability (a GAN, covered in the next chapter). No single generative model family available today gets high sample quality, full coverage of the data's diversity, and fast sampling all at once, a tension known as the generative learning trilemma, which is why chapter 4.2 covers several structurally different families rather than one dominant approach.",
    "published": true,
    "presentationUrl": "../slides/4.1-Generative-vs-Discriminative-Slides.pptx"
   },
   {
    "id": "4.2",
    "title": "Generative Model Families Compared: LLMs, Diffusion Models, GANs, VAEs",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-2-generative-model-families-compared-llms-diffusion-gans-vaes",
    "summary": "Chapter 4.1 split generative models into explicit-density and implicit-density, and named the generative learning trilemma: no family gets high sample quality, full data diversity, and fast sampling all at once. This chapter puts four concrete families on that map. **Autoregressive LLMs** (3.3) compute an exact, tractable probability one token at a time, the same explicit-density mechanism whether the output is text or, less commonly, pixels. **Generative Adversarial Networks (GANs)** are implicit-density: a generator and a discriminator train against each other, producing fast, sharp samples at the cost of the mode-collapse risk covered in 4.1. **Variational Autoencoders (VAEs)** are explicit-density too, but only approximately: an encoder compresses input into a compact latent distribution and a decoder reconstructs from it, trained by maximizing a lower bound on the likelihood rather than the exact likelihood itself. **Diffusion models** learn to reverse a gradual noising process step by step, and as of 2026 are the dominant family for high-quality image, video, and audio generation, because their combination of quality and diversity outweighs their sampling-speed cost for those modalities, especially once fast-sampling techniques like distillation are applied.",
    "published": true,
    "presentationUrl": "../slides/4.2-Generative-Model-Families-Slides.pptx"
   },
   {
    "id": "4.3",
    "title": "How LLMs Generate Text: Decoding Strategies",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-3-how-llms-generate-text-decoding-strategies",
    "summary": "An autoregressive LLM (3.3, 4.1) computes an exact probability distribution over every possible next token at each step, but that distribution alone does not produce text; a **decoding strategy** is the algorithm that turns those probabilities into an actual chosen sequence. **Greedy decoding** always picks the single highest-probability token; it is cheap and deterministic but, along with **beam search**, which tracks several candidate sequences at once, tends toward repetitive, generic text because maximizing likelihood at every step does not actually match how real human text is distributed. **Temperature**, **top-k sampling**, and **nucleus (top-p) sampling** instead introduce controlled randomness, producing text statistically closer to human writing at the cost of determinism. **Speculative decoding** is a separate axis entirely: not a choice about which token to pick, but a technique for producing the exact same output faster, using a small draft model to propose several tokens that the full model verifies in one pass.",
    "published": true,
    "presentationUrl": "../slides/4.3-Decoding-Strategies-Slides.pptx"
   },
   {
    "id": "4.4",
    "title": "Multimodal Generative AI: Text-to-Image, Text-to-Video, Speech",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-4-multimodal-generative-ai-text-to-image-text-to-video-speech",
    "summary": "The model families from 4.2 and the decoding mechanisms from 4.3 are not tied to text alone; this chapter follows them into images, video, and speech. **Text-to-image** generation conditions a diffusion model (4.2) on a text prompt using cross-attention to a text encoder's embedding (such as CLIP's or a large language model's), strengthened at sampling time by **classifier-free guidance**, a technique that sharpens prompt adherence without needing a separate classifier. **Text-to-video** extends the same diffusion mechanism across a temporal dimension in addition to space, the added complexity being frame-to-frame consistency, which one prominent architecture addresses by treating video as spacetime patches processed by a diffusion transformer rather than by generating independent frames. **Text-to-speech**, by contrast, frequently abandons diffusion for the **autoregressive, token-based mechanism** from 3.3 and 4.1: a neural audio codec first compresses raw audio into discrete tokens, and a language model then generates new audio one token at a time, conditioned on text and, often, a short reference clip of a target voice. Which mechanism wins is not fixed by modality; it follows the same trade-offs the generative learning trilemma (4.1) already established.",
    "published": true,
    "presentationUrl": "../slides/4.4-Multimodal-Generative-AI-Slides.pptx"
   },
   {
    "id": "4.5",
    "title": "Context Windows, Memory Limits & Cost/Latency Trade-offs",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-5-context-windows-memory-limits-cost-latency-tradeoffs",
    "summary": "An LLM's **context window** is the maximum number of tokens, input and output combined, it can process at once, bounded both by its positional encoding scheme and by the raw compute and memory cost of self-attention (2.5), which scales quadratically with sequence length. Processing the prompt (**prefill**) is compute-bound and grows quadratically; generating each new token afterward (**decode**, 4.3) instead requires reading a **KV cache**, the stored keys and values for every prior token, whose memory footprint grows linearly with sequence length and whose repeated reads make decode memory-bandwidth-bound rather than compute-bound. Longer context is therefore never free: it raises prefill latency, decode latency, and, on a hosted API, dollar cost, all at once. FlashAttention computes the exact same attention output with far less memory traffic; RoPE and ALiBi extend how well a model generalizes to sequences longer than it was trained on; grouped-query attention shrinks the KV cache itself; and retrieval, previewed here and covered fully in Phase 6, sidesteps the problem entirely by fetching only the relevant material instead of lengthening the context at all.",
    "published": true,
    "presentationUrl": "../slides/4.5-Context-Windows-Cost-Latency-Slides.pptx"
   },
   {
    "id": "4.6",
    "title": "Hallucination: Causes, Types, and Mitigation Strategies (Primer)",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-6-hallucination-causes-types-mitigation-strategies-primer",
    "summary": "**Hallucination** is an LLM generating content that is false or unsupported, stated with the same fluent confidence as accurate output. Ji et al. split it into **intrinsic hallucination** (the output directly contradicts a given source) and **extrinsic hallucination** (the output cannot be verified from the source at all, whether or not it happens to be true). Hallucination is not simply a bug to be patched away: Kalai and Vempala show that even a well-calibrated model trained on entirely accurate data must hallucinate at some baseline rate on facts that appeared rarely in training, and a 2025 OpenAI paper argues hallucination persists in deployed systems partly because standard evaluation scores a wrong, confident answer no worse than an honest \"I don't know,\" rewarding guessing over calibrated abstention. Exposure bias from training (3.3) and randomness from sampling-based decoding (4.3) further compound the base rate. Detection methods like SelfCheckGPT and semantic entropy catch likely hallucinations after the fact by sampling multiple outputs; mitigation techniques like Chain-of-Verification and retrieval-augmented generation, previewed here and covered fully in Phase 6, intervene earlier, at generation time or by grounding the model in external evidence.",
    "published": true,
    "presentationUrl": "../slides/4.6-Hallucination-Primer-Slides.pptx"
   },
   {
    "id": "4.7",
    "title": "Responsible GenAI: Content Safety, Watermarking, Provenance",
    "tags": [],
    "hours": 3,
    "url": "../docs/generative-ai-foundations/4-7-responsible-genai-content-safety-watermarking-provenance",
    "summary": "Responsible GenAI in production rests on three complementary layers, none sufficient alone. **Content safety** works before and during generation: red-teaming (human or automated) probes a model for harmful failure modes before deployment, and runtime moderation classifiers such as Llama Guard screen both prompts and outputs against a harm taxonomy. **Watermarking** embeds a statistical signal directly into generated content so it can later be identified as AI-generated: Kirchenbauer et al.'s scheme biases token sampling (4.3) toward a pseudorandomly chosen \"green list,\" while Google DeepMind's SynthID uses a tournament-sampling scheme that better preserves the model's original output distribution, with a separate SynthID variant embedding an imperceptible signal directly into image and video pixel data (4.4). **Provenance** takes a different approach entirely: the C2PA standard attaches a cryptographically signed manifest to a piece of media recording its creation and edit history, including AI tool involvement, which is tamper-evident but, unlike a watermark, can be stripped if the metadata itself is removed. Each layer defends against a different failure mode and a different adversary, and regulation such as the EU AI Act's Article 50 increasingly requires some combination of them for AI-generated content specifically.",
    "published": true,
    "presentationUrl": "../slides/4.7-Responsible-GenAI-Slides.pptx"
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
    "summary": "Prompting is how a task is communicated to an LLM without updating any of its weights. In **zero-shot** prompting, the prompt contains only a natural-language task description; in **few-shot** prompting, it also includes a handful of worked input-output examples, letting the model infer the task's format from demonstrations rather than instructions alone (Brown et al., in-context learning, no gradient updates in either case). **Instruction tuning** (FLAN, Wei et al., 2021) fine-tunes a model on many tasks phrased as instructions, teaching it to generalize to new, unseen instructions in a zero-shot setting rather than needing examples to infer the expected format. A further step, reinforcement learning from human feedback (InstructGPT, Ouyang et al., 2022, previewed here and covered fully in Phase 7), trains a model specifically to follow a user's actual intent, closing the gap between a raw pretrained base model, which treats a prompt as a text-continuation problem, and a model that reliably obeys a plain instruction. Even with a capable, instruction-tuned model, few-shot prompts remain sensitive to how they are built: example order (Lu et al., 2021) and systematic biases toward majority, recent, or common labels (Zhao et al., 2021) can swing accuracy substantially, and semantically similar example selection (Liu et al., 2021) outperforms random choice.",
    "published": true,
    "presentationUrl": "../slides/5.1-Prompting-Fundamentals-Slides.pptx"
   },
   {
    "id": "5.2",
    "title": "Advanced Prompting Patterns: Chain-of-Thought, Self-Consistency, Tree-of-Thought",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-2-advanced-prompting-patterns-chain-of-thought-self-consistency-tree-of-thought",
    "summary": "Chain-of-thought (CoT) prompting (Wei et al., 2022) writes out intermediate reasoning steps in few-shot examples instead of just final answers, substantially improving multi-step reasoning, an effect that emerges mainly around 100 billion or more parameters (3.6) and can actively hurt smaller models, which tend to produce fluent but illogical reasoning chains. Zero-shot CoT (Kojima et al., 2022) shows that simply appending \"Let's think step by step,\" with no worked examples at all, elicits similar step-by-step reasoning and dramatically improves accuracy over a plain zero-shot prompt (5.1). Self-consistency (Wang et al., 2022/2023) goes further: instead of committing to one greedily decoded reasoning path, it samples several diverse paths via temperature or nucleus sampling (4.3) and takes a majority vote over their final answers, discarding the reasoning text itself. Tree-of-thought (Yao et al., 2023) generalizes this further still, maintaining a tree of intermediate reasoning steps, scoring how promising each partial path looks, and using search with backtracking to abandon unpromising branches, something neither chain-of-thought nor self-consistency ever do. Each technique adds reliability at the cost of more inference calls, and none of them guarantees that a fluent-sounding reasoning trace actually reflects how the model arrived at its answer (Turpin et al., 2023).",
    "published": true,
    "presentationUrl": "../slides/5.2-Advanced-Prompting-Patterns-Slides.pptx"
   },
   {
    "id": "5.3",
    "title": "Structured Outputs & Tool/Function Calling, the Basics",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-3-structured-outputs-tool-function-calling-basics",
    "summary": "Asking a model to \"output JSON\" purely through prompt wording gives no guarantee it actually will: the result can arrive wrapped in prose, missing a field, or using the wrong type. Native tool and function calling, introduced by OpenAI in June 2023 and by Anthropic's tool use feature, is a distinct API primitive: the caller supplies one or more tool schemas alongside the prompt, and the model returns a structured call to a specific tool with typed arguments, or a plain response if no tool is needed. OpenAI's Structured Outputs mode (2024) goes a step further, using constrained decoding to restrict token sampling at each step to only what a target JSON schema allows, reporting 100% schema-valid outputs in its own evaluations versus under 40% for prompting alone. None of this guarantees the values inside a schema-valid call are correct: a syntactically perfect tool call can still name the wrong tool or hallucinate a plausible-looking argument. The ReAct pattern (Yao et al., 2022) interleaves reasoning with tool actions and their observations across multiple steps, the conceptual ancestor of today's agent tool-calling loops, and Gorilla (Patil et al., 2023) showed that fine-tuning a model specifically for API-calling accuracy, together with retrieval over the available API pool, meaningfully reduces hallucinated calls.",
    "published": true,
    "presentationUrl": "../slides/5.3-Structured-Outputs-Tool-Calling-Slides.pptx"
   },
   {
    "id": "5.4",
    "title": "Structured Output Enforcement & Constrained Decoding, Deep Dive",
    "tags": [
     "v3"
    ],
    "hours": 4,
    "url": "../docs/prompt-engineering/5-4-structured-output-enforcement-constrained-decoding-deep-dive",
    "summary": "Constrained decoding guarantees schema-valid output by masking the model's own vocabulary at every decoding step, not by asking nicely: a target JSON Schema or regular expression is compiled into a grammar, and at each step only the tokens that keep the output on a path consistent with that grammar are left available to sample from, everything else is excluded before sampling even happens (Geng et al., 2023; OpenAI, 2024). Because grammars are naturally defined over characters while models generate subword tokens, a real implementation has to solve a tokenization-boundary problem: the same string can tokenize multiple ways, so the grammar has to be reasoned about at the token level, not just the character level (Geng et al., 2023). Outlines (Willard and Louf, 2023) formalizes this by compiling a schema or regex into a finite-state machine and precomputing which tokens are valid from each state, guaranteeing structural validity without any retries. XGrammar (Dong et al., 2024) makes this fast enough for production by precomputing which tokens can be checked independent of context, reporting large speedups over earlier engines. None of this touches semantic correctness: OpenAI's own documentation states plainly that a model using Structured Outputs \"may still make mistakes within the values of the JSON object,\" a limitation no grammar can fix, and the first request against a new schema typically pays a real, if since-cached, compilation cost.",
    "published": true,
    "presentationUrl": "../slides/5.4-Constrained-Decoding-Deep-Dive-Slides.pptx"
   },
   {
    "id": "5.5",
    "title": "System Prompts, Guardrails & Prompt-Injection Defense",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-5-system-prompts-guardrails-prompt-injection-defense",
    "summary": "A system prompt is meant to carry more authority than a user message, but until recently most models had no trained notion of that hierarchy at all, treating a system prompt, a user message, and text pulled from a retrieved webpage as equally persuasive. Simon Willison named the resulting vulnerability prompt injection in 2022: untrusted input gets interpreted as an instruction instead of as data, the same shape of bug as a SQL injection. Greshake et al. (2023) showed this does not require a user typing anything malicious at all: indirect prompt injection hides instructions inside third-party content a model later reads, such as a webpage, email, or document, and demonstrated working attacks against a GPT-4-powered Bing Chat. The Bing \"Sydney\" incident from February 2023, where a user got the system to reveal its confidential codename and internal rules, is a well-known illustration of the same underlying gap. Two complementary defenses have emerged: training the model itself to prioritize instructions by source, an instruction hierarchy (Wallace et al., 2024, OpenAI), and architectural privilege separation, treating anything retrieved or returned by a tool as untrusted data rather than as an instruction, reinforced by external guardrail classifiers such as Llama Guard or frameworks such as NeMo Guardrails. None of these fully closes the gap on its own; defense in depth across all of them is the current state of practice.",
    "published": true,
    "presentationUrl": "../slides/5.5-System-Prompts-Guardrails-Slides.pptx"
   },
   {
    "id": "5.6",
    "title": "Prompt Optimization & Evaluation (Versioning, A/B Testing Prompts)",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-6-prompt-optimization-evaluation-versioning-ab-testing",
    "summary": "A prompt that was tweaked until it looked good on a handful of examples is not the same thing as a prompt that has been evaluated. Treating prompt changes like code changes means giving every prompt a version history, a held-out \"golden\" dataset of representative cases it must keep passing, and a grading method that can actually tell a better response from a worse one at scale, whether that grading is exact-match code, a human reviewer, or another model acting as judge. Zheng et al. (2023) found that a strong model judging another model's output agrees with human preference about as often as humans agree with each other, roughly 85% versus 81%, but also documented real biases in that judgment: a preference for certain answer positions, a preference for longer answers regardless of quality, and a tendency to favor a model's own outputs. Liu et al.'s G-Eval (2023) improves judge quality further with a chain-of-thought-plus-form-filling grading procedure. Commercial tooling such as LangSmith, PromptLayer, and Weights & Biases Weave now treat prompts as versioned, diffable artifacts that can be tagged for staged rollout and tested against a dataset before deployment, the same discipline as a code review and a regression suite. Comparing two prompt variants in production, an A/B test, needs the same statistical caution as any other online experiment: a visible difference in pass rate on a small sample is not evidence of a real difference without a power analysis and a significance test behind it. A newer approach treats the prompt itself as an optimizable parameter rather than hand-tuned text, letting an algorithm search for or compile a better one, as in Zhou et al.'s automatic prompt engineering (2022) and Khattab et al.'s DSPy (2023).",
    "published": true,
    "presentationUrl": "../slides/5.6-Prompt-Optimization-Evaluation-Slides.pptx"
   },
   {
    "id": "5.7",
    "title": "Architecture Patterns for Your First LLM App",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-7-architecture-patterns-for-your-first-llm-app",
    "summary": "A single call to a model API is a prototype, not a product. Bornstein and Radovanovic's widely cited reference architecture for LLM applications (a16z, June 2023) named the layers that sit around that call once an app has real users: an orchestration framework to assemble prompts, tools, and conversation history; an LLM cache to avoid paying for the same question twice; an LLM gateway to keep the app running when a single model provider has an outage; a logging and observability layer to trace what a multi-step request actually did; and a validation layer to catch a bad output before it reaches a user, the guardrail discipline covered in 5.5. Two API-level facts shape all of this: chat completion APIs are stateless per request, so the calling application, not the API, is responsible for resending conversation history every turn, and both OpenAI and Anthropic explicitly recommend exponential backoff for handling rate-limit errors rather than naive immediate retries. Streaming a response token by token, over server-sent events, reduces how long a user waits before seeing anything, at the real cost of making that partial output harder to moderate before it reaches them. None of this is retrieval or multi-step autonomous behavior yet, those are Phase 6 and Phase 8 territory, but a first LLM app that skips this scaffolding does not survive contact with real traffic.",
    "published": true,
    "presentationUrl": "../slides/5.7-LLM-App-Architecture-Patterns-Slides.pptx"
   },
   {
    "id": "5.8",
    "title": "Prompting vs. Fine-Tuning vs. RAG, A Decision Framework",
    "tags": [],
    "hours": 3,
    "url": "../docs/prompt-engineering/5-8-prompting-vs-fine-tuning-vs-rag-decision-framework",
    "summary": "Three different tools solve three different problems, and reaching for the wrong one is the most common architectural mistake in a first LLM app. Prompting, writing clear instructions and a few in-context examples, is the cheapest to try and should be tried first: OpenAI's own guidance states plainly that \"the prompt engineering process may be all you need in order to get great results for your use case.\" Retrieval-augmented generation (RAG) exists because a model's parametric knowledge is frozen at training time; Lewis et al.'s original RAG paper (2020) names the core limitation directly, that a pretrained model's \"ability to access and precisely manipulate knowledge is still limited,\" and that \"providing provenance for their decisions and updating their world knowledge remain open research problems.\" RAG solves exactly that: it grounds a response in retrieved, current, citable documents. Fine-tuning solves a different problem entirely, baking a behavior, format, or narrow skill into the model's weights so it no longer needs to be re-explained in every prompt, at the cost of needing labeled training data, compute, and retraining whenever that behavior needs to change. None of these three approaches is a strict replacement for either of the others, and production systems routinely combine them, most notably fine-tuning a model specifically to make better use of retrieved context, an approach the RAFT paper (Zhang et al., 2024) demonstrates directly. This chapter is a decision framework for choosing and combining them; the mechanics of RAG retrieval pipelines and fine-tuning techniques are covered in full in Phase 6 and Phase 7.",
    "published": true,
    "presentationUrl": "../slides/5.8-Prompting-vs-FineTuning-vs-RAG-Slides.pptx"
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
    "summary": "A pretrained language model genuinely does store knowledge in its weights, and it stores more of it than most people expect: Petroni et al. (2019) documented \"the surprisingly strong ability of these models to recall factual knowledge without any fine-tuning,\" and Roberts et al. (2020) showed that this ability \"scales with model size\" enough to perform \"competitively with open-domain systems that explicitly retrieve answers from an external knowledge source.\" That parametric knowledge is real, but it is also bounded in four specific ways this chapter names directly: it is frozen at whatever moment training stopped, it carries no source a reader can check, it is learned unevenly (Petroni again: \"certain types of factual knowledge are learned much more readily than others\"), and updating it is neither cheap nor safe, since naive retraining risks catastrophic forgetting and even surgical editing techniques operate on knowledge that Meng et al. (2022) found localized in specific \"middle-layer feed-forward modules,\" not stored as a simple lookup table. Retrieval-augmented generation exists because of exactly this gap. Lewis et al.'s foundational 2020 paper is blunt about it: a pretrained model's \"ability to access and precisely manipulate knowledge is still limited,\" and \"providing provenance for their decisions and updating their world knowledge remain open research problems.\" RAG answers all four limits at once by pairing the model's parametric memory with a non-parametric, swappable, citable knowledge store queried fresh at every request. This chapter establishes why that pairing matters before Phase 6's later chapters build the retrieval pipeline itself.",
    "published": true,
    "presentationUrl": "../slides/6.1-Why-RAG-Limits-of-Parametric-Knowledge-Slides.pptx"
   },
   {
    "id": "6.2",
    "title": "Embeddings & Vector Search Foundations",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-2-embeddings-vector-search-foundations",
    "summary": "Retrieval, the process Chapter 6.1 established RAG depends on, only works if a system can tell which pieces of a knowledge store are actually relevant to a question, and matching on keywords alone misses paraphrases, synonyms, and anything phrased differently from the source text. Embeddings solve this by turning text into a fixed-size vector of numbers positioned so that texts with similar meaning land near each other in that vector space, an idea that traces back to Mikolov et al.'s word2vec (2013), which showed it \"takes less than a day to learn high quality word vectors from a 1.6 billion words data set\" and reaches \"state-of-the-art performance on our test set for measuring syntactic and semantic word similarities.\" Reimers and Gurevych's Sentence-BERT (2019) carried the same idea from single words to full sentences and made it fast enough to use at retrieval scale, cutting the cost of finding the most similar pair among 10,000 sentences \"from 65 hours with BERT / RoBERTa to about 5 seconds,\" a speedup of roughly four to five orders of magnitude achieved by fine-tuning a siamese network to produce comparable, directly-comparable vectors instead of running every pair through the full model. But a vector space alone does not make retrieval fast: once a knowledge store holds millions or billions of vectors, finding the nearest ones by brute force runs into the curse of dimensionality, and Indyk and Motwani's 1998 analysis of exactly this problem found that standard indexing structures \"provide little improvement over the brute-force algorithm\" as dimensionality grows. Approximate nearest neighbor (ANN) algorithms, HNSW's navigable graphs, IVF's space-partitioning clusters, and product quantization's compressed codes, exist to trade a small amount of exactness for search that stays fast and memory-efficient at scale. This chapter covers both halves of the pipeline 6.1 gestured at: how text becomes a vector, and how the right vector gets found quickly once there are too many of them to check one by one.",
    "published": true,
    "presentationUrl": "../slides/6.2-Embeddings-Vector-Search-Foundations-Slides.pptx"
   },
   {
    "id": "6.3",
    "title": "Vector Databases Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-3-vector-databases-compared",
    "summary": "Chapter 6.2 covered how an embedding gets compared to another and how algorithms like HNSW, IVF, and product quantization avoid scanning every vector to find the closest ones. None of that is a product on its own. A vector database is what wraps an ANN index with everything a production system actually needs around it: inserting and deleting vectors without rebuilding the whole structure, filtering by metadata alongside similarity, isolating one tenant's data from another's, and surviving a restart. Four deployment archetypes cover most of what teams actually reach for. Fully managed, serverless systems like Pinecone separate storage from compute entirely, storing vectors in \"immutable files called slabs\" in \"distributed object storage that provides virtually unlimited scalability.\" Self-hosted, distributed systems like Milvus take a similar disaggregation and put it on infrastructure a team runs itself, splitting \"stream processing into Streaming Node and batch processing into Query Node and Data Node.\" Systems like pgvector add vector search directly to a database many teams already run, trading some raw performance for the ability to keep vectors and relational data in the same ACID-compliant store. And embedded systems like Chroma run in-process or as a lightweight local server, built on the observation that \"object storage is an order of magnitude cheaper than a replicated set of SSDs,\" a tradeoff worth making in exchange for higher per-request latency. Metadata filtering, the kind Qdrant builds around a \"rich set of conditions\" combined with `should`, `must`, and `must_not` clauses, and hybrid search, which fuses dense vector results with sparse keyword results, often matter as much as which ANN algorithm sits underneath. Benchmarking projects like VectorDBBench measure queries per second, P99 latency, recall, and cost together for exactly this reason: a system that wins on one axis routinely loses on another. This chapter builds a selection framework around those axes rather than naming one winner.",
    "published": true,
    "presentationUrl": "../slides/6.3-Vector-Databases-Compared-Slides.pptx"
   },
   {
    "id": "6.4",
    "title": "RAG Architecture Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/rag-knowledge-systems/6-4-rag-architecture-deep-dive",
    "summary": "Chapter 6.3 covered the vector database: a system that stores embeddings and answers similarity queries at scale. That database only earns its keep because of everything that happens before a document ever reaches it and everything that happens after a query leaves it. Before storage, ingestion turns a raw file, a PDF, a scanned form, an HTML page, into structured content a chunker can actually work with, tools built for this stage describe their job as \"extraction of structured content from raw, unstructured documents,\" followed by cleaning and a chunking pass built on \"deep understanding of document formats\" rather than blind character counting. Chunking itself is not one technique but several, each trading accuracy against complexity differently. Recursive character splitting tries a list of separators in order, by default `[\"\\n\\n\", \"\\n\", \" \", \"\"]`, falling back to a smaller unit only when a larger one does not fit. Semantic chunking instead compares the embedding similarity of consecutive sentences and places a boundary wherever that similarity drops past a configurable percentile threshold. Parent-document retrieval, sometimes called small-to-big, resolves a real tension directly: \"you may want to have small documents, so that their embeddings can most accurately reflect their meaning,\" but \"you want to have long enough documents that the context of each chunk is retained,\" so it indexes small chunks for accurate matching and returns their larger parent documents once one is found. After retrieval narrows millions of vectors to a shortlist, most production systems add a second, slower pass: a cross-encoder reranker feeds the query and each candidate through the same network together and outputs \"a single score between 0 and 1 indicating how relevant the document is,\" a step too expensive to run over an entire collection but cheap over the roughly 100 candidates retrieval already produced. Where that reranked evidence lands in the final prompt matters too: a 2023 study by researchers at Stanford, UC Berkeley, and Samaya AI found that \"performance is often highest when relevant information occurs at the beginning or end of the input context,\" and \"significantly degrades when models must access relevant information in the middle of long contexts, even for explicitly long-context models.\" Generation is the last stage and the one users actually see: assembling retrieved chunks into a prompt, instructing the model to answer only from what it was given, and grounding every claim in a specific passage so a user can verify it rather than take it on faith, the way citation features return \"the exact passages that support each claim.\" This chapter walks the whole pipeline in order: ingestion, chunking, retrieval, reranking, and generation.",
    "published": true,
    "presentationUrl": "../slides/6.4-RAG-Architecture-Deep-Dive-Slides.pptx"
   },
   {
    "id": "6.5",
    "title": "Advanced RAG Patterns",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-5-advanced-rag-patterns",
    "summary": "Chapter 6.3 introduced hybrid search, fusing dense vector results with sparse keyword results, and Chapter 6.4 walked the full mechanical pipeline from ingestion through chunking, retrieval, reranking, and grounded generation. Both chapters still treat the query and the index as fixed: whatever a user types is what gets embedded and searched, once, against whatever got chunked and stored. This chapter covers three patterns that change those assumptions, each aimed at a failure mode the mechanical pipeline cannot fix on its own. Hypothetical Document Embeddings (HyDE) addresses a query that is too short or too differently worded from the documents that would answer it: rather than embedding the query directly, an \"instruction-following language model (e.g. InstructGPT)\" first generates \"a hypothetical document\" that captures what a good answer would look like, and an \"unsupervised contrastively learned encoder (e.g. Contriever)\" embeds that hypothetical document instead, so the search runs against something shaped like an answer rather than a terse question, with this second step grounding \"the generated document to the actual corpus, with the encoder's dense bottleneck filtering out the incorrect details.\" GraphRAG addresses questions no single chunk can answer at all: instead of indexing only chunks, it builds an \"LLM-generated knowledge graph\" from the entities and relationships in a source dataset, applies \"hierarchical clustering of the graph using the Leiden technique\" to detect communities, and summarizes each one, enabling a global search \"for reasoning about holistic questions about the corpus by leveraging the community summaries\" alongside a local search \"for reasoning about specific entities by fanning-out to their neighbors and associated concepts.\" Agentic RAG addresses questions a single retrieval pass, however well reranked, cannot resolve on its own: an LLM can decompose a complex query into sub-questions and retrieve for each one separately, interleave reasoning and retrieval the way ReAct does, generating \"verbal reasoning traces and text actions in an interleaved manner,\" or learn, as Self-RAG does, to retrieve \"on-demand\" and critique its own output using \"special tokens, called reflection tokens.\" None of these patterns replace the pipeline Chapter 6.4 covered; each one wraps around it, changing what gets searched, what gets indexed, or how many times retrieval runs before an answer gets generated.",
    "published": true,
    "presentationUrl": "../slides/6.5-Advanced-RAG-Patterns-Slides.pptx"
   },
   {
    "id": "6.6",
    "title": "Knowledge Graphs + LLMs",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-6-knowledge-graphs-and-llms",
    "summary": "Chapter 6.5 used a knowledge graph as one ingredient in GraphRAG: an LLM read a corpus, built a graph, clustered it into communities, and reasoned over community summaries. This chapter goes underneath that pattern to the graph itself. A knowledge graph, at its core, is \"an organized representation of real-world entities and their relationships,\" where relationships are \"stored directly in the database rather than re-generating them using joins in queries\" the way a relational database does. Two structural conventions dominate how that representation gets built: RDF triple stores decompose every fact into a subject-predicate-object triple and are queried with SPARQL, while labeled property graphs attach properties directly to nodes and relationships and are queried with Cypher, and \"because of the atomic decomposition of the data and RDF, you typically have longer patterns when you perform queries\" against a triple store than against a property graph. Building a graph from raw text now typically means instructing an LLM with a schema, \"you can specify a schema with allowed nodes and relationships, as well as properties and additional extraction instructions,\" and the model returns the result as \"structured JSON\" a graph database can store directly. That extraction creates a problem the mechanical pipeline from Chapter 6.4 never had to face: the same person can appear as different name variants across different documents, and entity resolution exists specifically because \"we ideally want a single real-world entity to be represented with a single node.\" Once a graph exists, two very different techniques let a model use it beyond reading it: knowledge graph embeddings, vector representations of entities and relationships, \"used to predict missing links,\" and Text2Cypher, which translates a plain-language question directly into a graph query so an agent can \"ground its insights in actual domain knowledge\" rather than retrieving a pre-written summary. This chapter walks all four: a knowledge graph's structure, how one gets built, why entity resolution is a genuine engineering problem, and the two distinct ways a model interacts with a graph once it exists.",
    "published": true,
    "presentationUrl": "../slides/6.6-Knowledge-Graphs-and-LLMs-Slides.pptx"
   },
   {
    "id": "6.7",
    "title": "Caching Infrastructure for GenAI & Agents",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-7-caching-infrastructure-for-genai-and-agents",
    "summary": "Every chapter so far in Phase 6 has assumed a request runs the full pipeline: embed, retrieve, rerank, generate, maybe a graph query or an agentic loop on top. None of that is free, and a surprising fraction of it is repeated work. This chapter covers three distinct layers of caching that avoid paying for that repetition twice, each with a different match requirement and a different risk profile. Prompt caching works at the token level: \"prompt caching optimizes your API usage by allowing resuming from specific prefixes in your prompts,\" checking whether \"a prompt prefix, up to a specified cache breakpoint, is already cached from a recent query\" and reusing it if so, but only when \"cache hits require 100% identical prompt segments\" up to that breakpoint, an exact-match mechanism that reduces the price of a cache read to roughly a tenth of the base input price. Semantic caching relaxes that exact-match requirement: it \"employs embedding algorithms to convert queries into embeddings and uses a vector store for similarity search,\" returning a cached response for a query that merely resembles a past one rather than matching it exactly, because \"using an exact match approach for LLM caches is less effective due to the complexity and variability of LLM queries, resulting in a low cache hit rate.\" That flexibility is also where the danger lives: two queries can sit at a similarity score of 0.91 in embedding space while meaning opposite things, and \"for triage it is malpractice\" to treat them as interchangeable. Tool-call caching is a third, different problem again, less about saving tokens and more about protecting systems and correctness: an idempotent tool call is \"necessary but not sufficient\" for safe caching, because \"if the underlying data changes, your cached answer becomes a lie\" regardless of how safely repeatable the call itself is. This chapter walks all three: what each one caches, what it costs to get wrong, and how they compose in a real GenAI or agent system.",
    "published": true,
    "presentationUrl": "../slides/6.7-Caching-Infrastructure-Slides.pptx"
   },
   {
    "id": "6.8",
    "title": "Evaluating RAG Systems: Retrieval Metrics, Faithfulness, RAGAS",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-8-evaluating-rag-systems",
    "summary": "Every chapter so far in this phase has built a piece of a RAG or agentic pipeline: embeddings, vector search, chunking, reranking, graph queries, caching. None of that tells you whether the pipeline you built actually works, and \"it feels better\" is not a metric. This chapter covers the two families of metrics that answer that question and the framework that ties them together. Retrieval metrics score the search half of the system against a known-relevant set: Precision@k and Recall@k score whether the right documents came back at all, while ranking-aware metrics like Mean Reciprocal Rank score \"the multiplicative inverse of the rank of the first correct answer\" and Normalized Discounted Cumulative Gain rewards relevant results more for appearing near the top of the list. Generation metrics score the other half, whether the model's answer actually reflects what was retrieved. Ragas, a framework that \"put[s] forward a suite of metrics which can be used to evaluate these different dimensions without having to rely on ground truth human annotations,\" defines Faithfulness as the fraction of a response's claims that \"can be supported by the retrieved context,\" and pairs it with Context Precision, Context Recall, and Answer Relevancy to score the retrieval and generation halves of a RAG system separately rather than judging the final answer as one opaque unit. Most of these generation metrics lean on an LLM as the judge doing the scoring, which introduces its own failure mode: judges have a measurable \"verbosity bias\" that \"rewards longer answers even when shorter ones deliver better accuracy,\" and even a strong judge model \"aligns with human preferences over 80% of the time,\" leaving a real error rate that a team has to catch some other way. This chapter walks through both metric families, the Ragas framework that operationalizes them, and where automated evaluation still needs a human in the loop.",
    "published": true,
    "presentationUrl": "../slides/6.8-Evaluating-RAG-Systems-Slides.pptx"
   },
   {
    "id": "6.9",
    "title": "RAG Reference Architecture Blueprint",
    "tags": [],
    "hours": 4,
    "url": "../docs/rag-knowledge-systems/6-9-rag-reference-architecture-blueprint",
    "summary": "Every chapter in this phase built one piece: chunking and embeddings, vector search, reranking and advanced retrieval patterns, knowledge graphs, caching, evaluation. None of those pieces on their own is a system, and a demo that strings them together for a single happy-path query is not the same thing as a production architecture. This chapter is the blueprint that assembles the pieces and names the two systems most teams conflate: an ingestion pipeline that runs on its own cadence, \"source documents are parsed, chunked, embedded, and stored in a vector or hybrid index with associated metadata,\" and a query pipeline that runs per request, where \"the system runs semantic and keyword search to surface the most relevant chunks from the index.\" Teams that treat these as one system inherit failure modes that a demo never surfaces: \"retrieval recall tells you whether the right chunk was in the top-k results. It does not tell you whether the LLM used it faithfully,\" multi-hop questions break single-shot retrieval because answering them correctly needs several distinct documents rather than one, and a fixed evaluation set that scored well once tends to follow one familiar pattern, where teams \"build a fixed eval set, run it, get 0.82 faithfulness, ship, and never look at it again,\" while cost, latency, and observability get treated as an afterthought. There is a risk evaluation metrics do not catch at all: \"context drift is invisible to standard RAG evaluation metrics. A system with advanced context drift can maintain high faithfulness scores while producing answers that are organizationally wrong.\" This chapter lays out the full blueprint: the ingestion pipeline, the query pipeline, the observability layer that watches both, and the governance and feedback loop that keeps the whole thing from silently drifting out of correctness.",
    "published": true,
    "presentationUrl": "../slides/6.9-RAG-Reference-Architecture-Slides.pptx"
   },
   {
    "id": "6.10",
    "title": "Open Knowledge Format (OKF): A Portable, Agent-Readable Knowledge Standard",
    "tags": [],
    "hours": 3,
    "url": "../docs/rag-knowledge-systems/6-10-open-knowledge-format",
    "summary": "Chapter 6.9's ingestion pipeline assumed a source of documents to parse, chunk, embed, and index, but it never addressed a problem that sits one layer earlier: most organizational knowledge lives in fragmented systems that were never built to be read by anything outside themselves, metadata catalogs, wikis, shared drives, code comments, docstrings, each with its own API or its own way of being opened. \"Every agent builder is solving the same context-assembly problem from scratch, every catalog vendor is reinventing the same data models, and the knowledge itself is locked behind whichever surface created it.\" The Open Knowledge Format, introduced by Google Cloud in 2026, is an attempt to fix that at the format level rather than the tooling level: \"OKF v0.1 represents knowledge as a directory of markdown files with YAML frontmatter, with a small set of agreed-upon conventions that let wikis written by different producers be consumed by different agents without translation.\" Each concept, a table, a dataset, a metric, a playbook, a runbook, an API, becomes one markdown file identified by its own file path, carrying \"the small set of structured fields that need to be queryable: type, title, description, resource, tags, and timestamp,\" and the files link to each other with ordinary markdown links, which turns a flat directory into something closer to a graph of relationships than a simple parent-child file hierarchy. A bundle of OKF documents needs nothing more than plain markdown files to work, so it opens in any editor, renders on GitHub, and packages as an ordinary tarball, and because \"OKF is not tied to any specific cloud, database, model provider, or agent framework,\" an ingestion pipeline built for one organization's OKF bundle needs no custom connector to read another's. This chapter covers what OKF actually specifies, what it deliberately leaves out, and where it fits relative to a wiki, a proprietary catalog API, and the knowledge graphs from Chapter 6.6.",
    "published": true,
    "presentationUrl": "../slides/6.10-Open-Knowledge-Format-Slides.pptx"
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
    "summary": "Chapter 5.8 gave the first version of this decision: prompting first, RAG for a knowledge problem, fine-tuning for a behavior problem. This chapter revisits it with more weight behind it, now that Phase 6 covered exactly how RAG works and Phase 7 is about to cover exactly how fine-tuning works. The single sharpest test for which side of that split a problem falls on comes from Anyscale's engineering team: \"Fine-tuning typically results in creating a niche model for a niche use-case. The problems that this approach is effective at are usually those that involve learning the style or form of language rather than learning new concepts that do not exist in the base knowledge of the foundational model.\" Their own experiment made the failure mode concrete: they fine-tuned a model on a version of Shakespeare with every \"Romeo\" replaced by \"Bob,\" and the model never learned the substitution, because \"next token prediction loss on a tiny text that replaces Romeo with Bob cannot change the internals of the neural networks knowledge base.\" OpenAI's own guidance backs the same sequencing: \"the prompt engineering process may be all you need in order to get great results for your use case,\" and a fine-tuning practitioner's guidance from OpenAI puts real numbers on how rarely it's warranted even among people already building on the API, noting adoption is \"less than one percent\" and calling fine-tuning \"one of the last tools you should reach for.\" The concrete data floor is also smaller than most teams expect: \"there should be at least 10 examples,\" with \"between 50 and 100 examples\" as a practical recommendation once a task is well-scoped enough that more data helps. This chapter matters more in 2026 than it would have a year earlier for a second reason: OpenAI is winding down self-serve fine-tuning, stating plainly that \"the platform is no longer accessible to new users,\" which pushes closed-model fine-tuning toward vendor-assisted programs and pushes the accessible, self-serve path toward the open-weight, parameter-efficient techniques covered starting in Chapter 7.2.",
    "published": true,
    "presentationUrl": "../slides/7.1-Fine-Tune-vs-Prompt-vs-RAG-Slides.pptx"
   },
   {
    "id": "7.2",
    "title": "Full Fine-Tuning vs. Parameter-Efficient Fine-Tuning, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-2-full-fine-tuning-vs-peft-compared",
    "summary": "Chapter 7.1 established when to fine-tune. This chapter covers how, and specifically why almost nobody in 2026 fine-tunes a model the way the term originally meant: updating every one of its weights. The paper that changed that, Hu et al.'s \"LoRA: Low-Rank Adaptation of Large Language Models,\" is direct about the problem it set out to solve: \"as we pre-train larger models, full fine-tuning, which retrains all model parameters, becomes less feasible.\" Their fix freezes the pretrained weights entirely and trains a small pair of low-rank matrices injected into each layer instead, and the reduction is not incremental: \"compared to GPT-3 175B fine-tuned with Adam, LoRA can reduce the number of trainable parameters by 10,000 times and the GPU memory requirement by 3 times,\" while performing \"on-par or better than fine-tuning in model quality.\" QLoRA pushed the same idea further by fine-tuning through a quantized copy of the base model, reporting that it \"reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance.\" These are not the only parameter-efficient technique, adapter modules predate LoRA and add \"within 0.4% of the performance of full fine-tuning, adding only 3.6% parameters per task,\" where \"fine-tuning trains 100% of the parameters per task\" by contrast. But parameter-efficient fine-tuning (PEFT) is not simply a cheaper way to reach the same destination: recent research analyzing the actual weight matrices LoRA and full fine-tuning produce found \"LoRA and full fine-tuning yield weight matrices whose singular value decompositions exhibit very different structure,\" meaning the two methods learn genuinely different solutions even when their benchmark scores match. This chapter covers the mechanics of low-rank adaptation, why quantization stacks on top of it without destroying it, where adapters and prefix-tuning fit alongside LoRA, and the real cases where full fine-tuning's higher cost still buys something PEFT cannot.",
    "published": true,
    "presentationUrl": "../slides/7.2-Full-Fine-Tuning-vs-PEFT-Slides.pptx"
   },
   {
    "id": "7.3",
    "title": "Alignment Techniques Deep Dive: Instruction Tuning, RLHF, RLAIF, DPO",
    "tags": [],
    "hours": 4,
    "url": "../docs/finetuning-alignment/7-3-alignment-techniques-deep-dive",
    "summary": "Chapter 7.2 covered how to fine-tune efficiently. This chapter covers a specific kind of fine-tuning: teaching a model to behave the way people actually want, not just to predict the next token accurately. OpenAI's InstructGPT paper named the gap directly: \"making language models bigger does not inherently make them better at following a user's intent,\" and its result is the reason alignment fine-tuning matters at all: \"outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters.\" That result came from a two-stage recipe, supervised fine-tuning on human demonstrations followed by reinforcement learning from human feedback (RLHF), where a reward model trained on human preference rankings guides further training. RLHF works, but it needs a continuous supply of human preference labels, which is expensive and slow to scale. Anthropic's Constitutional AI showed a fix: replace the human preference labels with a model's own preference judgments, calling the result \"RL from AI Feedback (RLAIF).\" A dedicated comparison study went further and found this is not a compromise: \"RLAIF can achieve performance on-par with using human feedback, offering a potential solution to the scalability limitations of RLHF,\" and, in some conditions, it \"can outperform a supervised fine-tuned baseline even when the AI labeler is the same size as the policy.\" Direct Preference Optimization (DPO) then removed an entire stage of machinery from the pipeline: instead of training a separate reward model and running reinforcement learning against it, DPO reframes preference data as \"a simple classification loss,\" reporting that fine-tuning with DPO \"exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue while being substantially simpler to implement and train.\" This chapter covers all four techniques, in the order they actually build on each other.",
    "published": true,
    "presentationUrl": "../slides/7.3-Alignment-Techniques-Deep-Dive-Slides.pptx"
   },
   {
    "id": "7.4",
    "title": "Domain Adaptation & Continual Pretraining",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-4-domain-adaptation-continual-pretraining",
    "summary": "Chapter 7.3 covered teaching a model to behave the way people want. This chapter covers a different kind of adaptation: giving a model knowledge it did not have, whether that means a specialized vocabulary and writing style (domain adaptation) or simply keeping a model current as the world moves on (continual pretraining). Gururangan et al. showed that \"a second phase of pretraining in-domain (domain-adaptive pretraining) leads to performance gains, under both high- and low-resource settings,\" and that \"adapting to the task's unlabeled data (task-adaptive pretraining) improves performance even after domain-adaptive pretraining.\" Any further training carries a cost, though: catastrophic forgetting. Kirkpatrick et al. found that \"it has been widely thought that catastrophic forgetting is an inevitable feature of connectionist models,\" and a 2023 study of large language models specifically found something genuinely counterintuitive: \"as the model scale increases, the severity of forgetting intensifies.\" Two well-established levers push back against that. Kirkpatrick's Elastic Weight Consolidation works by \"selectively slowing down learning on the weights important for\" earlier tasks. More recent continual-pretraining research found a simpler recipe also works: \"a simple and scalable combination of learning rate (LR) re-warming, LR re-decaying, and replay of previous data is sufficient to match the performance of fully re-training from scratch on all available data.\" This chapter covers when to reach for domain adaptation instead of full continual pretraining, why forgetting happens, and how to structure a training run that keeps it in check.",
    "published": true,
    "presentationUrl": "../slides/7.4-Domain-Adaptation-Continual-Pretraining-Slides.pptx"
   },
   {
    "id": "7.5",
    "title": "Model Compression: Distillation, Quantization, Pruning",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-5-model-compression-distillation-quantization-pruning",
    "summary": "The last two chapters covered giving a model new behavior and new knowledge. This chapter covers making a model smaller and cheaper to run, without giving up much of either. Three techniques do most of the work, and they attack different parts of the problem. Distillation trains a small model to reproduce a large one's behavior: Hinton et al. built on Caruana et al.'s earlier demonstration that it was possible to \"compress the knowledge in an ensemble into a single model which is much easier to deploy,\" developing that idea further with their own distillation technique, and a concrete case study, DistilBERT, showed what that can look like in practice, a model built to \"reduce the size of a BERT model by 40%, while retaining 97% of its language understanding capabilities and being 60% faster.\" Quantization leaves the model's architecture untouched and instead represents its weights with fewer bits: GPTQ reported it \"can quantize GPT models with 175 billion parameters in approximately four GPU hours, reducing the bitwidth down to 3 or 4 bits per weight, with negligible accuracy degradation,\" a reduction dramatic enough that it can \"execute an 175 billion-parameter model inside a single GPU for generative inference.\" Pruning removes weights outright: SparseGPT showed that \"large-scale generative pretrained transformer (GPT) family models can be pruned to at least 50% sparsity in one-shot, without any retraining, at minimal loss of accuracy.\" None of these three techniques compete with the others; production systems commonly stack all three, distilling a large model down, quantizing the result, and pruning what is left.",
    "published": true,
    "presentationUrl": "../slides/7.5-Model-Compression-Slides.pptx"
   },
   {
    "id": "7.6",
    "title": "Evaluating & Benchmarking Fine-Tuned Models",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-6-evaluating-benchmarking-fine-tuned-models",
    "summary": "Every technique in this phase, fine-tuning, alignment, domain adaptation, compression, changes a model. This chapter covers how to tell whether a change was actually an improvement. Three checks matter, and none of them alone is sufficient. General-capability benchmarks catch regressions the fine-tuning task itself would never reveal: MMLU \"covers 57 tasks including elementary mathematics, US history, computer science, law, and more,\" precisely so a team can check whether a model still knows things the fine-tuning data never touched. Open-ended quality, the kind a multiple-choice benchmark cannot score, usually needs an LLM-as-judge or a human rater: Zheng et al. found that \"strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well, achieving over 80% agreement, the same level of agreement between humans,\" though they caution that such judges carry \"position, verbosity, and self-enhancement biases, as well as limited reasoning ability.\" And every benchmark number needs a contamination check before it is trusted at all: one study found that \"in the MMLU benchmark, ChatGPT and GPT-4 demonstrated an exact match rate of 52% and 57%, respectively, in guessing the missing options,\" a level of accuracy consistent with the benchmark having leaked into training data rather than genuine reasoning. A fine-tuned model that passes its own task, scores well on a general benchmark, and earns good marks from a judge or a human, still has not proven any of those checks were measuring something real, unless contamination was ruled out first.",
    "published": true,
    "presentationUrl": "../slides/7.6-Evaluating-Benchmarking-Fine-Tuned-Models-Slides.pptx"
   },
   {
    "id": "7.7",
    "title": "Deployment Considerations for Custom Models",
    "tags": [],
    "hours": 3,
    "url": "../docs/finetuning-alignment/7-7-deployment-considerations-for-custom-models",
    "summary": "A fine-tuned model that has passed Chapter 7.6's evaluation gate still is not ready for every user at once. Two decisions shape how safely it gets there. The first is how it gets served: merging a LoRA adapter into the base model gives one tenant maximum throughput with no added latency, but that stops scaling once there is more than one fine-tune to serve. S-LoRA's authors motivate their alternative this way: once a team is \"scaling the fine-tuning of a base model for numerous tasks, such as personalized assistants, which could involve thousands or millions of users, the associated training and serving costs can become substantial.\" Part of that cost is architectural: \"directly merging the models requires maintaining many copies of the full language model.\" Their alternative keeps adapters unmerged and pools them behind one base deployment, reporting it \"can improve the throughput by up to 4 times and increase the number of served adapters by several orders of magnitude.\" The second decision is how the rollout itself proceeds: a shadow deployment lets a team \"send the same production traffic\" to the new model \"to gather data on how the shadow model performs before promoting it,\" with zero user-facing risk, and a canary release then exposes a small share of real users first, with a rollback plan ready that is \"simply to reroute users back to the old version until you have fixed the problem.\"",
    "published": true,
    "presentationUrl": "../slides/7.7-Deployment-Considerations-for-Custom-Models-Slides.pptx"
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
    "summary": "An agent, in the sense this site uses the word from here on, is anything that perceives its environment through sensors and acts on that environment through actuators in pursuit of a goal, a definition that predates large language models by decades. Russell and Norvig's classical formulation asks four questions of any such system, bundled into an acronym they call PEAS (Performance measure, Environment, Actuators, Sensors), and calls a system \"rational\" if it selects, at every step, whatever action its percept history and built-in knowledge say will best serve that performance measure. Wooldridge and Jennings, writing about multi-agent systems in 1995, added a second, complementary cluster of properties, autonomy, social ability, reactivity, and pro-activeness, long before anyone was building agents on top of a language model. What an LLM changes is not this loop or these properties: every LLM-based agent still perceives, decides, and acts, and still has to answer the same PEAS questions a thermostat or a chess program has to answer. What an LLM changes is what sits inside the decide step: a hand-coded rule engine or symbolic planner gets replaced with a general-purpose reasoning engine that takes natural language in and reasons, in natural language, about what to do next.",
    "published": true,
    "presentationUrl": "../slides/8.1-What-Is-an-Agent-Slides.pptx"
   },
   {
    "id": "8.2",
    "title": "Anatomy of an LLM Agent: Perception, Reasoning, Memory, Action, Tools",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-2-anatomy-of-an-llm-agent-perception-reasoning-memory-action-tools",
    "summary": "Chapter 8.1 left the LLM agent's decide step deliberately generic, a single box a language model sits inside. That box is not one thing. It is five: perception, which turns raw environment state into context; reasoning, the LLM itself, planning over that context; memory, state that has to survive past a single context window; action, turning a reasoned decision into a specific chosen call; and tools, the actual mechanism that executes the call and produces an effect in the world. Perception and action are not new, they are Chapter 8.1's sensors and actuators wearing new names. Reasoning, memory, and tools are where an LLM genuinely changes what an agent's internals can look like. This chapter maps all five, at the level of what each one is and how they fit together, and deliberately stops before the deep treatment each one gets on its own: memory systems compared in 8.5, tool use and function calling in 8.4, reasoning and planning strategies in 8.7, and the loop that ties them together turn after turn in 8.3.",
    "published": true,
    "presentationUrl": "../slides/8.2-Anatomy-of-an-LLM-Agent-Slides.pptx"
   },
   {
    "id": "8.3",
    "title": "The Agent Loop: Plan, Act, Observe, Reflect (ReAct and Beyond)",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-3-the-agent-loop-plan-act-observe-reflect-react-and-beyond",
    "summary": "Chapter 8.2 opened a single decide step into five parts, but it described each part as though it ran once per task. Most real tasks cannot be finished that way: the right second step usually depends on what the first step's result actually turned out to be, not on what was predicted before anything happened. The agent loop is the mechanism that runs perception, reasoning, action, and tool-calling more than once, in a cycle, feeding each iteration's result into the next iteration's reasoning, until the task is done or something says stop. Four names anchor one turn of that cycle: plan, reasoning deciding the next move from everything observed so far; act, turning that decision into a specific tool call; observe, folding the result back into context; and reflect, a deliberate step, used after a failed or unproductive attempt, of judging what went wrong before trying again rather than repeating the same move unchanged. Two research results ground this in evidence rather than intuition: ReAct, which showed that interleaving reasoning with actions measurably beats keeping them separate, and Reflexion, which showed that revising based on explicit feedback measurably beats retrying blindly. Both are also this chapter's evidence for an uncomfortable fact: the loop does not know when to stop on its own, and a real system has to decide that deliberately or it never will.",
    "published": true,
    "presentationUrl": "../slides/8.3-The-Agent-Loop-Slides.pptx"
   },
   {
    "id": "8.4",
    "title": "Tool Use and Function Calling: A Deep Dive",
    "tags": [],
    "hours": 4,
    "url": "../docs/agents-foundations/8-4-tool-use-and-function-calling-deep-dive",
    "summary": "Chapter 8.2 said a tool needs a name, a description, and an argument schema. Chapter 8.3 used tools as the thing Act calls and Observe reads from. Neither chapter asked how a model actually produces a call in the first place, or what stands between \"the model wants to call a tool\" and \"the tool actually ran.\" This chapter answers both. A native function-calling API is what lets a model emit a structured, typed call directly, instead of a caller having to parse one out of free-form prose. A schema is not just documentation; it is what a validation step checks a proposed call against before anything is allowed to execute, and a call that fails that check never reaches the real function at all. A model can call more than one tool in the same turn, which is not the same problem as calling one tool correctly. And every one of these mechanisms fails in a distinct, nameable way: a badly written description gets the wrong tool picked, a malformed call gets caught by validation (or, worse, does not), and a tool that runs but errors has to report that error back in a form reasoning can actually use on the next turn.",
    "published": true,
    "presentationUrl": "../slides/8.4-Tool-Use-and-Function-Calling-Slides.pptx"
   },
   {
    "id": "8.5",
    "title": "Memory Systems for Agents: A Comparative Deep Dive",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-5-memory-systems-for-agents-compared",
    "summary": "Chapter 8.2 named short-term and long-term memory and left it there: short-term is what fits in the context window, long-term is whatever gets stored outside it. This chapter asks the two questions that naming glosses over. What, specifically, decides that a piece of information is worth writing outside the context window in the first place, and what, specifically, decides that a piece of stored information should be pulled back in right now. Every memory system this chapter covers is an answer to exactly those two questions, a write policy and a retrieval policy, and nothing else. MemGPT answers them by treating the context window itself like a paged virtual memory system, moving data in and out via function calls the model issues about its own memory. Generative Agents answers them with a scored retrieval function over a running log of everything the agent has done, plus a periodic step that compresses many specific memories into fewer general ones. Neither system is memory in some deeper cognitive sense. Both are concrete, inspectable policies, and the differences between them are exactly where an agent's memory succeeds or fails in practice.",
    "published": true,
    "presentationUrl": "../slides/8.5-Memory-Systems-for-Agents-Slides.pptx"
   },
   {
    "id": "8.6",
    "title": "Context Engineering for Agents",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/agents-foundations/8-6-context-engineering-for-agents",
    "summary": "Chapter 8.5 asked what belongs in the context window versus what belongs in external storage. This chapter asks the question one level up: everything that ends up in the context window, the system prompt, the tool definitions, retrieved memories, conversation history, is competing for the same fixed, finite budget, and more of it is not automatically better. Anthropic's own framing draws the line precisely: \"prompt engineering refers to methods for writing and organizing LLM instructions for optimal outcomes,\" while \"context engineering refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference, including all the other information that may land there outside of the prompts.\" A context window that could technically hold everything relevant to a task is not the same as a context window that should. This chapter covers the four places that curation decision actually gets made: how tightly a system prompt is scoped, how many tools an agent is handed at once, whether content is loaded up front or fetched just-in-time, and how a long-running task keeps its accumulating history from crowding out everything else.",
    "published": true,
    "presentationUrl": "../slides/8.6-Context-Engineering-for-Agents-Slides.pptx"
   },
   {
    "id": "8.7",
    "title": "Planning and Reasoning Strategies for Agents: A Comparative Map",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-7-planning-and-reasoning-strategies-for-agents",
    "summary": "By this point in the course, chain-of-thought, self-consistency, tree-of-thought, and least-to-most prompting have all appeared in Phase 5, and ReAct, Reflexion, and Plan-and-Solve have all appeared in Chapter 8.3. Each was introduced on its own, as a specific mechanism. This chapter does not re-derive any of them; it places them on one shared map so their real differences and real similarities become visible at once, and it introduces the two names still missing from that map, plan-and-execute and graph-of-thought. Every strategy this chapter covers differs along exactly two independent questions. First, how far ahead does it commit before acting: does it decide one step at a time, reacting to whatever the last step returned, or does it produce a full plan upfront and then carry it out? Second, what shape does its reasoning take: a single chain of steps, a branching tree of alternatives, or a graph where branches can merge back together? Once a strategy's position on both axes is fixed, most of what matters about it, its cost, its ability to recover from a bad early decision, whether it even needs a real environment to run at all, follows from that position rather than needing to be learned separately for each name.",
    "published": true,
    "presentationUrl": "../slides/8.7-Planning-and-Reasoning-Strategies-Slides.pptx"
   },
   {
    "id": "8.8",
    "title": "Terminology Untangled: Agent vs. Workflow vs. Assistant vs. Copilot vs. Chatbot",
    "tags": [],
    "hours": 3,
    "url": "../docs/agents-foundations/8-8-terminology-untangled-agent-workflow-assistant-copilot-chatbot",
    "summary": "Chapter 8.1 closed by promising to show how to \"tell an agent apart from a workflow, an assistant, or a chatbot that only looks like one,\" and this chapter, plus a fifth term, copilot, is that promise kept. All five words get used almost interchangeably in product marketing, which makes them feel like synonyms or, worse, like a vague progression from \"simple\" to \"impressive.\" They are not synonyms, and the real distinctions between them answer two genuinely separate, checkable questions rather than one fuzzy one. The first question is architectural: does a human-written program decide the sequence of steps in code, or does the model itself decide what happens next at runtime? That question is what actually separates a workflow from an agent, and it has nothing to do with how impressive the system looks from the outside. The second question is about autonomy and scope: once the model is in control, how many actions can it take, and how much does it take, before a human has to look at what it did? That question is what separates a chatbot from an assistant from a copilot from an agent, and it is a spectrum, not a single line. Holding both questions separately, rather than collapsing them into one vague axis of sophistication, is what lets you look at an unfamiliar system's actual behavior and name it correctly, regardless of what its product page calls it.",
    "published": true,
    "presentationUrl": "../slides/8.8-Terminology-Untangled-Slides.pptx"
   },
   {
    "id": "8.9",
    "title": "Conversational and Agent UX Design",
    "tags": [
     "v5"
    ],
    "hours": 3,
    "url": "../docs/agents-foundations/8-9-conversational-and-agent-ux-design",
    "summary": "Every chapter so far in Phase 8 has been about what happens inside an agent: how it perceives, reasons, remembers, plans, and acts. None of that determines whether a person using the finished system actually trusts it, understands what it is doing, or can recover when it gets something wrong, and a system that is architecturally excellent by every standard this phase has covered can still fail in production for reasons that are purely about its interface. This chapter grounds agent UX in two evidence-based sources rather than design intuition: Jakob Nielsen's decades-old \"visibility of system status\" heuristic, extended with concrete timing thresholds for exactly when a waiting user needs feedback, and Amershi et al.'s eighteen guidelines for human-AI interaction, empirically validated against real products and organized around four moments, before first use, during the interaction, when the system is wrong, and over repeated use. Ordinary chatbot UX already has to answer most of these questions, since a chatbot's only output is text. An acting agent adds exactly one new question a chatbot never faced: before a specific action runs, does it need a human's approval first, a question this chapter answers by tying directly back to Chapter 8.8's autonomy spectrum and Anthropic's own finding that requiring approval for every action creates friction without reliably improving safety.",
    "published": true,
    "presentationUrl": "../slides/8.9-Conversational-and-Agent-UX-Design-Slides.pptx"
   },
   {
    "id": "8.10",
    "title": "Single-Agent Reference Architecture Blueprint",
    "tags": [],
    "hours": 4,
    "url": "../docs/agents-foundations/8-10-single-agent-reference-architecture-blueprint",
    "summary": "This chapter introduces almost no new mechanism. Every layer it names, perception and context, memory, tool use, planning, UX and confirmation, has already been built in detail somewhere in Chapters 8.2 through 8.9; what has not happened yet is assembling them into one coherent picture of a single, complete agent. That assembly is worth doing carefully rather than assuming it is obvious, because two independent vendors converge on essentially the same shape when they describe what a production agent actually consists of: Anthropic frames the core as \"an LLM enhanced with augmentations such as retrieval, tools, and memory,\" while OpenAI decomposes an agent into exactly three parts, \"the LLM powering the agent's reasoning and decision-making,\" \"external functions or APIs the agent can use to take action,\" and \"explicit guidelines and guardrails defining how the agent behaves.\" This chapter is explicitly scoped to a single agent, not a multi-agent system, and that scope is a deliberate choice this course shares with production guidance rather than a limitation: OpenAI's own recommendation is to \"maximize a single agent's capabilities first,\" since multiple agents \"can introduce additional complexity and overhead\" that a single, well-built agent often does not need. This chapter is where that single agent finally gets fully assembled, wired together, and traced through one complete request from first input to final answer.",
    "published": true,
    "presentationUrl": "../slides/8.10-Single-Agent-Reference-Architecture-Blueprint-Slides.pptx"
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
    "summary": "Phase 8 built one single agent from first principles and assembled it into a six-layer blueprint. Phase 9 does not build anything: it is a breadth-first map of the frameworks, cloud platforms, and interoperability protocols people actually reach for to implement that blueprint, so you know what exists before Phase 12 teaches frameworks and protocols in implementation depth, and before Phase 14 and Phase 15 take cloud platforms further. Every chapter in this phase follows the same short shape and stops at the same depth on purpose, pointing onward rather than teaching you to build with anything named here.",
    "published": true,
    "presentationUrl": "../slides/9.1-Why-an-Ecosystem-Landscape-Chapter-Slides.pptx"
   },
   {
    "id": "9.2",
    "title": "Orchestration Frameworks at a Glance",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-2-orchestration-frameworks-at-a-glance",
    "summary": "Four orchestration frameworks account for most of the code developers actually import to build agents today: LangGraph, CrewAI, Microsoft Agent Framework, and OpenAI's Agents SDK. Each is a library, not a hosted service, and each takes a different position on how much control-flow structure to impose: an explicit graph, a set of role-based \"crews,\" or a small number of composable primitives. This chapter names them and how they differ; Phase 12 is where you learn to actually build with any of them.",
    "published": true,
    "presentationUrl": "../slides/9.2-Orchestration-Frameworks-at-a-Glance-Slides.pptx"
   },
   {
    "id": "9.3",
    "title": "Cloud-Native Agent Builders at a Glance",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-3-cloud-native-agent-builders-at-a-glance",
    "summary": "All three major hyperscalers now sell a hosted, managed agent-building platform, and all three either renamed or absorbed an older product to get to their current one within roughly the last twelve months: Amazon Bedrock AgentCore, Microsoft Foundry Agent Service, and Google's Gemini Enterprise Agent Platform. Unlike Chapter 9.2's frameworks, none of these is something you import; each is a vendor's own infrastructure, identity system, and billing sitting underneath whatever you build. This chapter names the current products and what they replaced; Phase 14 gives each vendor its own dedicated survey chapter, and Phase 15 is where an actual platform decision gets deep-dive, enterprise treatment.",
    "published": true,
    "presentationUrl": "../slides/9.3-Cloud-Native-Agent-Builders-at-a-Glance-Slides.pptx"
   },
   {
    "id": "9.4",
    "title": "Protocol Layer at a Glance: MCP and A2A in One Page",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-4-protocol-layer-at-a-glance-mcp-and-a2a-in-one-page",
    "summary": "Two protocols dominate this layer, and they solve different problems rather than competing for the same job. The Model Context Protocol (MCP) connects one AI application to the tools and data it needs, an agent-to-tool problem. Agent2Agent (A2A) connects independently built agents to each other, an agent-to-agent problem. Both started under a single vendor, Anthropic for MCP and Google for A2A, and both now sit under the same vendor-neutral foundation. This chapter names them and how they divide the work; Phase 12 is where you learn to implement either one.",
    "published": true,
    "presentationUrl": "../slides/9.4-Protocol-Layer-at-a-Glance-Slides.pptx"
   },
   {
    "id": "9.5",
    "title": "Open-Source vs. Managed/Proprietary Frameworks: High-Level Trade-offs",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-5-open-source-vs-managed-proprietary-frameworks-hl-trade-offs",
    "summary": "Every framework and platform named in 9.2 and 9.3 sits somewhere on two separate axes that get conflated far too often: whether its code is open source, and whether someone else operates it for you. This chapter names those two axes and the concrete trade-offs that follow from where a given choice lands on each: cost model, customization ceiling, and switching cost. Neither axis has a universal right answer; 9.6 turns these same dimensions into an actual decision framework for picking a starting point.",
    "published": true,
    "presentationUrl": "../slides/9.5-Open-Source-vs-Managed-Proprietary-Trade-offs-Slides.pptx"
   },
   {
    "id": "9.6",
    "title": "How to Pick a Starting Framework for Your First Project",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-6-how-to-pick-a-starting-framework-for-your-first-project",
    "summary": "This chapter turns 9.2, 9.3, and 9.5's names and trade-offs into an actual starting point: four questions to ask before writing any code, each pointing toward one or two of the specific frameworks or platforms already named in this phase. It is a starting point, not a permanent commitment, since 9.5 already showed that both directions, self-hosting an open framework and adopting a managed platform, carry a real but different switching cost.",
    "published": true,
    "presentationUrl": "../slides/9.6-How-to-Pick-a-Starting-Framework-Slides.pptx"
   },
   {
    "id": "9.7",
    "title": "Landscape Comparison Table",
    "tags": [],
    "hours": 2,
    "url": "../docs/agentic-frameworks-landscape/9-7-landscape-comparison-table",
    "summary": "This closing chapter does not introduce anything new: it collects every framework, platform, and protocol named across 9.2, 9.3, and 9.4 into one reference table, organized by the same three categories 9.1 opened this phase with. Read it as the page to bookmark and return to, not as another argument alongside 9.5's trade-offs or 9.6's decision framework. Phase 9 ends here; Phase 12, Phase 14, and Phase 15 are where actual implementation depth begins.",
    "published": true,
    "presentationUrl": "../slides/9.7-Landscape-Comparison-Table-Slides.pptx"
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
    "summary": "Between March 20 and April 17, 2024, Andrew Ng published a five-part series on DeepLearning.AI's *The Batch* naming four design patterns for agentic AI: Reflection, Tool Use, Planning, and Multi-Agent Collaboration. His framing is an analogy worth keeping: prompting an LLM once and taking whatever it produces is \"asking someone to compose an essay from start to finish, typing straight through with no backspacing allowed.\" An agentic workflow instead gives the model several passes, a chance to check its own work, call a tool for something it cannot compute reliably from memory, plan more than one step ahead, or hand pieces of a task to different roles, before anything is treated as final. Three of these four names are not new mechanisms; they are memorable labels for machinery Phase 8 already built in detail: Reflection is what Chapter 8.3 called Reflexion, Tool Use is Chapter 8.2 and 8.4's action-and-tools machinery, and Planning overlaps ReAct, Plan-and-Solve, and plan-and-execute from Chapters 8.3 and 8.7. Multi-Agent Collaboration is the one pattern genuinely new to this course, introduced here at survey depth and covered in full in Phase 11. This chapter's job is the mapping: naming which existing mechanism each label points to, and building the one piece that is not there yet.",
    "published": true,
    "presentationUrl": "../slides/10.1-The-Four-Core-Agentic-Design-Patterns-Slides.pptx"
   },
   {
    "id": "10.2",
    "title": "Reactive vs. Deliberative vs. Hybrid Agent Architectures",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-2-reactive-vs-deliberative-vs-hybrid-agent-architectures",
    "summary": "A thermostat never builds a model of the house; it senses the current temperature and switches the furnace on or off, and that one rule is the entire system. A general contractor never works that way; before a single wall goes up, a full plan exists on paper, sequenced, costed, and agreed to in advance. Robotics research spent the 1980s and 1990s arguing over exactly this split, well before any of it had anything to do with language models, and settled on a third answer for anything that had to work in the real world: keep a fast, reflexive layer for what must never wait, and a slower, plan-building layer for what genuinely needs to be thought through, with the two running side by side rather than one being a slower version of the other. This chapter is that argument, and where it came from. It is not Chapter 8.7's question again: 8.7 asked how far ahead one reasoning *strategy* commits before acting inside a single agent's Plan step; this chapter asks a layer above that, how an agent's whole control system is structured in the first place, whether it keeps an internal model of the world at all, and where a system built today should put the boundary between a fast path and a slow one.",
    "published": true,
    "presentationUrl": "../slides/10.2-Reactive-vs-Deliberative-vs-Hybrid-Agent-Architectures-Slides.pptx"
   },
   {
    "id": "10.3",
    "title": "State-Machine & Graph-Based Agent Orchestration",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-3-state-machine-and-graph-based-agent-orchestration",
    "summary": "Chapter 8.3's ReAct loop lets a model decide its own next move, turn by turn, from an open-ended set of possible actions. This chapter covers the alternative: drawing the possible next moves as a flowchart in advance, boxes for steps and arrows for the paths between them, and having the model (or plain code) choose only among the arrows a given box actually has. A claims processor working from a printed procedure on the wall, follow this box, check this condition, take this arrow, loop back to an earlier box if a document is missing, set the file aside for a manager's signature and pick it back up later exactly where it stopped, is doing the same kind of work a freeform adjuster working from memory and judgment is doing, but the wall chart makes every possible path visible, countable, and testable before a single case ever runs through it. In software terms this is a finite state machine generalized into a graph: named steps (nodes), the allowed transitions between them (edges, some conditional), the ability to revisit an earlier step (a cycle), and a mechanism for saving progress mid-flow so a run can pause and resume rather than restart from the beginning (checkpointing). LangGraph is this chapter's primary concrete example of a framework built directly around that model; Amazon Bedrock AgentCore's Step Functions integration shows the same idea implemented as managed cloud infrastructure rather than an in-process Python library.",
    "published": true,
    "presentationUrl": "../slides/10.3-State-Machine-and-Graph-Based-Agent-Orchestration-Slides.pptx"
   },
   {
    "id": "10.4",
    "title": "Hybrid Deterministic / Non-Deterministic Orchestration",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-4-hybrid-deterministic-non-deterministic-orchestration",
    "summary": "Chapter 8.8 already drew the line between a workflow, where fixed code decides what happens next, and an agent, where the model decides. Almost no production system sits at either pure end. Think of an airport: passport control follows the exact same fixed procedure for every traveler, no officer improvises a new sequence of checks, but the officer's judgment call on whether to pull someone aside for secondary screening cannot be reduced to a checklist. A real agentic system is built the same way: a deterministic scaffold of code that always does the same thing, with a small number of non-deterministic islands where the input space is too open to enumerate every branch in advance, so the decision is handed to the model instead. This chapter is about deciding, step by step, which parts of a system belong in which category, and about building that decision into the graph structure Chapter 10.3 already covered.",
    "published": true,
    "presentationUrl": "../slides/10.4-Hybrid-Deterministic-Non-Deterministic-Orchestration-Slides.pptx"
   },
   {
    "id": "10.5",
    "title": "Agent Sandboxing & Code Execution Environments",
    "tags": [
     "v3"
    ],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-5-agent-sandboxing-and-code-execution-environments",
    "summary": "An agent that only calls fixed, developer-defined tools is bounded by whatever those tools were built to do; an agent that executes code, or hands attacker-reachable input to a tool that executes code on its behalf, is running an arbitrary program with whatever reach that program's process has, unless something actively stops it. A sandbox is that something: a deliberately restricted place to run untrusted code, with narrow or no network access, a hard ceiling on CPU and memory, and a lifetime measured in seconds rather than the host system's uptime. Think of a sandbox as the interview room rather than the executive's office: a candidate can use the whiteboard and the coffee machine in that room, but the badge reader on its door does not open anything else in the building, and the room gets reset the moment the interview ends. There is no single \"sandbox\" technology; this chapter covers four genuinely different ways to draw that boundary, plain OS containers, gVisor, Firecracker microVMs, and WebAssembly, because each one puts the wall in a different place and fails differently when something tries to get through it. Get the boundary wrong and the \"room\" is an unlocked door with a sign on it: the rest of this chapter is about what breaking through each kind of door actually costs an attacker, and how real platforms, Anthropic's own code execution tool among them, put the pieces together.",
    "published": true,
    "presentationUrl": "../slides/10.5-Agent-Sandboxing-and-Code-Execution-Environments-Slides.pptx"
   },
   {
    "id": "10.6",
    "title": "Human-in-the-Loop Patterns: Approval Gates, Escalation, and Oversight",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-6-human-in-the-loop-patterns",
    "summary": "A competent new employee does not need a manager's sign-off on every action, but three different things still route work back to a person. First, a standing rule: some categories of action, wiring a large sum, discharging a patient, disconnecting a business's phone service, always go to a manager first, no matter how routine that specific case looks. Second, judgment: the employee sometimes is not sure, the case is unusual, the two plausible answers are close enough that guessing feels wrong, and asks for help even though no rule technically required it. Third, a manager who is not watching any single case in the moment at all, but periodically reviews a log of everything the employee did, how often their judgment calls were overturned, and adjusts the standing rules and how quickly the employee should ask for help based on what that log actually shows. Those three, a fixed rule that always pauses, judgment that sometimes pauses, and after-the-fact review that never pauses anything itself but reshapes the other two, are this chapter's approval gates, escalation paths, and oversight. Mechanically, the first two both rely on the same primitive Chapter 10.3 built: a graph node that calls `interrupt()`, a checkpointer that durably persists the run's state while it waits, and a resume that carries a human's decision back in as though the node had never stopped. This chapter is about which nodes get that treatment, on what condition, and what happens when nobody answers in time.",
    "published": true,
    "presentationUrl": "../slides/10.6-Human-in-the-Loop-Patterns-Slides.pptx"
   },
   {
    "id": "10.7",
    "title": "Error Handling, Self-Correction & Guardrails in Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-7-error-handling-self-correction-and-guardrails-in-agents",
    "summary": "A commercial airliner does not rely on the pilots' judgment alone to keep passengers safe: a fuel-pump fault gets one automatic retry from a backup pump before the crew is alerted, a pre-flight checklist rejects takeoff outright if a required item is missing regardless of how confident anyone feels, and air traffic control can refuse a clearance no matter how well-reasoned the pilot's request sounds. None of that is about whether the flight plan is a *good* one; it is about what stops a *bad or dangerous* outcome from ever reaching the runway. This chapter is the agent-architecture equivalent: not Chapter 10.1's Reflection, which asks \"is this output good, and can the model make it better,\" but error handling and guardrails, which ask \"did something fail or go wrong, and what mechanism stops that failure, or an unsafe output, from ever reaching the user or the environment.\" A tool timeout gets retried with backoff; a malformed tool call gets rejected by a schema before it ever executes; unsafe content gets caught by a guardrail classifier no matter how fluent the sentence around it sounds. Three different failure classes, three different fixed mechanisms, none of them the model reflecting on its own work.",
    "published": true,
    "presentationUrl": "../slides/10.7-Error-Handling-Self-Correction-and-Guardrails-in-Agents-Slides.pptx"
   },
   {
    "id": "10.8",
    "title": "Agent Autonomy Levels (L0-L5 Framework), Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-8-agent-autonomy-levels-l0-l5-framework-compared",
    "summary": "The automotive industry needed a way to answer a question that \"self-driving\" alone could not: self-driving *how much*, exactly, and who is responsible for the rest. SAE International's answer, standardized as J3016 and currently in its 2021 revision, was a six-point numbered scale, L0 through L5, that says nothing about how good a car's software is and everything about how much of the driving task the software does versus how much a human still has to. L0 is a car with no automation at all, a human performs the entire driving task, every time. L5 is a car that performs the entire task under every condition a human driver could, with no expectation the human will ever need to take back over (SAE J3016-2021, summarized by ANSI, July 19, 2021, accessed September 2026). Agentic AI has since borrowed that exact numbering pattern, L0 through L5, for a question with the same shape: not how capable an agent is, but how much of a task it is trusted to complete before a human has to sign off. That is this chapter's subject, stated in the glossary's own terms: \"a framework for describing how much of a task an agent is trusted to complete without human approval, from L0 (no autonomy) to L5 (fully autonomous)\" (see the glossary's Autonomy Level entry). This is a genuinely different axis from Chapter 8.8's chatbot-assistant-copilot- agent spectrum, not a renumbering of it. 8.8 asked a coarse, four-point, qualitative question about an entire product category. This chapter asks a finer, six-point question about a specific system, or even a specific subsystem within one graph, that is already on the \"agent\" (and sometimes \"copilot\") end of 8.8's line: once a system has cleared 8.8's architectural bar, how far along the approval-to-autonomy line does it actually sit, and what, concretely, moved it there. The answer, this chapter argues, is not a vibe. It is two mechanisms this course already built in detail: Chapter 10.6's gate and escalation density, and Chapter 10.4's ratio of hard-coded to model-decided nodes in the graph. Turn those two knobs and a system's L-level moves with them.",
    "published": true,
    "presentationUrl": "../slides/10.8-Agent-Autonomy-Levels-L0-L5-Framework-Compared-Slides.pptx"
   },
   {
    "id": "10.9",
    "title": "Cost, Latency & Reliability Engineering for Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/agentic-architectures/10-9-cost-latency-and-reliability-engineering-for-agents",
    "summary": "A large customer-support operation does not route every incoming call to its most senior, most expensive specialist, and it does not decide whether it is doing a good job by checking whether any one particular call went smoothly. A first-tier agent, cheap and fast, handles the routine password reset or billing question; only the call that first-tier agent genuinely cannot resolve gets escalated to a senior specialist who costs more per minute and takes longer to reach. A caller asking the same question a colleague asked five minutes ago does not sit through the whole troubleshooting script again if the answer is still fresh in a shared knowledge base. And the floor manager does not listen to every call to know whether the operation is healthy; the manager watches a dashboard, a distribution of hold times rather than any single hold time, an agreed target for how many calls are allowed to run long each month before something is actually wrong, and a running number for exactly how much the whole floor is permitted to cost. None of that is new to production software: it is cost accounting, latency budgeting, caching, tiered routing, and reliability measured in percentiles and budgets rather than single numbers, the discipline Google's Site Reliability Engineering practice built for classical distributed systems (Google, *Site Reliability Engineering*, accessed September 2026). This chapter is that same discipline applied to an agent loop specifically: Chapter 8.10's multi-turn tool-calling agent loop, where a single user request can trigger many separate model and tool calls, each one costing real money and real wall-clock time, made worse or better by mechanisms this course has already built. Chapter 10.7's retry-with-backoff and circuit breaker trade latency for reliability on purpose; Chapter 10.6's human-in-the-loop pause trades an unbounded wait for a safety guarantee; and Chapter 10.4's choice of a hard-coded versus model-decided node was, underneath its architectural framing, already a cost and a latency decision. This chapter is where that decision finally gets a number attached to it.",
    "published": true,
    "presentationUrl": "../slides/10.9-Cost-Latency-and-Reliability-Engineering-for-Agents-Slides.pptx"
   },
   {
    "id": "10.10",
    "title": "Reference Architectures: RAG Agent, Tool-Using Agent, and Autonomous Research Agent",
    "tags": [],
    "hours": 4,
    "url": "../docs/agentic-architectures/10-10-reference-architectures-rag-tool-using-and-autonomous-research-agents",
    "summary": "A reference desk, a back office, and a newsroom are answering three different questions with three different amounts of standing permission. The reference librarian looks something up and tells the patron what the shelf actually says, checking the citation before handing over the answer, but never touches the patron's own affairs. The back-office clerk can actually place the order, update the file, send the letter, but a large or irreversible transaction still needs a supervisor's signature, while looking something up on the same system needs nobody's approval at all. The investigative reporter is handed a story and a deadline, not a checklist of steps, files updates to an editor along the way, decides for themselves which lead to chase next, and only the editor's read of the finished draft, not a sign-off on every phone call, stands between the reporter and publication. Those are, in order, this chapter's three reference architectures: a **RAG agent**, a **tool-using agent**, and an **autonomous research agent**, and the difference between them is not how smart each one is, it is how the nine chapters before this one, plus Chapter 8.10's own blueprint, get assembled differently to fit what each job actually needs. This chapter builds nothing new; it is the parts list from Chapters 10.1 through 10.9, plus 8.10, wired into three complete, buildable machines, and its value is entirely in showing, mechanism by mechanism, how those parts click together, not in introducing a tenth part.",
    "published": true,
    "presentationUrl": "../slides/10.10-Reference-Architectures-RAG-Tool-Using-and-Autonomous-Research-Agents-Slides.pptx"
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
    "summary": "A homeowner renovating a kitchen alone can do every job in sequence, demo, framing, wiring, plumbing, drywall, paint, and never once has to explain to anyone else what the plan is. Hiring a crew, an electrician, a plumber, and a framer working at once, finishes faster, and each one knows their own trade better than a generalist ever could. It also means someone now has to be the general contractor: scheduling who works when, making sure the electrician's rough-in and the plumber's rough-in don't collide inside the same wall, and re-explaining the plan to anyone who wasn't in the room for the original conversation. Splitting one agent into several is the same trade, made concrete: Chapter 8.10 built a single agent's complete six-layer blueprint and closed by naming the cost of adding a second one, \"every additional agent in a multi-agent system carries its own full instance of this chapter's six-layer stack.\" This chapter names the three specific conditions under which paying that cost is actually worth it, decomposition, specialization, and parallelism, and is just as precise about what each one still costs even when it is worth it.",
    "published": true,
    "presentationUrl": "../slides/11.1-Why-Multi-Agent-Decomposition-Specialization-Parallelism-Slides.pptx"
   },
   {
    "id": "11.2",
    "title": "Multi-Agent Topologies, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-2-multi-agent-topologies-compared",
    "summary": "Chapter 11.1 built one specific shape for a multi-agent system, a lead agent handing work out to several specialists and combining what comes back, and treated it as the answer. It is only one answer. A company can organize the same work as an org chart with one manager and several direct reports, as an assembly line where each station only ever talks to the station before and after it, as a group chat where everyone can message everyone directly, as a panel of independent reviewers who each vote and majority rules, or as a shared whiteboard that people walk up to, read, and write on without ever talking to each other directly. All five are real ways of getting several workers to finish one job, and none of them is generically \"better,\" each trades away a specific weakness of the others for a specific weakness of its own. This chapter names five such shapes for multi-agent LLM systems precisely, in the same graph vocabulary Chapter 10.3 already built for a single agent's own control flow, and is rigorous about the one dimension that is actually checkable by counting rather than by intuition: how many communication links each shape needs, and how fast that number grows as more agents join.",
    "published": true,
    "presentationUrl": "../slides/11.2-Multi-Agent-Topologies-Compared-Slides.pptx"
   },
   {
    "id": "11.3",
    "title": "Agent Communication Protocols and Message Passing",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-3-agent-communication-protocols-and-message-passing",
    "summary": "Chapter 11.2 drew the org chart: who reports to whom, who is on the group chat, who never talks to anyone but the person next to them on the assembly line. This chapter is what actually gets said once that org chart is drawn, and how. Two coworkers wired together the same way, say, one hands work to the other, can still communicate completely differently: one pair exchanges a filled-out form with named fields the other side's software can parse on sight, the other pair exchanges a paragraph of prose that captures nuance a form field never could but that the reader has to interpret; one pair talks on the phone and neither hangs up until the question is answered, the other pair leaves a voicemail and gets back to their own work until a callback arrives. Both choices, payload format and timing, are independent of the wiring Chapter 11.2 already named, and both are exactly where a well-wired multi-agent system still quietly breaks: a message whose shape drifted out from under the receiver's expectations, a sender blocked forever waiting for a reply that will never come, an instruction two equally reasonable agents read two different ways. This chapter names both choices precisely, connects each one directly to the topology math Chapter 11.2 already built and the parallelism Chapter 11.1 already measured, and is concrete about what goes wrong when either choice is made carelessly.",
    "published": true,
    "presentationUrl": "../slides/11.3-Agent-Communication-Protocols-and-Message-Passing-Slides.pptx"
   },
   {
    "id": "11.4",
    "title": "Role Design & Prompt Specialization for Sub-Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-4-role-design-and-prompt-specialization-for-sub-agents",
    "summary": "Chapter 11.1 decided whether to hire a second worker at all, weighing decomposition, specialization, and parallelism against real coordination costs. Chapter 11.2 drew the org chart those hires would work inside, hierarchical, pipeline, mesh, debate, or blackboard. Chapter 11.3 specified what a work order between two of those hires actually says and whether the sender waits by the phone for a reply. None of that, taken together, has answered the question a hiring manager still faces once the org chart is drawn and the mail system is chosen: what, exactly, is printed on each hire's own job description, and how does that description turn into the one document a new hire actually reads before doing any work at all. A posting for \"Financial Analyst\" that never says which transactions the analyst is licensed to review, which ones belong to Compliance instead, or what format a finding should be filed in produces exactly what an ambiguous multi-agent role produces: two analysts independently, reasonably, reviewing the identical transaction and filing two different verdicts on it, not because either one is careless, but because nobody ever drew the line between their two jobs. This chapter is where that line gets drawn, precisely, as the actual text of a system prompt rather than as a job title.",
    "published": true,
    "presentationUrl": "../slides/11.4-Role-Design-and-Prompt-Specialization-for-Sub-Agents-Slides.pptx"
   },
   {
    "id": "11.5",
    "title": "Coordination, Consensus & Conflict Resolution Among Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-5-coordination-consensus-and-conflict-resolution-among-agents",
    "summary": "Two fact-checkers on the same newsroom desk get handed the identical wire story an hour before print. One flags a disputed casualty figure as needing a correction; the other reads the same sentence and signs off. Neither is careless, they are applying two individually reasonable editorial judgments to language that was always going to support more than one reading. A single editor working alone never runs into this problem, not because she reads more carefully, but because there is only ever one of her; disagreement becomes possible the moment a second reviewer enters the room. Chapter 11.2 already named one shape a multi-agent system takes specifically to manage this, debate and voting, several agents attempting the same whole question redundantly rather than splitting it, and Chapter 11.4 already named one way disagreement gets prevented before it ever starts, an explicit scope boundary stating which agent owns which piece of ground. Neither chapter answered the mechanical question this one does: once two or more agents are actually staring at conflicting outputs, or reaching for the same shared resource at the same moment, what specific mechanism turns that into one decision, and what happens when the mechanism itself does not produce a clean answer. This chapter separates three genuinely different problems that \"multi-agent disagreement\" blurs together, coordination, which prevents a collision before it happens, consensus, which reconciles genuinely different outputs after they exist, and conflict resolution, which is what a system does when consensus itself fails to converge, and is honest throughout about a point its own Hands-On section measures directly: agreement among several agents is not the same thing as correctness, and a system that treats one as the other can converge confidently on the wrong answer.",
    "published": true,
    "presentationUrl": "../slides/11.5-Coordination-Consensus-and-Conflict-Resolution-Among-Agents-Slides.pptx"
   },
   {
    "id": "11.6",
    "title": "Shared Memory & State Management Across Agents",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-6-shared-memory-and-state-management-across-agents",
    "summary": "This chapter has been owed since Chapter 11.2. That chapter's own blackboard section named the exact problem it was setting aside, in its own closing words, not this chapter's paraphrase of them: \"what a blackboard topology defers rather than solves is what happens when two agents write conflicting updates to the same piece of shared state at close to the same time, a consistency problem this chapter's own communication-complexity framing has nothing to say about, and Chapter 11.6, Shared Memory & State Management, is where that problem gets the full treatment it needs rather than a placeholder paragraph here.\" Chapter 11.5 then built half of that promised fix, a lock and a lease, and was equally precise about which half it had actually delivered: \"a lease is the coordination-layer half of that answer, the mechanism that decides which of the two writers actually gets to write, not the full state-consistency treatment Chapter 11.6 gives the rest of the problem.\" Two chapters, two explicit IOUs, both naming this chapter by number. This is where both get paid.",
    "published": true,
    "presentationUrl": "../slides/11.6-Shared-Memory-and-State-Management-Across-Agents-Slides.pptx"
   },
   {
    "id": "11.7",
    "title": "Multi-Agent Orchestration Frameworks, Compared",
    "tags": [],
    "hours": 3,
    "url": "../docs/multi-agent-systems/11-7-multi-agent-orchestration-frameworks-compared",
    "summary": "Four consulting firms can each promise to run the same kind of project, and each one still answers five practical questions about how a project team actually works in a genuinely different way: how the team is organized, how team members actually talk to each other, what is written on each person's job description, how a disagreement between two team members gets settled, and how two people are stopped from overwriting each other's work on the same document. Chapter 9.2 already introduced this course's own four consulting firms, LangGraph, CrewAI, Microsoft Agent Framework, and OpenAI's Agents SDK, and named who backs each one, what license it ships under, and its own one-sentence orchestration model. It deliberately stopped there, naming Phase 12 as where implementation depth belongs. This chapter is not Phase 12 either. It is the missing middle layer between 9.2's landscape survey and a working build: for each of the five design dimensions Chapters 11.1 through 11.6 spent this whole phase building, topology, communication, role design, coordination and consensus, and shared state, what does each of these four real frameworks actually, verifiably provide, and, just as importantly, what does each one honestly not provide at all, leaving a developer to build it by hand.",
    "published": true,
    "presentationUrl": "../slides/11.7-Multi-Agent-Orchestration-Frameworks-Compared-Slides.pptx"
   },
   {
    "id": "11.8",
    "title": "Multi-Agent Reference Architecture Blueprints",
    "tags": [],
    "hours": 4,
    "url": "../docs/multi-agent-systems/11-8-multi-agent-reference-architecture-blueprints",
    "summary": "Seven chapters have handed a builder seven separate tools, each tested and named in isolation: a reason to split a task at all (11.1), five shapes the split can take (11.2), two independent choices about what a message actually carries and when it arrives (11.3), the four-part anatomy of a role's own system prompt (11.4), three genuinely different problems that \"multi-agent disagreement\" blurs together (11.5), two mechanisms and a third option for what happens when two writers reach for the same value at once (11.6), and an honest accounting of what four real, named frameworks actually ship of all of the above, and what they don't (11.7). A toolbox, however well organized, is not the same thing as a finished build; a carpenter who can name every joint and every clamp still has to actually decide, for one real cabinet, which joint goes where. This chapter is that decision, made three separate times, for three requirements chosen specifically because they stress this phase's own vocabulary in three different places: a document-processing pipeline where the right answer is almost entirely 11.1 through 11.4 and 11.5 has nothing to add, a cross-checking adjudication system where 11.5's own \"no framework ships a vote\" finding becomes the whole design problem, and a shared-ledger system where 11.6's per-key reducer-or-lock decision is the entire design problem. Nothing below introduces a new concept. Everything below is this phase's own seven chapters, applied.",
    "published": true,
    "presentationUrl": "../slides/11.8-Multi-Agent-Reference-Architecture-Blueprints-Slides.pptx"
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
    "summary": "Phase 9 named the field, and Chapter 11.7 measured it: four frameworks, each fingerprinted against five multi-agent capabilities and verified line by line against its own documentation. Neither answers the question a platform team actually has to bring to a budget meeting, which framework to actually commit to, and for how long. Buying a car from a spec sheet and a crash-test report still leaves out what it costs to run for five years, whether the manufacturer will still support it, and whether your mechanic has ever worked on one. This chapter is that missing layer: maturity and release-health signals, total cost of ownership, ecosystem and governance signals, and what changes when the buyer is a regulated bank, hospital, or telecom operator rather than a generic enterprise. It closes with a worked, reproducible scoring exercise you can adapt to your own team's weights, because the goal of a selection chapter is a documented decision, not a winner.",
    "published": true
   },
   {
    "id": "12.2",
    "title": "LangChain & LangGraph — Deep Dive",
    "tags": [],
    "hours": 4
   },
   {
    "id": "12.3",
    "title": "CrewAI — Deep Dive",
    "tags": [],
    "hours": 4
   },
   {
    "id": "12.4",
    "title": "AutoGen & Semantic Kernel — Deep Dive",
    "tags": [],
    "hours": 4
   },
   {
    "id": "12.5",
    "title": "OpenAI Agents SDK / Assistants API — Deep Dive",
    "tags": [],
    "hours": 4
   },
   {
    "id": "12.6",
    "title": "Model Context Protocol (MCP) — Deep Dive & Architecture",
    "tags": [],
    "hours": 4
   },
   {
    "id": "12.7",
    "title": "Agent-to-Agent (A2A) Protocols & Interoperability Standards",
    "tags": [],
    "hours": 3
   },
   {
    "id": "12.8",
    "title": "The Wider Tool Ecosystem: Vector Stores, Orchestration, Observability",
    "tags": [],
    "hours": 3
   },
   {
    "id": "12.9",
    "title": "Framework Comparison Matrix",
    "tags": [],
    "hours": 4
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
    "title": "Why Build Your Own Model? Build vs. Buy vs. Fine-Tune",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.2",
    "title": "Pretraining Data Pipelines",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.3",
    "title": "Tokenizer Design & Training for a New Model",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.4",
    "title": "Model Architecture Design Choices: Dense vs. MoE",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.5",
    "title": "Distributed Training Infrastructure",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.6",
    "title": "The Pretraining Run: Curriculum, Hyperparameters, Compute Budgeting",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.7",
    "title": "Synthetic Data Generation & Data Distillation",
    "tags": [
     "v3/v4"
    ],
    "hours": 4
   },
   {
    "id": "13.8",
    "title": "Post-Training Your Base Model: SFT, RLHF/DPO Recap & Model Cards",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.9",
    "title": "Evaluating a Newly Trained Base Model",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.10",
    "title": "Inference Optimization & Speculative Decoding",
    "tags": [
     "v3"
    ],
    "hours": 4
   },
   {
    "id": "13.11",
    "title": "Small Language Models (SLMs): What, Why, and When",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.12",
    "title": "Building SLMs: Distillation, Pruning, Edge Deployment",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.13",
    "title": "LLM vs. SLM — Comparison Table",
    "tags": [],
    "hours": 4
   },
   {
    "id": "13.14",
    "title": "Case Study Blueprint: Standing Up a Small, Domain-Specific Model End-to-End",
    "tags": [],
    "hours": 4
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
    "hours": 2
   },
   {
    "id": "14.2",
    "title": "Google Cloud AI & Agentic Foundations",
    "tags": [],
    "hours": 2
   },
   {
    "id": "14.3",
    "title": "AWS AI & Agentic Foundations",
    "tags": [],
    "hours": 2
   },
   {
    "id": "14.4",
    "title": "Microsoft AI & Agentic Foundations",
    "tags": [],
    "hours": 2
   },
   {
    "id": "14.5",
    "title": "Oracle AI & Agentic Foundations",
    "tags": [],
    "hours": 2
   },
   {
    "id": "14.6",
    "title": "Other Notable Platforms (Brief Pointers)",
    "tags": [],
    "hours": 2
   },
   {
    "id": "14.7",
    "title": "Hyperscaler Comparison Matrix",
    "tags": [],
    "hours": 2
   },
   {
    "id": "14.8",
    "title": "Multi-Cloud & Portability Considerations for Agentic AI",
    "tags": [],
    "hours": 2
   },
   {
    "id": "14.9",
    "title": "Choosing a Hyperscaler: A Decision Framework",
    "tags": [],
    "hours": 2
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
    "title": "The AgentOps/LLMOps Lifecycle: Dev → Eval → Deploy → Monitor → Improve",
    "tags": [],
    "hours": 3
   },
   {
    "id": "15.2",
    "title": "Evaluating Agentic Systems — The Multi-Layered Testing Pyramid",
    "tags": [
     "v3/v4"
    ],
    "hours": 3
   },
   {
    "id": "15.3",
    "title": "Observability & Tracing for Agents",
    "tags": [],
    "hours": 3
   },
   {
    "id": "15.4",
    "title": "Security for Agentic AI",
    "tags": [],
    "hours": 3
   },
   {
    "id": "15.5",
    "title": "Identity, Access & Permissions for Agents",
    "tags": [
     "v3"
    ],
    "hours": 3
   },
   {
    "id": "15.6",
    "title": "LLM Gateway & Router Patterns",
    "tags": [
     "v3"
    ],
    "hours": 3
   },
   {
    "id": "15.7",
    "title": "Governance, Risk & Compliance: NIST AI RMF, ISO 42001, EU AI Act",
    "tags": [],
    "hours": 3
   },
   {
    "id": "15.8",
    "title": "Cost Management & FinOps for Agentic Systems",
    "tags": [],
    "hours": 3
   },
   {
    "id": "15.9",
    "title": "Responsible AI & Human Oversight for Autonomous Agents",
    "tags": [],
    "hours": 3
   },
   {
    "id": "15.10",
    "title": "Enterprise Reference Architecture",
    "tags": [],
    "hours": 4
   },
   {
    "id": "15.11",
    "title": "AI Product Strategy: Business Case, ROI Modeling & Build-Measure-Learn",
    "tags": [
     "v5"
    ],
    "hours": 3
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
    "id": "16.2",
    "title": "Healthcare: Clinical Safety, PHI Handling & Care-Pathway Agents",
    "tags": [],
    "hours": 3
   },
   {
    "id": "16.3",
    "title": "Telecom: Network Operations, Assurance & Service Agents",
    "tags": [],
    "hours": 3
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
    "hours": 4
   },
   {
    "id": "17.2",
    "title": "Multi-Modal Agents: Vision, Voice, Computer-Use / Browser-Use Agents",
    "tags": [],
    "hours": 4
   },
   {
    "id": "17.3",
    "title": "Bridge to Embodied AI & Robotics-Adjacent Agentic Workflows",
    "tags": [],
    "hours": 4
   },
   {
    "id": "17.4",
    "title": "Self-Improving Agents & Automated Prompt/Tool Optimization",
    "tags": [],
    "hours": 4
   },
   {
    "id": "17.5",
    "title": "Agent Economies & Multi-Agent Marketplaces",
    "tags": [],
    "hours": 4
   },
   {
    "id": "17.6",
    "title": "Reasoning Models & Test-Time Compute — Impact on Agent Design",
    "tags": [],
    "hours": 4
   },
   {
    "id": "17.7",
    "title": "AI Safety & Alignment for Autonomous Agentic Systems (Frontier Risk Primer)",
    "tags": [],
    "hours": 4
   },
   {
    "id": "17.8",
    "title": "Simulation & Evaluation Environments for Agents",
    "tags": [],
    "hours": 4
   },
   {
    "id": "17.9",
    "title": "Emerging Standards & the Road Ahead (living page)",
    "tags": [],
    "hours": 4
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
    "id": "18.1",
    "title": "Capstone Project Briefs — One End-to-End Agent Build per Domain",
    "tags": [],
    "hours": 3
   },
   {
    "id": "18.2",
    "title": "Build-Along Tutorials",
    "tags": [],
    "hours": 3
   },
   {
    "id": "18.3",
    "title": "Portfolio & Assessment Rubric",
    "tags": [],
    "hours": 3
   },
   {
    "id": "18.4",
    "title": "Suggested Certification / External Learning-Path Mapping",
    "tags": [],
    "hours": 3
   },
   {
    "id": "18.5",
    "title": "Contribution Guide — How New Chapters and Use Cases Get Added",
    "tags": [],
    "hours": 3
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

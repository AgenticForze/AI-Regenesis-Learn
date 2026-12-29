import os as _os, sys as _sys
_HERE = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.environ.get('RGL_ROOT') or _os.path.abspath(_os.path.join(_HERE, '..', '..', '..'))
WORK = _os.environ.get('RGL_WORK') or _os.path.join(ROOT, '.content-work')
_sys.path.insert(0, _os.path.join(_HERE, '..', 'lib'))
import sys
from mkch import write, fd
D = 'phase-7-finetuning-alignment.html'
P = WORK + '/new/07-finetuning-alignment/'
U = '/docs/finetuning-alignment/'
NB = 'notebooks/phase-7/'

write(P + '7-1-fine-tune-vs-prompt-vs-rag-decision-framework.mdx', dict(
    ch='7.1', deck=D, n=4, level='Intermediate', minutes=15, hands=10,
    summary='When fine-tuning is the right tool: the knowledge-versus-behavior test, why facts belong in retrieval, what fine-tuning reliably changes, and how volume and prompt length decide whether it pays.',
    prereqs=[('5.8 Prompt, RAG or fine-tune', '/docs/prompt-engineering/5-8-prompting-vs-fine-tuning-vs-rag-decision-framework'), ('6.9 RAG blueprint', '/docs/rag-knowledge-systems/6-9-rag-reference-architecture-blueprint')],
    objectives=['Apply the knowledge-versus-behavior test', 'Explain why fine-tuned facts go stale', 'List what fine-tuning changes reliably', 'Decide when fine-tuning pays for itself'],
    minute=['Ask: is the problem **knowledge** (facts the model lacks) or **behavior** (format, style, judgment)?',
            'Knowledge belongs in **retrieval**: fine-tuned facts are frozen, uncitable and go stale when the source changes.',
            'Fine-tune for **behavior**, and when long prompts at high volume cost more than training and hosting.'],
    why='Fine-tuning projects are expensive, slow and hard to undo. Teams often fine-tune to fix a problem that a prompt or retrieval would solve, then discover the model still cites last quarter\'s policy. A crisp test avoids months of wasted work.',
    idea='''### The test

Fine-tuning mostly changes **how** a model responds: its format, tone, structure and consistent judgment on a narrow task. It is a poor way to add **what** the model knows, especially facts that change. Those belong in retrieval (Phase 6), where they can be updated and cited.

### Try cheaper options first

1. A clear prompt with examples (chapter 5.1).
2. Retrieval for missing knowledge (chapter 6.1).
3. Fine-tuning only when behavior is still inconsistent, or when examples make prompts too long and costly at volume.

### Signals that fine-tuning fits

- The same format or style corrections keep recurring despite good prompts.
- Long few-shot prompts at high volume dominate cost or latency.
- A narrow, stable task with thousands of good examples.
- You need a smaller, cheaper model to match a larger one on that task (distillation, chapter 7.5).

Step through the decision.''',
    flow=fd('Knowledge problem or behavior problem?',
            [('p', 'Problem', 'wrong or inconsistent output', 90, 130, 170, 'data'), ('t', 'Missing facts?', None, 300, 130, 140, 'decision'),
             ('r', 'Retrieval', 'update and cite', 500, 50, 150, 'process'), ('b', 'Prompt not enough?', 'format, style, cost', 500, 210, 170, 'decision'),
             ('ft', 'Fine-tune', 'behavior only', 720, 210, 140, 'model'), ('pr', 'Better prompt', None, 720, 50, 140, 'output')],
            [('p', 't'), ('t', 'r', ", label: 'yes'"), ('t', 'b', ", label: 'no'"), ('b', 'ft', ", label: 'yes'"), ('b', 'pr', ", label: 'no'")],
            [('Name the problem', 'Collect failing examples and decide what is wrong with them.', ['p'], []),
             ('Is it missing knowledge?', 'If the model lacks or misstates facts, retrieval fixes it and keeps it current.', ['t', 'r'], ['p>t', 't>r']),
             ('Is it behavior a prompt cannot fix?', 'Recurring format or style failures, or long prompts at high volume, point to fine-tuning.', ['b', 'ft'], ['t>b', 'b>ft']),
             ('Otherwise improve the prompt', 'Many behavior problems are solved by clearer instructions and better examples.', ['pr'], ['b>pr'])]),
    ex_title='stale facts and a payback period',
    example='''**Facts in weights.** The notebook fine-tunes a tiny model to map six product codes to fee tiers. It learns all six. Then two tiers change: the fine-tuned model now matches the new policy on only **4 of 6** until it is retrained; a lookup from the current table gets 6 of 6.

**When a format fine-tune pays.** A few-shot prompt spends 2,500 tokens on examples per call. With illustrative costs ($15,000 one-off training and evaluation, $1,500 a month extra hosting):

| Requests a day | Example tokens cost | Payback |
| --- | --- | --- |
| 500 | \\$112 a month | never |
| 5,000 | \\$1,125 a month | never |
| 50,000 | \\$11,250 a month | **1.5 months** |''',
    nb=NB + '7-1-knowledge-or-behavior.ipynb', nb_min=10, nb_title='Knowledge problem or behavior problem?',
    nb_text='You will watch fine-tuned facts go stale and compute a payback period. Then find the volume where fine-tuning pays back in three months.',
    mistakes=[('Fine-tuning facts that change.', 'answers cite last quarter\'s policy.', 'keep changing facts in retrieval.'),
              ('Skipping the prompt.', 'a costly project for what clear instructions would fix.', 'exhaust prompting with an evaluation set first.'),
              ('Ignoring volume.', 'a fine-tune that never pays back.', 'model cost by volume before starting.')],
    uc='finance=1 healthcare=0',
    quiz=[('What does fine-tuning change most reliably?', ['Up-to-date facts', 'Behavior: format, style and consistent judgment', 'The tokenizer', 'Retrieval quality'], 1, 'It shapes how the model responds.'),
          ('Why do fine-tuned facts go stale?', ['Weights decay', 'They are frozen until the model is retrained', 'Prompts overwrite them', 'They are encrypted'], 1, 'Changing a fact means retraining.'),
          ('What should you try before fine-tuning?', ['Pretraining', 'A clear prompt, then retrieval for knowledge', 'A bigger GPU', 'Nothing'], 1, 'Cheaper options often solve the problem.'),
          ('When can a format fine-tune save money?', ['At very low volume', 'When long few-shot prompts are sent at high volume', 'Never', 'When facts change'], 1, 'Dropping example tokens adds up at scale.'),
          ('In the worked example, how many tiers did the fine-tuned model get right after the change?', ['6', '4', '2', '0'], 1, 'Two changed tiers stayed stale.')],
    takeaways=['Knowledge → retrieval; behavior → fine-tuning.', 'Try prompting and retrieval first.', 'Model the payback by volume.'],
    next='[7.2 Full Fine-Tuning vs PEFT](./7-2-full-fine-tuning-vs-peft-compared.mdx).',
    deeper='evidence on knowledge injection, the decision signals and cost models'))

write(P + '7-2-full-fine-tuning-vs-peft-compared.mdx', dict(
    ch='7.2', deck=D, n=9, level='Intermediate', minutes=15, hands=15,
    summary='How fine-tuning is done in practice: full fine-tuning versus parameter-efficient methods, how LoRA learns a small low-rank update, QLoRA on quantized models, and serving many adapters on one base model.',
    prereqs=[('7.1 When to fine-tune', U + '7-1-fine-tune-vs-prompt-vs-rag-decision-framework'), ('2.6 Transfer learning', '/docs/deep-learning-foundations/2-6-transfer-learning-pretrain-then-adapt')],
    objectives=['Compare full fine-tuning and parameter-efficient fine-tuning', 'Explain how LoRA works', 'Explain what QLoRA adds', 'Choose a method for your constraints'],
    minute=['**Full fine-tuning** updates every weight: powerful, but needs huge memory and a full model copy per task.',
            '**LoRA** freezes the model and learns a small **low-rank update** for some layers: a tiny fraction of the parameters.',
            '**QLoRA** does this on a 4-bit base model, so large models can be adapted on a single GPU.'],
    why='Full fine-tuning a large model needs a GPU cluster and stores a full copy for every variant. Parameter-efficient methods let a team adapt the same models on one GPU and keep dozens of small adapters for different desks, departments or clients.',
    idea='''### Full fine-tuning

Train all weights on your data. Memory must hold weights, gradients and optimizer state, often several times the model size. Each task produces a full model copy. Still useful when the task is far from the base model's training or data is plentiful.

### LoRA

Hu et al. (2021) observed that fine-tuning updates have low "intrinsic rank". LoRA keeps each chosen weight matrix W frozen and adds a product of two thin matrices: W + B·A, where A and B have rank r (say 4–64). Only A and B are trained: often well under 1% of the model. After training, B·A can be merged into W (no extra latency) or kept separate as an **adapter**.

### QLoRA

Dettmers et al. (2023) quantize the frozen base model to 4 bits and train LoRA adapters on top, cutting memory enough to fine-tune very large models on one GPU with little quality loss.

### Choosing

Start with LoRA. Increase rank or target more layers if quality falls short. Consider full fine-tuning only when adapters plateau and you have the data and compute.

Step through a LoRA layer.''',
    flow=fd('One LoRA-adapted layer',
            [('x', 'Input x', None, 80, 130, 110, 'data'), ('w', 'Frozen W', 'pretrained, unchanged', 280, 60, 170, 'model'),
             ('a', 'A (r × d)', 'trained', 260, 200, 130, 'process'), ('b', 'B (d × r)', 'trained', 430, 200, 130, 'process'),
             ('sum', 'Add', 'Wx + B·A·x', 600, 130, 130, 'decision'), ('y', 'Output', None, 760, 130, 100, 'output')],
            [('x', 'w'), ('x', 'a'), ('a', 'b'), ('w', 'sum'), ('b', 'sum'), ('sum', 'y')],
            [('Same input, two paths', 'The input goes through the frozen pretrained weights and through a small side path.', ['x', 'w', 'a'], ['x>w', 'x>a']),
             ('A thin side path', 'A projects down to rank r; B projects back up. Only these two small matrices learn.', ['a', 'b'], ['a>b']),
             ('Add the paths', 'The side path adds a learned correction to the frozen output. B starts at zero, so training starts from the base model.', ['sum'], ['w>sum', 'b>sum']),
             ('Merge or keep separate', 'Merge B·A into W for speed, or keep it as a swappable adapter for many tasks on one base.', ['y'], ['sum>y'])]),
    ex_title='full fine-tune versus LoRA',
    example='''The notebook pretrains a small network on one labeling task (98.0% accuracy), then adapts it to a new labeling scheme over the same images:

| Method | Trainable parameters | Share of model | New-task accuracy |
| --- | --- | --- | --- |
| Full fine-tune | 85,002 | 100% | 98.1% |
| LoRA rank 1 | 1,098 | 1.3% | 80.9% |
| LoRA rank 4 | 4,392 | 5.2% | **86.3%** |
| LoRA rank 8 | 8,784 | 10.3% | 86.3% |

LoRA trains a small fraction of the weights. On this tiny network, where the new task differs a lot from the old one, full fine-tuning still wins; on large language models, LoRA usually comes much closer, because their layers are far wider than the rank needed.''',
    nb=NB + '7-2-lora-from-scratch.ipynb', nb_min=15, nb_title='LoRA from scratch',
    nb_text='You will implement LoRA, compare ranks and count parameters. Then apply LoRA to only the last layer and see what you lose.',
    mistakes=[('Full fine-tuning by default.', 'GPU-cluster costs and one full copy per task.', 'start with LoRA or QLoRA.'),
              ('Rank too low for the task.', 'quality plateaus below target.', 'raise rank or target more layers; measure.'),
              ('Adapters without versioning.', 'nobody knows which adapter served a request.', 'version adapters with their base model and data.')],
    uc='finance=1 healthcare=1',
    quiz=[('What does full fine-tuning update?', ['Only the last layer', 'Every weight', 'Only the tokenizer', 'Nothing'], 1, 'All parameters are trained.'),
          ('How does LoRA adapt a frozen layer?', ['It deletes weights', 'It adds a trained low-rank update B·A', 'It retrains the tokenizer', 'It prunes the layer'], 1, 'Only the thin matrices learn.'),
          ('What does QLoRA add?', ['More layers', 'A 4-bit quantized frozen base model', 'A reward model', 'A new tokenizer'], 1, 'It cuts memory for the frozen weights.'),
          ('Why are adapters useful for many tasks?', ['They are bigger', 'Many small adapters can share one base model', 'They need no training', 'They remove evaluation'], 1, 'Each adapter is tiny compared with a full copy.'),
          ('In the worked example, what share of parameters did LoRA rank 4 train?', ['100%', '10.3%', '5.2%', '1.3%'], 2, '4,392 of about 85,000 parameters.')],
    takeaways=['Prefer parameter-efficient fine-tuning, especially LoRA and QLoRA.', 'Tune rank and target layers against an evaluation set.', 'Keep adapters versioned and swappable.'],
    next='[7.3 Alignment Techniques](./7-3-alignment-techniques-deep-dive.mdx).',
    deeper='LoRA maths, QLoRA, other PEFT methods and when full fine-tuning wins'))

write(P + '7-3-alignment-techniques-deep-dive.mdx', dict(
    ch='7.3', deck=D, n=14, level='Advanced', minutes=15, hands=10,
    summary='How models are taught to behave as people want: instruction tuning, reinforcement learning from human feedback with a reward model, AI feedback (RLAIF and constitutions), and direct preference optimization that learns from preference pairs without a reward model.',
    prereqs=[('7.2 Full vs PEFT', U + '7-2-full-fine-tuning-vs-peft-compared')],
    objectives=['Explain instruction tuning', 'Describe the RLHF pipeline', 'Explain how DPO simplifies preference tuning', 'Explain RLAIF and its trade-offs'],
    minute=['**Instruction tuning** fine-tunes on (instruction, good response) pairs so a model follows requests.',
            '**RLHF** trains a **reward model** on human preference pairs, then optimizes the model against it while keeping it close to the original.',
            '**DPO** learns straight from preference pairs, with no reward model or RL loop. **RLAIF** uses AI feedback to scale labeling.'],
    why='Bigger is not the same as helpful: InstructGPT showed a 1.3B aligned model preferred over a 175B unaligned one. Alignment methods decide tone, refusals, honesty and how a model weighs policy, which matters greatly in customer-facing and clinical settings.',
    idea='''### Instruction tuning

Supervised fine-tuning on many examples of instructions paired with good responses. It teaches the model to follow requests and use a helpful format (chapter 5.1).

### RLHF

1. People compare pairs of responses and pick the better one.
2. A **reward model** learns to predict those preferences.
3. The language model is optimized (often with PPO) to earn high reward, with a penalty for drifting too far from the starting model.

Powerful, but complex: several models, unstable training and the risk of **reward hacking**.

### DPO

Rafailov et al. (2023) showed the same objective can be optimized directly on preference pairs: raise the probability of the chosen response relative to the rejected one, measured against a frozen reference model. One supervised-style training loop; a β parameter sets how far it may move.

### RLAIF and constitutions

Human labels are slow and costly. **RLAIF** has a model produce the preference labels, often guided by a written set of principles (a **constitution**). It scales, but inherits the labeling model's biases, so spot-check with people.

Step through the two routes.''',
    flow=fd('RLHF and DPO from the same preference data',
            [('sft', 'Instruction-tuned model', None, 100, 130, 180, 'model'), ('pref', 'Preference pairs', 'chosen vs rejected', 320, 130, 160, 'data'),
             ('rm', 'Reward model', 'predicts preference', 520, 50, 160, 'process'), ('ppo', 'RL optimization', 'with KL penalty', 720, 50, 150, 'process'),
             ('dpo', 'DPO', 'direct, with reference', 520, 210, 160, 'process'), ('al', 'Aligned model', None, 720, 210, 150, 'output')],
            [('sft', 'pref'), ('pref', 'rm'), ('rm', 'ppo'), ('ppo', 'al', ", dashed: true"), ('pref', 'dpo'), ('dpo', 'al')],
            [('Start from an instruction-tuned model', 'It follows requests but not always the way reviewers prefer.', ['sft'], []),
             ('Collect preferences', 'Reviewers (or a model guided by principles) pick the better of two responses.', ['pref'], ['sft>pref']),
             ('RLHF route', 'Train a reward model, then optimize against it with a penalty for drifting. Powerful but complex.', ['rm', 'ppo'], ['pref>rm', 'rm>ppo']),
             ('DPO route', 'Optimize the preference pairs directly against a frozen reference. Simpler and stable.', ['dpo'], ['pref>dpo']),
             ('Aligned model', 'Either route yields a model whose responses better match preferences. Evaluate it (chapter 7.6).', ['al'], ['dpo>al', 'ppo>al'])]),
    ex_title='DPO on a toy policy',
    example='''The notebook gives a toy policy four ways to answer a customer: concise + correct + cites policy; long and hedging; concise but no source; overconfident guess. The reference model prefers "long and hedging" (0.40). Training on 100 preference pairs with DPO (β = 0.5):

| Step | Concise + cites | Long and hedging | KL from reference |
| --- | --- | --- | --- |
| 0 | 0.20 | 0.39 | 0.00 |
| 100 | **0.97** | 0.01 | 1.56 |
| 300 | 1.00 | 0.00 | 1.70 |

The preferred style dominates without any reward model. The KL divergence shows how far the policy moved from the reference; a larger β keeps it closer.''',
    nb=NB + '7-3-dpo-toy.ipynb', nb_min=10, nb_title='Preference tuning with DPO',
    nb_text='You will train a toy policy with the DPO loss. Then change β and add noisy preference pairs and see what happens.',
    mistakes=[('Inconsistent preference labels.', 'a model that learns the noise.', 'write labeling guidelines and measure agreement.'),
              ('Optimizing too hard.', 'reward hacking or drift from useful behavior.', 'keep a KL penalty or β; evaluate broadly.'),
              ('Trusting AI feedback blindly.', 'the labeler\'s biases baked in.', 'spot-check AI labels against people.')],
    uc='finance=2 healthcare=1',
    quiz=[('What does instruction tuning train on?', ['Raw web text', 'Instructions paired with good responses', 'Preference pairs only', 'Images'], 1, 'It is supervised fine-tuning on examples.'),
          ('What does the reward model in RLHF learn?', ['Grammar', 'To predict which response people prefer', 'Tokenization', 'Retrieval'], 1, 'It turns preferences into a score.'),
          ('How does DPO differ from RLHF?', ['It uses no data', 'It learns from preference pairs directly, without a reward model or RL loop', 'It needs more models', 'It is unsupervised'], 1, 'One stable training loop.'),
          ('What is a risk of RLAIF?', ['It is too slow', 'It inherits the labeling model\'s biases', 'It needs no principles', 'It removes alignment'], 1, 'Spot-check with people.'),
          ('In the worked example, what did β control?', ['Learning rate', 'How far the policy may move from the reference', 'Batch size', 'Vocabulary'], 1, 'Higher β keeps the policy closer.')],
    takeaways=['Instruction tuning teaches following; preference tuning teaches preferences.', 'DPO is a simpler, stable alternative to RLHF.', 'Label carefully and evaluate broadly after alignment.'],
    next='[7.4 Domain Adaptation and Continual Pretraining](./7-4-domain-adaptation-continual-pretraining.mdx).',
    deeper='InstructGPT, PPO, reward hacking, DPO derivation and constitutional AI'))

write(P + '7-4-domain-adaptation-continual-pretraining.mdx', dict(
    ch='7.4', deck=D, n=19, level='Advanced', minutes=15, hands=10,
    summary='Adapting a model to a specialist domain or keeping it current: domain-adaptive and task-adaptive pretraining, catastrophic forgetting, replay and other ways to keep old skills, and when retrieval is the cheaper answer.',
    prereqs=[('7.3 Alignment', U + '7-3-alignment-techniques-deep-dive'), ('2.6 Transfer learning', '/docs/deep-learning-foundations/2-6-transfer-learning-pretrain-then-adapt')],
    objectives=['Explain domain-adaptive and task-adaptive pretraining', 'Explain catastrophic forgetting', 'Use replay and other methods to limit forgetting', 'Decide between continual pretraining and retrieval'],
    minute=['**Domain-adaptive pretraining** continues training on unlabeled domain text (filings, clinical notes) so the model learns its vocabulary and style.',
            'Training on new data can **overwrite** old skills: **catastrophic forgetting**.',
            '**Replay** (mixing in old data), lower learning rates and adapters limit forgetting. For facts that change, retrieval is cheaper.'],
    why='General models misread specialist language: clinical abbreviations, filing jargon, network codes. Further pretraining helps, but can quietly damage general reasoning the business still relies on. Knowing how to adapt without forgetting avoids costly regressions.',
    idea='''### Domain-adaptive pretraining (DAPT)

Gururangan et al. (2020) showed that a second phase of pretraining on in-domain text improves downstream tasks in that domain. No labels are needed: the model keeps predicting tokens, now on domain documents.

### Task-adaptive pretraining (TAPT)

Pretraining further on the unlabeled text of the task itself (for example, all your trade notes) adds gains on top of DAPT, cheaply.

### Catastrophic forgetting

Gradient updates for the new domain also change weights that held old skills. With enough new-only data, old performance can collapse.

### Limiting forgetting

- **Replay**: mix a share of general or earlier data into new training.
- **Lower learning rates** and fewer steps.
- **Adapters** (chapter 7.2) leave the base weights untouched.
- **Evaluate old capabilities** after every adaptation.

### Or retrieve

If the goal is up-to-date facts rather than vocabulary and style, retrieval (Phase 6) is cheaper and avoids forgetting entirely.

Step through an adaptation with replay.''',
    flow=fd('Continual pretraining with replay',
            [('base', 'General model', None, 90, 130, 140, 'model'), ('dom', 'Domain text', 'unlabeled, large', 290, 50, 160, 'data'),
             ('rep', 'Replay share', 'general data', 290, 210, 150, 'data'), ('tr', 'Continue training', 'low learning rate', 500, 130, 170, 'process'),
             ('ev', 'Evaluate both', 'domain + general', 700, 130, 150, 'decision')],
            [('base', 'tr'), ('dom', 'tr'), ('rep', 'tr'), ('tr', 'ev')],
            [('Start general', 'A general model reads specialist text poorly but reasons well in general.', ['base'], []),
             ('Add domain text', 'Large amounts of unlabeled domain text teach vocabulary and style.', ['dom'], ['dom>tr']),
             ('Mix in replay', 'A share of general data keeps old skills in use, limiting forgetting.', ['rep'], ['rep>tr']),
             ('Train gently', 'Low learning rates and limited steps change the model without overwriting it.', ['tr'], ['base>tr']),
             ('Evaluate both sides', 'Check domain gains and general capability. A gain on one side can hide a loss on the other.', ['ev'], ['tr>ev'])]),
    ex_title='forgetting and replay',
    example='''The notebook trains a small model on one domain (digits 0–4), then continues training on a second domain (digits 5–9):

| Second stage | Accuracy on domain A | Accuracy on domain B |
| --- | --- | --- |
| Domain A only (before) | 99.3% | n/a |
| Domain B only | **0.0%** | 98.9% |
| B + 5% replay of A | 64.2% | 98.5% |
| B + 20% replay of A | **93.7%** | 97.0% |

Training on new data alone erased the old skill completely. A modest replay share kept most of it at a small cost on the new domain. Real language models forget less dramatically, but the same pressure applies.''',
    nb=NB + '7-4-forgetting-and-replay.ipynb', nb_min=10, nb_title='Catastrophic forgetting and replay',
    nb_text='You will measure forgetting and the effect of replay. Then lower the learning rate instead of replaying and compare.',
    mistakes=[('Evaluating only the new domain.', 'general reasoning quietly lost.', 'evaluate old and new capabilities after every adaptation.'),
              ('Continual pretraining to stay current.', 'repeated, costly retraining.', 'use retrieval for changing facts.'),
              ('No replay.', 'collapse of earlier skills.', 'mix in general or earlier data.')],
    uc='finance=2 healthcare=0',
    quiz=[('What is domain-adaptive pretraining?', ['Labeling data', 'Continuing pretraining on unlabeled domain text', 'Pruning', 'Prompting'], 1, 'The model keeps predicting tokens on domain documents.'),
          ('What is catastrophic forgetting?', ['Forgetting the prompt', 'Losing earlier skills when training on new data', 'A memory leak', 'Cache expiry'], 1, 'New updates overwrite old knowledge.'),
          ('What does replay do?', ['Replays logs', 'Mixes earlier data into new training', 'Restarts training', 'Deletes data'], 1, 'Old skills stay in use.'),
          ('When is retrieval better than continual pretraining?', ['For vocabulary', 'For facts that change', 'For style', 'Never'], 1, 'Retrieval updates instantly without forgetting.'),
          ('In the worked example, what was domain A accuracy after training on B only?', ['99.3%', '93.7%', '64.2%', '0.0%'], 3, 'The old skill was fully overwritten.')],
    takeaways=['Continue pretraining for domain language and style.', 'Guard against forgetting with replay, low rates or adapters.', 'Use retrieval for facts that change.'],
    next='[7.5 Model Compression](./7-5-model-compression-distillation-quantization-pruning.mdx).',
    deeper='DAPT and TAPT evidence, forgetting research and continual-learning methods'))

write(P + '7-5-model-compression-distillation-quantization-pruning.mdx', dict(
    ch='7.5', deck=D, n=24, level='Intermediate', minutes=15, hands=15,
    summary='Making models smaller and cheaper to run: quantization to fewer bits, pruning unimportant weights, and distillation into a small student, with where each one breaks and how to combine them.',
    prereqs=[('7.4 Domain adaptation', U + '7-4-domain-adaptation-continual-pretraining'), ('2.8 Hardware and cost', '/docs/deep-learning-foundations/2-8-hardware-for-ai-gpus-tpus-compute-economics')],
    objectives=['Explain quantization and its accuracy cliff', 'Explain magnitude pruning', 'Explain knowledge distillation', 'Combine and evaluate compression methods'],
    minute=['**Quantization** stores weights in fewer bits (16 → 8 → 4). **Pruning** removes unimportant weights. **Distillation** trains a small model to imitate a large one.',
            'Each saves memory and cost with little loss **up to a point**, then accuracy falls off a cliff.',
            'Combine them, and always re-evaluate on your own data after compressing.'],
    why='A model too slow or too large for its hardware does not ship: fraud scoring needs milliseconds; some hospitals run older GPUs. Compression is how capable models reach those settings at an acceptable cost.',
    idea='''### Quantization

Store each weight with fewer bits by mapping its range onto a small set of levels. 8-bit is usually almost lossless; 4-bit often close with good methods (such as GPTQ or AWQ); lower bit widths eventually break. Activations and the KV cache can be quantized too (chapter 4.5).

### Pruning

Remove weights with the smallest magnitudes, or whole neurons, heads or layers (**structured** pruning, which actually speeds up hardware). A short fine-tune afterwards often recovers accuracy.

### Distillation

Hinton et al. (2015) trained a small **student** on a large **teacher's** soft probabilities, which carry more information than hard labels ("this 3 looks a bit like an 8"). The teacher can label large amounts of unlabeled data, so the student needs few human labels.

### Combine and measure

A common recipe: distill into a smaller architecture, prune, then quantize. Every step can lose quality on rare cases, so evaluate on your full evaluation set, including the long tail.

Step through a compression pipeline.''',
    flow=fd('From a large model to a deployable one',
            [('t', 'Large teacher', 'accurate, slow', 90, 130, 150, 'model'), ('d', 'Distill', 'soft targets', 280, 130, 130, 'process'),
             ('s', 'Small student', None, 450, 130, 140, 'model'), ('p', 'Prune', 'remove small weights', 450, 240, 150, 'process'),
             ('q', 'Quantize', '8 or 4 bits', 640, 240, 140, 'process'), ('ev', 'Evaluate', 'incl. rare cases', 640, 130, 140, 'decision')],
            [('t', 'd'), ('d', 's'), ('s', 'p'), ('p', 'q'), ('q', 'ev')],
            [('Start with the large model', 'It meets the quality bar but is too slow or large for production.', ['t'], []),
             ('Distill', 'Train a small student on the teacher\\u2019s soft probabilities over plenty of unlabeled data.', ['d', 's'], ['t>d', 'd>s']),
             ('Prune', 'Remove weights or structures that contribute least; fine-tune briefly to recover.', ['p'], ['s>p']),
             ('Quantize', 'Store weights in fewer bits to cut memory and speed up inference.', ['q'], ['p>q']),
             ('Evaluate on everything', 'Compression often hurts rare cases first. Check the full evaluation set before shipping.', ['ev'], ['q>ev'])], h=290),
    ex_title='three ways to shrink one model',
    example='''The notebook compresses a 301,066-parameter network (97.6% accuracy on held-out digits):

| Method | Accuracy | Size |
| --- | --- | --- |
| 8-bit weights | 97.6% | 301 KB (4× smaller) |
| 4-bit weights | 97.8% | 151 KB (8×) |
| 2-bit weights | **10.0%** | 75 KB: past the cliff |
| Prune 50% of weights | 98.9% | |
| Prune 80% | 89.1% | |
| Prune 95% | 31.9% | |

Distillation: a student 124× smaller, trained on only 200 labeled images, reaches 92.2%. The same student distilled from the teacher on unlabeled images reaches **97.4%**, almost matching the teacher.''',
    nb=NB + '7-5-compression.ipynb', nb_min=15, nb_title='Quantize, prune and distill a model',
    nb_text='You will quantize, prune and distill a model and find where each breaks. Then prune 80% and fine-tune briefly to see how much comes back.',
    mistakes=[('Compressing without re-evaluating.', 'rare cases silently fail.', 'run the full evaluation set after each step.'),
              ('Unstructured pruning for speed.', 'smaller files but no faster inference.', 'use structured pruning or hardware-supported sparsity.'),
              ('Too few bits.', 'a sudden accuracy collapse.', 'step down in bit width and measure each step.')],
    uc='finance=0 healthcare=1',
    quiz=[('What does quantization do?', ['Removes layers', 'Stores weights with fewer bits', 'Adds data', 'Changes the tokenizer'], 1, 'Fewer bits per weight cut memory.'),
          ('What does magnitude pruning remove?', ['The largest weights', 'The smallest weights', 'All biases', 'The output layer'], 1, 'Small weights contribute least.'),
          ('Why do soft targets help distillation?', ['They are smaller', 'They carry more information than hard labels', 'They need no teacher', 'They remove bias'], 1, 'They show which classes the teacher finds similar.'),
          ('What tends to fail first after compression?', ['Common cases', 'Rare cases', 'Nothing', 'The tokenizer'], 1, 'Evaluate the long tail.'),
          ('In the worked example, what happened at 2-bit weights?', ['No change', 'A small drop', 'Accuracy collapsed to 10%', 'Accuracy rose'], 2, 'The model was past the cliff.')],
    takeaways=['Quantize, prune and distill to fit cost and hardware.', 'Each has a cliff; step down and measure.', 'Re-evaluate on the full set, including rare cases.'],
    next='[7.6 Evaluating Fine-Tuned Models](./7-6-evaluating-benchmarking-fine-tuned-models.mdx).',
    deeper='quantization methods, pruning types, distillation variants and combinations'))

write(P + '7-6-evaluating-benchmarking-fine-tuned-models.mdx', dict(
    ch='7.6', deck=D, n=29, level='Intermediate', minutes=15, hands=15,
    summary='How to tell whether a fine-tune really improved things: target-task metrics, general-capability and safety regressions, confidence intervals, contamination checks, LLM-as-judge biases and human evaluation.',
    prereqs=[('7.5 Compression', U + '7-5-model-compression-distillation-quantization-pruning'), ('5.6 Prompt evaluation', '/docs/prompt-engineering/5-6-prompt-optimization-evaluation-versioning-ab-testing')],
    objectives=['Evaluate target task, general capability and safety together', 'Report confidence intervals', 'Check evaluation data for contamination', 'Combine automated and human evaluation'],
    minute=['Every fine-tune needs three checks: the **target task**, **general capabilities** (regressions) and **safety**.',
            'Small evaluation sets are noisy: report **confidence intervals**, not just a score.',
            'Check for **contamination** (test items leaked into training) and combine automated judges with human review.'],
    why='A fine-tune that aces its own test can quietly lose general reasoning, safety behavior or performance on a group the test set forgot. In regulated settings, the evaluation record is what a model-risk or clinical review approves, so it must be complete and honest.',
    idea='''### Three layers

- **Target task**: the metric you fine-tuned for, on held-out data.
- **General capability**: benchmarks such as MMLU, or your own broad suite, to catch regressions.
- **Safety and policy**: refusals, harmful content, bias across groups.

### Uncertainty

With 50 test cases, a 5-point difference can be noise. Bootstrap or analytic intervals show how sure you are. Compare models on the same cases (chapter 5.6).

### Contamination

If test items, or close paraphrases, appeared in training data, scores are inflated. Check n-gram overlap between training and test sets, and keep test sets private.

### Judges and people

LLM judges scale evaluation but carry position, length and self-preference biases. Calibrate them against human labels, and keep people in the loop for high-stakes judgments.

Step through an evaluation.''',
    flow=fd('Three checks before a fine-tune ships',
            [('ft', 'Fine-tuned model', None, 90, 130, 150, 'model'), ('t', 'Target task', 'held-out set', 300, 40, 150, 'process'),
             ('g', 'General capability', 'broad suite', 300, 130, 160, 'process'), ('s', 'Safety and fairness', 'by group', 300, 220, 160, 'process'),
             ('ci', 'Intervals', 'and contamination check', 520, 130, 170, 'decision'), ('ok', 'Ship or fix', None, 730, 130, 130, 'output')],
            [('ft', 't'), ('ft', 'g'), ('ft', 's'), ('t', 'ci'), ('g', 'ci'), ('s', 'ci'), ('ci', 'ok')],
            [('A candidate model', 'The fine-tune looks good on the examples you watched during training.', ['ft'], []),
             ('Target task', 'Measure the metric you trained for on held-out data.', ['t'], ['ft>t']),
             ('General capability', 'Run a broad suite to catch regressions the target task cannot reveal.', ['g'], ['ft>g']),
             ('Safety and fairness', 'Check refusals, harmful content and performance by group.', ['s'], ['ft>s']),
             ('Quantify and verify', 'Add confidence intervals and a contamination check, then decide.', ['ci', 'ok'], ['t>ci', 'g>ci', 's>ci', 'ci>ok'])], h=280),
    ex_title='a narrow win and a broad loss',
    example='''The notebook trains a model on all digits (97.8% overall), then fine-tunes it hard on one narrow task, telling 3s from 8s:

| Model | Target task (3 vs 8) | General (all digits) |
| --- | --- | --- |
| Base | 95.3% | 97.8% |
| Fine-tuned | **100.0%** | **20.4%** |

The target metric alone would have approved a broken model.

**Intervals.** With 50 test cases the fine-tune scores 16.0% (95% interval 6.0%–26.0%); with all 540 cases, 20.4% (17.0%–23.7%). Small sets give wide intervals.

**Contamination.** One of three test questions shares four 8-word sequences with a training document: it must be removed or replaced.''',
    nb=NB + '7-6-evaluating-fine-tunes.ipynb', nb_min=15, nb_title='Evaluating a fine-tune properly',
    nb_text='You will measure task gain and capability loss, compute intervals and run a contamination check. Then fine-tune more gently and compare.',
    mistakes=[('Only the target metric.', 'general or safety regressions ship.', 'run all three layers of checks.'),
              ('Point scores on small sets.', 'decisions driven by noise.', 'report confidence intervals.'),
              ('Test data in training data.', 'inflated scores that do not hold in production.', 'check overlap and keep test sets private.')],
    uc='finance=0 healthcare=2',
    quiz=[('Why check general capability after a fine-tune?', ['It is free', 'Fine-tuning can cause regressions the target task does not reveal', 'It is required by LoRA', 'It speeds training'], 1, 'Narrow training can damage broad skills.'),
          ('What does a confidence interval show?', ['Speed', 'How uncertain a score is', 'Model size', 'Cost'], 1, 'Small samples give wide intervals.'),
          ('What is contamination?', ['A virus', 'Test items or paraphrases present in training data', 'Bad labels', 'Low accuracy'], 1, 'It inflates scores.'),
          ('How should LLM judges be used?', ['Blindly', 'Calibrated against human labels, with debiasing', 'Never', 'Only for code'], 1, 'They carry known biases.'),
          ('In the worked example, what happened to general accuracy after the narrow fine-tune?', ['It rose', 'It stayed at 97.8%', 'It fell to 20.4%', 'It was not measured'], 2, 'The narrow win hid a broad loss.')],
    takeaways=['Evaluate the target task, general capability and safety together.', 'Report intervals and check for contamination.', 'Calibrate judges and keep people in the loop.'],
    next='[7.7 Deploying Custom Models](./7-7-deployment-considerations-for-custom-models.mdx).',
    deeper='benchmarks, statistics, contamination detection and judge calibration'))

write(P + '7-7-deployment-considerations-for-custom-models.mdx', dict(
    ch='7.7', deck=D, n=34, level='Intermediate', minutes=15, hands=10,
    summary='Getting a fine-tuned model safely into production: merged models versus many adapters on one base, shadow and canary rollouts, monitoring for drift and regressions, versioning and rollback.',
    prereqs=[('7.6 Evaluating fine-tunes', U + '7-6-evaluating-benchmarking-fine-tuned-models')],
    objectives=['Choose between merged models and multi-adapter serving', 'Plan a shadow and canary rollout', 'Size a canary against detection time', 'Monitor and roll back custom models'],
    minute=['Serve one fine-tune **merged** into its base for speed, or many as **adapters** on one shared base to save memory.',
            'Roll out in stages: **shadow** (copies, no user impact), **canary** (a small share of users), then everyone.',
            'Monitor quality and drift by version, and keep **rollback** one switch away.'],
    why='A model that passed evaluation can still fail on live traffic: a population the test set missed, a seasonal shift, an integration bug. Staged rollouts and monitoring turn those failures into small, quickly reversed incidents instead of firm-wide ones.',
    idea='''### Serving fine-tunes

- **Merged**: fold the LoRA update into the base weights. Fastest per request, but every fine-tune needs a full model copy.
- **Multi-adapter**: keep one base model in memory and load small adapters per request (as S-LoRA does). Many fine-tunes share one GPU at a small throughput cost.

### Staged rollout

1. **Shadow**: send copies of live requests to the new model; compare outputs offline; users see nothing.
2. **Canary**: send a small share of real traffic; watch error rates, feedback and business metrics.
3. **Ramp** gradually, with automatic rollback on alarms.

### Monitoring and versioning

Track quality signals per model version: errors, refusals, escalations, user corrections, input drift. Log which base, adapter and prompt served each request. Keep the previous version deployable for instant rollback.

Step through a rollout.''',
    flow=fd('From an approved model to everyone',
            [('m', 'Approved fine-tune', 'passed 7.6 checks', 90, 130, 170, 'model'), ('sh', 'Shadow', 'copies, no impact', 300, 130, 140, 'process'),
             ('cn', 'Canary', '5% of traffic', 480, 130, 130, 'process'), ('mon', 'Healthy?', 'errors, drift', 650, 130, 130, 'decision'),
             ('all', 'Ramp to 100%', None, 790, 60, 120, 'output'), ('rb', 'Roll back', 'one switch', 790, 210, 120, 'risk')],
            [('m', 'sh'), ('sh', 'cn'), ('cn', 'mon'), ('mon', 'all', ", label: 'yes'"), ('mon', 'rb', ", label: 'no'")],
            [('An approved model', 'It passed the evaluation gate, but live traffic is different.', ['m'], []),
             ('Shadow first', 'Copies of real requests go to the new model; outputs are compared offline. Users see nothing.', ['sh'], ['m>sh']),
             ('Then a canary', 'A small share of real users gets the new model, so problems affect few people.', ['cn'], ['sh>cn']),
             ('Watch and decide', 'If error rates, feedback and drift stay healthy, ramp up; if not, roll back instantly.', ['mon', 'all', 'rb'], ['cn>mon', 'mon>all', 'mon>rb'])]),
    ex_title='adapters and canary size',
    example='''**Memory for 12 fine-tunes of an 8B model** (16-bit weights; rank-16 adapters on 4 matrices in 32 layers):

| Fine-tunes | Merged copies | One base + adapters |
| --- | --- | --- |
| 1 | 16.0 GB | 16.0 GB |
| 4 | 64.0 GB | 16.1 GB |
| 12 | **192.0 GB** | **16.4 GB** |

Each adapter is about 34 MB.

**Canary size.** The old model fails 2% of requests; the new one silently fails 4%; traffic is 20,000 requests an hour:

| Canary share | Detected after | Requests to the bad model by then |
| --- | --- | --- |
| 1% | about 133 minutes | 443 |
| 5% | about 27 minutes | 450 |
| 25% | about 6 minutes | 500 |

A bigger canary detects the problem much **faster**, while the number of affected requests stays similar. The trade-off is speed of learning, not total harm.''',
    nb=NB + '7-7-serving-and-rollout.ipynb', nb_min=10, nb_title='Serving many fine-tunes and rolling out safely',
    nb_text='You will size multi-adapter serving and simulate canaries. Then make the regression smaller and see how long detection takes.',
    mistakes=[('Big-bang deploys.', 'every user hit by a regression at once.', 'shadow, canary, then ramp with alarms.'),
              ('One merged copy per tenant.', 'GPU memory and cost grow with every fine-tune.', 'serve adapters on a shared base.'),
              ('No version in the logs.', 'incidents cannot be traced or reversed.', 'log base, adapter and prompt versions per request.')],
    uc='finance=2 healthcare=2',
    quiz=[('What is the advantage of merging a LoRA adapter?', ['Less memory for many tasks', 'No extra latency per request', 'No evaluation needed', 'Smaller logs'], 1, 'The update is folded into the weights.'),
          ('Why serve many adapters on one base?', ['It is required', 'Memory stays near one model instead of one copy per fine-tune', 'It improves accuracy', 'It removes rollouts'], 1, 'Adapters are tiny compared with full copies.'),
          ('What does shadow deployment do?', ['Hides logs', 'Sends copies of live requests to the new model without users seeing results', 'Deletes the old model', 'Doubles traffic to users'], 1, 'It tests on real inputs with no user impact.'),
          ('What does a larger canary mainly change?', ['Total harm', 'How quickly a regression is detected', 'Model accuracy', 'Adapter size'], 1, 'More traffic gives evidence faster.'),
          ('In the worked example, how much memory did 12 fine-tunes need with adapters?', ['192 GB', '64 GB', '16.4 GB', '34 MB'], 2, 'One base model plus twelve small adapters.')],
    takeaways=['Merge for one tenant; share a base with adapters for many.', 'Roll out with shadow, canary and ramp.', 'Monitor by version and keep rollback instant.'],
    next='Phase 8 begins with [8.1 What Is an Agent?](../08-agents-foundations/8-1-what-is-an-agent-classical-ai-to-llm-agents.mdx).',
    deeper='S-LoRA and serving systems, rollout strategies and monitoring'))

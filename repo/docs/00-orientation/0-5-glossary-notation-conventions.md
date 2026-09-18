---
title: "Glossary & Notation Conventions"
sidebar_label: "0.5 Glossary & Notation Conventions"
sidebar_position: 5
chapter: "0.5"
---

# Glossary & Notation Conventions

A living reference for terms and notation used consistently across the site. Individual
chapters don't redefine these — they link back here.

## Conventions used throughout the site

- **Chapter IDs** are written `phase.chapter`, e.g. `10.4` means Phase 10, chapter 4. The flight
  label at the top of every page (e.g. `Chapter 10.4 · Phase 10`) uses this same numbering.
- **`[v3]` / `[v4]` / `[v5]` tags** on a chapter title mark content added or expanded in that
  review pass — see the site's Changelog for what each pass covered.
- **"HL survey"** on a chapter marks it as using the lighter four-section landscape template
  (Phases 9 and 14 only) rather than the full seven-section Content Standard.
- Code blocks use language-tagged fencing (` ```python `, ` ```bash `, etc.) and are always
  runnable/copy-pasteable as written — no partial snippets presented as complete.
- Mermaid diagrams are used for anything architectural that will change over time (flow charts,
  sequence diagrams); static SVG illustrations are used for anything conceptual/decorative.

## Core terms

| Term | Definition |
|---|---|
| **Agent** | A system that uses an LLM to decide its own sequence of actions (tool calls, sub-tasks) toward a goal, rather than following a fixed, human-authored control flow. See 8.1 and 8.8 for the full agent-vs-workflow-vs-copilot distinction. |
| **RAG (Retrieval-Augmented Generation)** | Augmenting an LLM's response with content retrieved from an external knowledge source at inference time, rather than relying solely on what the model learned during training. See Phase 6. |
| **Fine-tuning** | Further training a pretrained model's weights on a smaller, task- or domain-specific dataset. See Phase 7. |
| **SLM (Small Language Model)** | A language model deliberately sized down from frontier-scale LLMs for cost, latency, privacy, or on-device deployment reasons. See 13.11–13.13. |
| **Tool / Function Calling** | A model's ability to emit a structured request to invoke an external function/API, whose result is then fed back into the model's context. See 5.3, 5.4, 8.4. |
| **Trajectory (agent eval)** | The full sequence of an agent's tool calls and intermediate reasoning steps toward an answer — evaluated separately from whether the final answer was correct. See 15.2. |
| **OBO (On-Behalf-Of) flow** | An OAuth pattern where an agent acts using a token scoped to a specific human user's permissions, rather than a standing service-account identity. See 15.5. |
| **Autonomy Level (L0–L5)** | A framework for describing how much of a task an agent is trusted to complete without human approval, from L0 (no autonomy) to L5 (fully autonomous). See 10.8. |
| **Landing zone** | The pre-configured, governed cloud environment (network, IAM, guardrails) an enterprise agent platform is deployed into. See 15.10. |

## Foundations (Phases 1–2)

| Term | Definition |
|---|---|
| **Supervised learning** | Learning a mapping from inputs to labelled outputs. See 1.3. |
| **Unsupervised learning** | Finding structure — clusters, components, densities — in unlabelled data. See 1.3. |
| **Reinforcement learning** | Learning a policy from reward signals produced by interacting with an environment. See 1.3, and 7.3 for its use in alignment. |
| **Feature** | A single measured input variable a model reads. Feature engineering is the work of deriving useful ones. See 1.4, 1.7. |
| **Train / validation / test split** | The three-way partition that keeps model selection honest: fit on train, tune on validation, report on test. See 1.4. |
| **Overfitting** | Fitting noise in the training data so that performance on unseen data degrades. See 1.4. |
| **Bias–variance trade-off** | The tension between a model too simple to capture the signal and one so flexible it captures noise. See 1.4. |
| **Epoch / batch** | One pass over the training set; the subset of examples processed per parameter update. See 2.2. |
| **Gradient descent** | Iteratively adjusting parameters against the gradient of a loss function. Adam and momentum are variants. See 2.2. |
| **Transformer** | The attention-based architecture underneath essentially every modern language model. See 2.5. |
| **Attention** | The mechanism by which a token's representation is computed as a weighted combination of other tokens' representations. See 2.5. |
| **Transfer learning** | Reusing a model pretrained on a large general corpus as the starting point for a narrower task. See 2.6. |
| **Inference vs. training compute** | The distinct cost profiles of running a model versus building one — different hardware economics, different optimisation targets. See 2.8. |

## Language models and generation (Phases 3–5)

| Term | Definition |
|---|---|
| **Token** | The unit a model actually reads and bills for — a sub-word fragment produced by a tokenizer. See 3.1, 3.5. |
| **Embedding** | A dense vector representation of text (or other data) in which distance approximates semantic similarity. See 3.1, 6.2. |
| **Causal LM / Masked LM** | Predicting the next token given previous tokens, versus reconstructing masked tokens from both sides. See 3.3. |
| **Scaling laws** | Empirical relationships between model size, data, compute and loss. See 3.6. |
| **Emergent ability** | A capability that appears at scale without being explicitly trained for — a contested but load-bearing idea in model selection. See 3.6. |
| **Base model** | A pretrained model that has not been instruction-tuned or aligned; it continues text rather than following requests. See 3.7, 7.3. |
| **Decoding strategy** | How a token is chosen from the model's output distribution — greedy, beam, top-k, top-p, temperature. See 4.3. |
| **Context window** | The maximum number of tokens a model can attend to in one request; the binding constraint on cost, latency and how much you can stuff into a prompt. See 4.5. |
| **Hallucination** | Fluent output that is unsupported by the model's inputs or by fact. Types and mitigations in 4.6. |
| **Zero-shot / few-shot** | Prompting with no examples, versus prompting with a handful of demonstrations. See 5.1. |
| **Chain-of-thought (CoT)** | Prompting the model to produce intermediate reasoning before its answer. See 5.2, and 8.7 for the agentic variants. |
| **Structured output** | Constraining generation to a schema (JSON, a grammar) so downstream code can rely on the shape. See 5.3, 5.4. |
| **Guardrail** | A check applied to a model's input or output — policy, schema, classifier — that can block or rewrite it. See 5.5. |
| **Prompt injection** | An attack in which untrusted content in the model's context redirects its behaviour. See 5.5, 15.4. |

## Retrieval and knowledge (Phase 6)

| Term | Definition |
|---|---|
| **Chunking** | Splitting source documents into retrievable units; chunk size and overlap materially change retrieval quality. See 6.4. |
| **Vector database** | A store optimised for approximate nearest-neighbour search over embeddings. See 6.3. |
| **Hybrid search** | Combining lexical (BM25-style) and vector retrieval to catch both exact terms and paraphrases. See 6.5. |
| **Reranking** | A second, more expensive scoring pass over retrieved candidates before generation. See 6.4, 6.5. |
| **GraphRAG** | Retrieval over a knowledge graph rather than, or alongside, a flat vector index. See 6.5, 6.6. |
| **Agentic RAG** | Letting an agent decide what to retrieve, how often, and when to stop. See 6.5. |
| **Faithfulness** | Whether a generated answer is actually supported by the retrieved context — measured separately from whether it is correct. See 6.8. |
| **Semantic cache** | Serving a previously generated response for a semantically equivalent request. See 6.7. |
| **OKF (Open Knowledge Format)** | A portable, agent-readable knowledge representation covered in 6.10. |

## Customisation (Phases 7, 13)

| Term | Definition |
|---|---|
| **PEFT** | Parameter-efficient fine-tuning — adapting a model by training a small set of added parameters instead of all weights (LoRA and relatives). See 7.2. |
| **Instruction tuning** | Fine-tuning on instruction–response pairs so a base model follows requests. See 7.3. |
| **RLHF / RLAIF / DPO** | Alignment methods that optimise a model against preferences — human-labelled, AI-labelled, or directly from preference pairs. See 7.3. |
| **Distillation** | Training a smaller student model to reproduce a larger teacher's behaviour. See 7.5, 13.12. |
| **Quantization** | Representing weights and activations at lower numeric precision to cut memory and latency. See 7.5. |
| **Continual pretraining** | Extending pretraining on domain corpora before task-level fine-tuning. See 7.4. |
| **MoE (Mixture of Experts)** | An architecture that routes each token through a subset of specialist sub-networks. See 13.4. |
| **Speculative decoding** | Using a cheap draft model to propose tokens a larger model verifies, cutting latency. See 13.10. |
| **Model card** | The document recording a model's training data, intended use, evaluation results and limitations. See 13.8. |

## Agents and orchestration (Phases 8–12)

| Term | Definition |
|---|---|
| **Agent loop** | The plan → act → observe → reflect cycle an agent repeats until a stopping condition. See 8.3. |
| **ReAct** | Interleaving reasoning traces with tool actions in one loop. See 8.3, 8.7. |
| **Reflection** | An agent critiquing and revising its own output before returning it. See 8.7, 10.1. |
| **Context engineering** | Deliberately deciding what enters the model's context each turn — retrieval, summaries, memory, tool schemas — rather than appending history. See 8.6. |
| **Short-term vs. long-term memory** | Within-session working state versus knowledge persisted across sessions. See 8.5. |
| **Workflow vs. agent** | A fixed, human-authored control flow versus a model-decided one. Terminology untangled in 8.8. |
| **Copilot / assistant** | Product framings for human-in-the-loop AI, distinguished from agent in 8.8. |
| **Deterministic / non-deterministic orchestration** | Composing rule-driven steps with model-decided ones in one system. See 10.4. |
| **Sandboxing** | Executing agent-generated code or commands in an isolated environment with constrained permissions. See 10.5. |
| **Human-in-the-loop (HITL)** | Designed points where a person approves, corrects or escalates an agent's action. See 10.6. |
| **Topology (multi-agent)** | The shape of a multi-agent system — supervisor, hierarchy, network, pipeline. See 11.2. |
| **MCP (Model Context Protocol)** | A protocol for exposing tools, data and prompts to models through a common interface. See 9.4, 12.6. |
| **A2A (agent-to-agent)** | Protocols for interoperability between independently built agents. See 9.4, 12.7. |

## Operations, governance and product (Phases 14–15, 18)

| Term | Definition |
|---|---|
| **AgentOps / LLMOps** | The operational lifecycle for agentic and LLM systems: develop, evaluate, deploy, monitor, improve. See 15.1. |
| **Testing pyramid (agentic)** | Layered evaluation — unit-level assertions, trajectory checks, end-to-end outcomes, live monitoring. See 15.2. |
| **Observability / tracing** | Recording each step, tool call, token count and latency of a run so failures can be reconstructed. See 15.3. |
| **LLM gateway / router** | A shared entry point that handles model selection, retries, quotas, logging and policy for all traffic. See 15.6. |
| **Red-teaming** | Adversarial testing aimed at making a system misbehave, rather than confirming it behaves. See 15.2, 15.4. |
| **NIST AI RMF / ISO 42001 / EU AI Act** | The risk framework, management-system standard and regulation most enterprise programmes map to. See 15.7. |
| **FinOps (for AI)** | Attributing and controlling the cost of model and agent workloads. See 15.8. |
| **Human oversight** | The governance requirement that a person remains accountable for an autonomous system's decisions. See 15.9. |
| **Portfolio rubric** | The assessment criteria used to judge capstone work in Phase 18. See 18.3. |

## Abbreviations

| Short | Long |
|---|---|
| AGI | Artificial General Intelligence |
| A2A | Agent-to-Agent (protocol family) |
| BPE | Byte-Pair Encoding |
| CoT | Chain-of-Thought |
| DPO | Direct Preference Optimization |
| GRC | Governance, Risk & Compliance |
| HITL | Human-in-the-Loop |
| LLM / SLM | Large / Small Language Model |
| LoRA | Low-Rank Adaptation |
| MCP | Model Context Protocol |
| MoE | Mixture of Experts |
| PEFT | Parameter-Efficient Fine-Tuning |
| PHI / PII | Protected Health Information / Personally Identifiable Information |
| RAG | Retrieval-Augmented Generation |
| RLHF / RLAIF | Reinforcement Learning from Human / AI Feedback |
| SFT | Supervised Fine-Tuning |
| TTC | Test-Time Compute |

## Notation

- Model/architecture math uses standard ML notation (bold lowercase for vectors, bold uppercase
  for matrices) — introduced locally in each Deep-Dive section where first used, not assumed.
- Architecture diagrams always label data flow direction explicitly; an unlabeled arrow is
  considered a chapter bug — please file an issue if you find one.

| Symbol | Reading |
|---|---|
| *x*, **x**, **X** | scalar, vector, matrix |
| *θ* | the set of model parameters being learned |
| *ŷ* | a predicted value, against the true *y* |
| *L*(·) | a loss function |
| ∇ | gradient with respect to the parameters |
| *η* | learning rate |
| *P*(*a* \| *b*) | probability of *a* given *b* |
| *k*, *n*, *d* | a count of items, a dataset size, a vector dimension |

*This glossary grows as new chapters introduce new recurring terms — see the Contribution Guide
(Phase 18) for how to propose an addition.*

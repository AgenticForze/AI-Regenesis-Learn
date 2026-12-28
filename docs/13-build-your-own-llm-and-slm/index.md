---
title: "Phase 13 — Building Your Own Language Models: LLMs & SLMs"
sidebar_label: "Overview"
sidebar_position: 0
---

# Phase 13 — Building Your Own Language Models: LLMs & SLMs

An optional, advanced infrastructure track: pretraining data pipelines, distributed training, synthetic data, inference optimization, and SLMs — for readers who need to build, not just fine-tune, a model.

**About 3 hours of reading and 3.5 hours of hands-on practice**, in fourteen chapters. Every chapter has objectives, an interactive diagram, a worked example, a Colab notebook and a scored quiz. The notebooks run real code on a CPU (PyTorch and the Hugging Face `tokenizers` library), including a tiny GPT you pretrain yourself; no GPU or API key is needed.

**Who it is for.** Read all of it if you build or validate models. Everyone else can read [13.1](./13-1-why-build-your-own-model-build-vs-buy-vs-fine-tune.mdx), [13.11](./13-11-small-language-models-slms-what-why-and-when.mdx) and [13.13](./13-13-llm-vs-slm-comparison-table.mdx) for the decisions, and skim the rest.

## Teaching deck

[**Phase 13 slides: Build Your Own LLM & SLM**](pathname:///decks/phase-13-build-your-own-llm-slm.html) is one 76-slide interactive deck for the whole phase: an introduction, one module per chapter (overview, three content slides, top 5 anti-patterns) and a wrap-up with a mini project. Use **← →**, **M** for modules and **N** for presenter notes.

## Chapters

- [13.1 Why Build Your Own Model? Build vs Buy vs Fine-Tune](./13-1-why-build-your-own-model-build-vs-buy-vs-fine-tune.mdx)
- [13.2 Pretraining Data Pipelines](./13-2-pretraining-data-pipelines.mdx)
- [13.3 Tokenizer Design & Training for a New Model](./13-3-tokenizer-design-and-training-for-a-new-model.mdx)
- [13.4 Architecture Choices: Dense vs Mixture-of-Experts](./13-4-model-architecture-design-choices-dense-vs-moe.mdx)
- [13.5 Distributed Training Infrastructure](./13-5-distributed-training-infrastructure.mdx)
- [13.6 The Pretraining Run: Compute, Hyperparameters & Curriculum](./13-6-the-pretraining-run-curriculum-hyperparameters-compute-budgeting.mdx)
- [13.7 Synthetic Data Generation & Data Distillation](./13-7-synthetic-data-generation-and-data-distillation.mdx)
- [13.8 Post-Training Your Base Model: SFT, DPO & Model Cards](./13-8-post-training-your-base-model-sft-rlhf-dpo-recap-and-model-cards.mdx)
- [13.9 Evaluating a Newly Trained Base Model](./13-9-evaluating-a-newly-trained-base-model.mdx)
- [13.10 Inference Optimization & Speculative Decoding](./13-10-inference-optimization-and-speculative-decoding.mdx)
- [13.11 Small Language Models: What, Why and When](./13-11-small-language-models-slms-what-why-and-when.mdx)
- [13.12 Building SLMs: Distillation, Pruning & Edge Deployment](./13-12-building-slms-distillation-pruning-edge-deployment.mdx)
- [13.13 LLM vs SLM: Comparison Table](./13-13-llm-vs-slm-comparison-table.mdx)
- [13.14 Case Study: A Small Domain Model, End to End](./13-14-case-study-blueprint-standing-up-a-small-domain-specific-model-end-to-end.mdx)

## Hands-on notebooks

All fourteen notebooks live in the [`notebooks/phase-13`](https://github.com/AgenticForze/AI-Regenesis-Learn/tree/main/notebooks/phase-13) folder on GitHub. Each chapter's **Open in Colab** button opens its notebook directly.

---
title: "Phase 7 — Fine-Tuning, Alignment & Model Customization"
sidebar_label: "Overview"
sidebar_position: 0
---

# Phase 7 — Fine-Tuning, Alignment & Model Customization

When to fine-tune instead of prompt or retrieve, and how to do it — PEFT, RLHF/DPO, distillation, and deployment.

**About 1.75 hours of reading and 1.4 hours of hands-on practice**, in seven chapters. Every chapter has objectives, an interactive diagram, a worked example, a Colab notebook (CPU only, no downloads) and a scored quiz.

## Teaching deck

[**Phase 7 slides: Fine-Tuning & Alignment**](pathname:///decks/phase-7-finetuning-alignment.html) is one 41-slide interactive deck for the whole phase. It has 9 modules: an introduction, one module per chapter and a wrap-up with a mini project. Each module opens with an overview and closes with the top 5 production anti-patterns.

Use **← →** to move between slides, **M** for the module menu, **N** for presenter notes and **A** to switch animation on or off. Every chapter also has a **Slides for this chapter** button that opens the deck at its module.

## Chapters

- [7.1 When to Fine-Tune vs. Prompt vs. RAG: A Decision Framework](./7-1-fine-tune-vs-prompt-vs-rag-decision-framework.mdx)
- [7.2 Full Fine-Tuning vs. Parameter-Efficient Fine-Tuning, Compared](./7-2-full-fine-tuning-vs-peft-compared.mdx)
- [7.3 Alignment Techniques Deep Dive: Instruction Tuning, RLHF, RLAIF, DPO](./7-3-alignment-techniques-deep-dive.mdx)
- [7.4 Domain Adaptation & Continual Pretraining](./7-4-domain-adaptation-continual-pretraining.mdx)
- [7.5 Model Compression: Distillation, Quantization, Pruning](./7-5-model-compression-distillation-quantization-pruning.mdx)
- [7.6 Evaluating & Benchmarking Fine-Tuned Models](./7-6-evaluating-benchmarking-fine-tuned-models.mdx)
- [7.7 Deployment Considerations for Custom Models](./7-7-deployment-considerations-for-custom-models.mdx)

## Hands-on notebooks

All seven notebooks live in the [`notebooks/phase-7`](https://github.com/AgenticForze/AI-Regenesis-Learn/tree/main/notebooks/phase-7) folder on GitHub. Each chapter's **Open in Colab** button opens its notebook directly. Small models stand in for large ones, so LoRA, DPO, forgetting, compression and rollout mechanics run on a CPU in seconds.

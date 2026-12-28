---
title: "Phase 6 — Retrieval-Augmented Generation & Knowledge Systems"
sidebar_label: "Overview"
sidebar_position: 0
---

# Phase 6 — Retrieval-Augmented Generation & Knowledge Systems

Grounding LLMs in real knowledge: vector search, RAG architecture, GraphRAG, semantic caching, and
Google Cloud's Open Knowledge Format.

**About 2.5 hours of reading and 2.2 hours of hands-on practice**, in ten chapters plus the interactive course. Every chapter has objectives, an interactive diagram, a worked example, a Colab notebook (no GPU, keys or downloads needed) and a scored quiz. Each chapter's **Slides for this chapter** button opens the matching module of the RAG course deck below.

## Chapters

- [6.1 Why RAG? The Limits of Parametric Knowledge](./6-1-why-rag-limits-of-parametric-knowledge.mdx)
- [6.2 Embeddings & Vector Search Foundations](./6-2-embeddings-vector-search-foundations.mdx)
- [6.3 Vector Databases Compared](./6-3-vector-databases-compared.mdx)
- [6.4 RAG Architecture Deep Dive](./6-4-rag-architecture-deep-dive.mdx)
- [6.5 Advanced RAG Patterns](./6-5-advanced-rag-patterns.mdx)
- [6.6 Knowledge Graphs + LLMs](./6-6-knowledge-graphs-and-llms.mdx)
- [6.7 Caching Infrastructure for GenAI & Agents](./6-7-caching-infrastructure-for-genai-and-agents.mdx)
- [6.8 Evaluating RAG Systems: Retrieval Metrics, Faithfulness, RAGAS](./6-8-evaluating-rag-systems.mdx)
- [6.9 RAG Reference Architecture Blueprint](./6-9-rag-reference-architecture-blueprint.mdx)
- [6.10 Open Knowledge Format (OKF): A Portable, Agent-Readable Knowledge Standard](./6-10-open-knowledge-format.mdx)
- [6.11 Interactive Course: RAG from Zero to Production Architecture](./6-11-interactive-course-rag-zero-to-production.mdx)

## Interactive course deck

[RAG: From Zero to Production Architecture](pathname:///decks/rag-full-course.html) is a 176-slide
visual course covering this phase end to end in 18 modules — ingestion, chunking, embeddings,
vector indexes, retrieval, reranking, query intelligence, generation, advanced architectures,
multimodal RAG, evaluation, production, security, the AI-SDLC, agent harnesses, a capstone and
forward deployed engineering. Each module opens with an overview and closes with its top five
production anti-patterns.

It opens full screen in the browser. Use the arrow keys to move between slides, **M** for the
module menu, **N** for presenter notes and **A** to turn the diagram animations on or off.

## Hands-on notebooks

All ten notebooks live in the [`notebooks/phase-6`](https://github.com/AgenticForze/AI-Regenesis-Learn/tree/main/notebooks/phase-6) folder on GitHub. Each chapter's **Open in Colab** button opens its notebook directly. They build retrievers, indexes, caches, a knowledge graph and evaluation metrics from scratch with scikit-learn, NumPy and NetworkX.

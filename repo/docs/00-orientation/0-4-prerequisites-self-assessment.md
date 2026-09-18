---
title: "Prerequisites Self-Assessment"
sidebar_label: "0.4 Prerequisites Self-Assessment"
sidebar_position: 4
chapter: "0.4"
---

# Prerequisites Self-Assessment

A quick, honest checklist to figure out where to enter the curriculum. You don't need to check
every box in a section to start there — these are meant to catch the case where you'd be lost on
page one of a phase, not to gatekeep.

## Can I skip straight to Phase 5 (Prompting)?

Check yes if you can comfortably answer:

- [ ] What's the difference between supervised and unsupervised learning?
- [ ] What is a transformer, at a conceptual level (attention, not the math)?
- [ ] What's the difference between a base model and an instruction-tuned model?
- [ ] What does "context window" mean and why does it matter for cost/latency?

All four checked → start at **Phase 5**. Missing one or two → skim **Phase 3–4** first. Missing
most → start at **Phase 1**.

## Can I skip straight to Phase 8 (Agent Foundations)?

Check yes if, in addition to the Phase 5 list above, you can answer:

- [ ] What's the difference between RAG and fine-tuning, and when would you reach for each?
- [ ] What is function/tool calling, at a conceptual level?
- [ ] Have you built at least one working LLM API integration (even a simple chatbot)?

All checked → start at **Phase 8**, use Phase 9's framework landscape as your first stop, and
treat Phase 6/7 as reference material to pull from as needed rather than a required read.

## Can I skip straight to Phase 15/16 (Enterprise / Domain)?

Check yes if:

- [ ] You've designed or operated at least one agentic system with real users or real data.
- [ ] You're comfortable with the four core agentic design patterns (reflection, tool use,
      planning, multi-agent collaboration) — Phase 10.1.
- [ ] You know what a reference architecture diagram for a tool-using agent looks like.

All checked → the **Advanced / Architect Track** (see [0.2](./0-2-learning-paths-personas.md))
is your fastest route in.

## The scored version

If the checklists left you between two answers, score yourself instead. One point per statement
you could defend out loud to a colleague — not one you merely recognise.

### Section A — Machine learning literacy

1. I can explain the difference between supervised, unsupervised and reinforcement learning.
2. I can explain what overfitting is and name two ways to detect it.
3. I know why a model is evaluated on data it was not trained on.
4. I can read a precision/recall trade-off and say which one matters for a given business problem.

### Section B — Deep learning and language models

5. I can describe what attention does in a transformer, without the math.
6. I know what tokenization is and why token counts, not word counts, drive cost.
7. I can explain the difference between pretraining, fine-tuning and prompting.
8. I know the difference between a base model and an instruction-tuned or aligned model.

### Section C — Applied GenAI

9. I have shipped or prototyped something that calls an LLM API.
10. I can explain when RAG is the right answer and when fine-tuning is.
11. I know what structured output / function calling is and why validation matters.
12. I have written a system prompt that had to survive adversarial user input.

### Section D — Agentic systems

13. I can describe the agent loop — plan, act, observe, reflect.
14. I know what agent memory is, and why short-term and long-term memory are different problems.
15. I have used at least one orchestration framework (LangGraph, CrewAI, AutoGen, an SDK).
16. I can name a failure mode specific to agents rather than to models.

### Section E — Enterprise and operations

17. I have taken an AI system through a security, risk or compliance review.
18. I can name the evaluation layers an agentic system needs beyond "does the answer look right".
19. I know what my organisation's cost driver is for LLM workloads — tokens, GPUs or seats.
20. I can name a regulation or standard that applies to AI in my industry.

### Scoring

| Score | Entry point | Track |
|---|---|---|
| 0–5 | **Phase 1** — start at the beginning; Phase 0 plus Phase 1 is the right first month | Foundations |
| 6–10 | **Phase 3 or 4** — you have the vocabulary; you need the model mechanics before prompting | Foundations |
| 11–14 | **Phase 5**, then Phase 6 or straight to Phase 8 | Practitioner / Builder |
| 15–17 | **Phase 8**, treating Phases 6 and 7 as reference | Practitioner / Builder |
| 18–20 | **Phase 10**, then 11 → 12 → 14 → 15 | Advanced / Architect |

A low score in one section and a high score elsewhere is common and is not a problem — it is a
reading list. Score 18 overall but zero in Section E, and Phase 15 is your gap, not Phase 1.
The [curriculum builder](https://agenticforze.github.io/AI-Regensis-Learn/lms/) will flag exactly
this: add the phases you scored well on and it names the prerequisite phases you skipped.

## Math background

Phase 1.8 (Math Refresher) exists precisely so you don't need to have this memorized going in —
it's a just-in-time reference, not a prerequisite gate. If you can read a summation and a
gradient-descent update rule without panicking, you have enough to proceed anywhere in the
curriculum and backfill from 1.8 as needed.

As a concrete self-check: if the following three lines are readable rather than alarming, you are
fine anywhere in the curriculum — dot products, a weighted sum, and a parameter update.

- A similarity between two vectors written as a dot product.
- A loss written as an average over a dataset.
- An update rule of the form "new parameter = old parameter − learning rate × gradient".

You do not need to be able to derive backpropagation. Phase 2 explains it; no later phase asks
you to reproduce it.

## Tooling background

The reading needs nothing installed. The build-along work in Phases 5 onward and the capstones in
Phase 18 assume:

- **Python 3.10+** and comfort with virtual environments. Snippets are Python unless a platform
  demands otherwise.
- **Git and GitHub**, at the level of clone, branch, commit, pull request — also what the
  contribution path uses.
- **An API key** for at least one hosted model provider, or a local runtime if your policy forbids
  hosted inference.
- **A notebook or scratch project** you can run code in without asking anyone's permission.

None of these are needed for Phases 0–4. If your organisation restricts hosted model access, say
so early in your own planning: Phase 13 (small and self-hosted models) and Phase 14 (platform
selection) are the chapters that change for you.

## If you're still unsure

Start one phase earlier than you think you need. The cost of skimming a phase you already know is
an afternoon; the cost of starting three phases too late is dropping out in week two because
everything assumed something you never learned.

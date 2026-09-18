# NotebookLM Discover Brief — Chapter 12.1: Framework Landscape Recap & Selection Criteria

This is written for NotebookLM's **Discover** button (Sources panel → Discover), which takes a
topic description, searches the web itself, and returns up to 10 source recommendations to add
with one click. Don't paste pre-picked links — run each numbered topic prompt in §3 through
Discover separately, let it choose the sources, add whatever it finds relevant, then ask it (via
chat, once sources are added) to produce the research notes described in §4.

---

## 1. Project context

RegAI Training is a Docusaurus curriculum teaching AI and agentic AI to working professionals in
**Financial Services, Healthcare, and Telecom**. This chapter is **12.1**, the opening chapter of
**Phase 12 — Agentic AI Tooling, Frameworks & Protocols (Deep Dive)**. Readers arriving here have
completed Phase 8 (agent foundations), Phase 9 (a breadth-first survey of agent frameworks,
cloud-native platforms, and interoperability protocols), and Phase 11 (multi-agent systems,
including a chapter that compares the same four frameworks across five multi-agent-specific
dimensions). Chapter 12.1 should **recap** the Phase 9 landscape at current depth, **extend**
9.6's starting-point questions into production-grade selection criteria, and set up the reader
for the implementation-depth deep dives that follow it in 12.2 through 12.9 — not re-derive
material already on the site. See §2 for exactly what's already covered and must only be
referenced, not re-explained or re-sourced.

## 2. What's already covered on this site — steer Discover away from these

The chapter must **reference** these rather than duplicate them, so there's no need for
NotebookLM to find sources on these specific points — it should focus its search on what's
missing, not what this site has already written.

- **Chapter 9.1** already defines the framework / platform / protocol taxonomy this whole phase
  and the next one build on, and already states the reason this ecosystem needs frequent
  re-verification (the Assistants API shutdown, the Linux Foundation's Agentic AI Foundation).
- **Chapter 9.2** already covers, with direct quotes from each framework's own documentation:
  LangGraph (LangChain, MIT-licensed, explicit graph, LangSmith/LangSmith Deployment as the paid
  layer), CrewAI (CrewAI Inc., MIT-licensed, role-based crews, CrewAI AMP as the paid control
  plane), Microsoft Agent Framework (Microsoft, MIT-licensed, the AutoGen + Semantic Kernel
  merger, AutoGen's own maintenance-mode status), and OpenAI's Agents SDK (OpenAI, MIT-licensed,
  three primitives, successor to Swarm).
- **Chapter 9.3** already covers the three hyperscaler platforms — Amazon Bedrock AgentCore,
  Microsoft Foundry Agent Service, and Gemini Enterprise Agent Platform — what each renamed or
  replaced, and their GA/rebrand dates.
- **Chapter 9.4** already covers Model Context Protocol and Agent2Agent: origin, architecture,
  and their shared governance home at the Linux Foundation's Agentic AI Foundation.
- **Chapter 9.5** already covers the open-source-vs-managed and self-hosted-vs-proprietary axes,
  the open-core business model, and the cost/control/lock-in trade-offs that follow from each.
- **Chapter 9.6** already gives a four-question starting-point framework: existing cloud
  commitment, existing model commitment, whether the first project needs multi-agent
  coordination, and fit with an existing enterprise stack. Chapter 12.1 should build on these
  four questions, not restate them — Discover should focus on selection dimensions **beyond**
  this set (see §3).
- **Chapter 9.7** already consolidates every framework, platform, and protocol this ecosystem
  covers into one reference table.
- **Chapter 11.7** already did a deep, dimension-by-dimension comparison of these same four
  frameworks' actual, verified capabilities against five multi-agent-specific axes (topology,
  communication, role design, coordination/consensus, and shared-state/concurrency control),
  each claim checked against that framework's own live documentation as of September 2026. That
  is implementation-capability territory, not selection-criteria territory — 12.1 should point to
  it for "what can framework X actually do," not re-derive it.
- The site's glossary already defines LangGraph, CrewAI, Microsoft Agent Framework, OpenAI Agents
  SDK, AutoGen, Semantic Kernel, Model Context Protocol, Agent2Agent, vendor lock-in, and the
  open-core business model.

## 3. Topic prompts to run through Discover (one at a time)

Run each of these as a separate Discover search so the tool can pick sources per sub-topic
rather than one blended search diluting coverage of all five:

1. *"Enterprise selection criteria and published decision frameworks for choosing an AI agent
   orchestration framework — LangGraph, CrewAI, Microsoft Agent Framework, OpenAI Agents SDK —
   beyond basic feature comparisons: adoption case studies, migration experiences, and
   post-adoption regret or satisfaction reports."*
2. *"Production-readiness and maturity signals for open-source agent frameworks in 2026: release
   cadence, contributor and community health, enterprise support offerings, breaking changes, and
   documented production outages or incidents."*
3. *"Total cost of ownership of self-hosted vs. managed AI agent frameworks and platforms:
   engineering time to operate, observability and debugging tooling costs, and real vendor
   lock-in case studies from teams that migrated between frameworks or off a managed platform."*
4. *"Security, compliance, and governance considerations when selecting an agentic AI framework
   or platform for regulated industries: financial services model risk management requirements,
   healthcare PHI handling, telecom network assurance, and data residency constraints."*
5. *"Current state of LangGraph, CrewAI, Microsoft Agent Framework, OpenAI Agents SDK, Model
   Context Protocol, and Agent2Agent as of late 2026: any renames, major releases, independent
   benchmark studies, or ecosystem shifts since September 2026."*

## 4. What to ask NotebookLM to produce once sources are added

For the framework layer (LangGraph, CrewAI, Microsoft Agent Framework, OpenAI Agents SDK) and,
where relevant, the platform and protocol layers, ask for:

1. **Selection-criteria dimensions beyond 9.6's four questions** — framework/platform maturity,
   ecosystem breadth (integrations, plugin marketplaces), talent and hiring availability, total
   cost of ownership, and long-term roadmap signals — each grounded in a specific, dated source
   rather than general reputation.
2. **Concrete published case studies or head-to-head comparisons**, with direct quotes and any
   reported numbers (adoption figures, migration timelines, cost deltas) rather than paraphrases,
   attributed to a specific source.
3. **A late-2026 currency check** — is anything from Phase 9's September 2026 snapshot (names,
   licensing, governance, pricing) now outdated, renamed, or superseded? Flag anything changed,
   with sources.
4. **Regulated-industry selection considerations**, specific to Financial Services, Healthcare,
   and Telecom, distinct from general enterprise concerns — model risk management sign-off,
   PHI/data-residency handling, network-assurance constraints — each attributed to a source rather
   than speculated.
5. **One worked example**: a realistic decision walkthrough for a specific team profile (e.g., a
   healthcare payer building its first multi-agent claims-review pipeline, or a bank's platform
   team standardizing a framework across multiple product lines) choosing among the four
   frameworks using these richer criteria — distinct from 9.6's simpler four-question version,
   concrete enough to structure a Hands-On section around a documented, reproducible scoring
   exercise rather than a narrative alone.

Ask for the response organized by topic (selection criteria, case studies, currency check,
regulated-industry considerations, worked example), every claim dated and attributed to a
specific source, with anything unverifiable flagged plainly rather than smoothed over.

## 5. Output format

Structured research notes are fine — bullet points or prose, doesn't matter. This feeds a
separate drafting pass done afterward in this site's own house style, so NotebookLM doesn't need
to write finished chapter prose or match any particular voice.

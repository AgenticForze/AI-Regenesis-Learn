# Phase 12 Authoring Handover — Agentic AI Tooling, Frameworks & Protocols (Deep Dive)

A whole-phase kickoff, the way Phase 9 was scoped and written as one connected unit rather than
nine unrelated chapters. Read this once before opening a session for any single chapter in Phase
12; each chapter's own section below is what you paste into that chapter's dedicated session
(per `AUTHORING-WITH-CLAUDE.md`'s "one chapter per session" rule — this document plans all nine,
it does not replace writing them one at a time).

---

## 0. How to use this document

1. Read §1 once, for the phase as a whole.
2. Pick the next chapter off §3's suggested order.
3. Open a new Claude session. Paste that chapter's block from §4 as the kickoff prompt. It
   already contains the chapter's scope, its prerequisites, exactly what earlier chapters have
   covered so nothing gets re-derived, and what this chapter specifically has to add.
4. Follow `AUTHORING-WITH-CLAUDE.md`'s per-chapter workflow and definition-of-done checklist
   (§6 and §7 of that file) exactly as for any other chapter. Phase 12 uses the seven-section
   **concept-chapter** contract, not the lighter landscape template Phase 9 used — every chapter
   below gets the full seven sections.
5. Once a chapter ships, update this document's §2 table (status column) and Phase 12's own
   `index.md` (move the chapter from "planned" to shipped), so the next session's kickoff prompt
   stays accurate.

---

## 1. Phase context

Phase 9 was a breadth-first, deliberately shallow survey: name the frameworks, platforms, and
protocols that exist, describe each in one paragraph from its own documentation, and stop before
any working code. Its own closing chapter said so directly: Phase 12 is where "actual
implementation depth begins." That is this phase's whole reason to exist — not a second survey,
a first deep dive.

Two things happened between Phase 9 being written and now that change what Phase 12 has to do.
First, Phase 11 (Multi-Agent Systems) was written in the interim, and its own Chapter 11.7 did
real comparative work across these same four frameworks — LangGraph, CrewAI, Microsoft Agent
Framework, OpenAI's Agents SDK — verified against each framework's own live documentation as of
September 2026, across five multi-agent-specific dimensions (topology, communication, role
design, coordination/consensus, shared state). Phase 12's deep-dive chapters must build on that
work, not re-derive it: 11.7 already answers "what can framework X do," verified and cited: Phase
12 teaches "how do you actually write the code."

Second, this ecosystem kept moving. Phase 9.1 already flagged one concrete case: OpenAI's
Assistants API, the interface many existing integrations were built against, reached its full
shutdown on August 26, 2026, with the Responses API (paired with the Conversations API for
state) as its actual successor — not the separate Agents SDK. Chapter 12.5's own planned title,
"OpenAI Agents SDK / Assistants API — Deep Dive," is now stale for exactly this reason; see its
entry in §2. Every chapter in this phase needs its own fresh currency check before drafting,
the same caution Phase 9 opened with and Phase 11.7 practiced by dating its own claims.

## 2. Chapter-by-chapter map

Planned chapters, per Phase 12's own `index.md`, each mapped against what's already on the site
so nothing gets re-sourced, plus what specifically has to be new.

| # | Chapter | Status |
|---|---|---|
| 12.1 | Framework Landscape Recap & Selection Criteria | **Research brief already prepared** — see `chapter-12-1-notebooklm-brief.md` |
| 12.2 | LangChain & LangGraph — Deep Dive | Not started |
| 12.3 | CrewAI — Deep Dive | Not started |
| 12.4 | AutoGen & Semantic Kernel — Deep Dive | Not started — **retitle recommended**, see below |
| 12.5 | OpenAI Agents SDK / Assistants API — Deep Dive | Not started — **retitle required**, see below |
| 12.6 | Model Context Protocol (MCP) — Deep Dive & Architecture | Not started |
| 12.7 | Agent-to-Agent (A2A) Protocols & Interoperability Standards | Not started |
| 12.8 | The Wider Tool Ecosystem: Vector Stores, Orchestration, Observability | Not started |
| 12.9 | Framework Comparison Matrix | Not started — must be written last |

### 12.1 — Framework Landscape Recap & Selection Criteria

Already scoped in `chapter-12-1-notebooklm-brief.md` (NotebookLM Discover research brief,
delivered separately). Steers around all of 9.1–9.7 and 11.7; targets selection criteria beyond
9.6's four starting-point questions (maturity, TCO, regulated-industry fit, currency check).

### 12.2 — LangChain & LangGraph — Deep Dive

**Already covered, don't re-derive:** LangGraph's own conceptual vocabulary — node, edge,
conditional edge, cycle, checkpointing — was already built in Chapter 10.3 at the general
state-machine/graph level (David Harel's statecharts, the traffic-light example), not
LangGraph-specific but directly reusable. 11.2 and 11.7 already verified, from LangGraph's own
docs, that a bare `StateGraph` places no restriction on topology (a star, a pipeline, a cycle for
debate rounds are all the same primitive), that its subgraph feature nests a whole multi-agent
system inside one parent node, and that its supervisor pattern is a concrete hierarchical
instance of the general graph. 11.6 already covers LangGraph's own reducer mechanism for shared
state, quoted from source. 9.2/9.5 already name LangSmith and LangSmith Deployment (renamed from
LangGraph Platform, October 2025) as the commercial layer.

**Genuinely new:** Nothing on the site has introduced **LangChain** itself yet — chains, prompt
templates, output parsers, LCEL (LangChain Expression Language) — despite the chapter title
naming it first. This chapter needs to actually teach LangChain's own basics before LangGraph,
not assume them. Beyond that: real, runnable Python — an actual multi-node `StateGraph` with a
conditional edge and a checkpoint, not a description of one; a LangSmith trace walked through
step by step; and what deploying to LangSmith Deployment actually involves.

### 12.3 — CrewAI — Deep Dive

**Already covered, don't re-derive:** The role/goal/backstory definition template was already
quoted verbatim from CrewAI's own docs in 11.4 and reused in 11.7. `Process.sequential` and
`Process.hierarchical`, including the `manager_llm`/`manager_agent` requirement for the
hierarchical process, were checked fresh against CrewAI's own Process documentation in 11.7 and
quoted directly. CrewAI's Memory/MemoryScope feature is covered in 11.6. CrewAI AMP is named as
the paid control plane in 9.2 and 9.5.

**Genuinely new:** Actual code — instantiating `Agent`, `Task`, and `Crew` objects, wiring a
`Process` in code rather than describing it, running a crew end to end, and what CrewAI AMP's
console actually shows once a crew is deployed to it (verify current UI/feature set; 9.5's
description is high level).

### 12.4 — AutoGen & Semantic Kernel — Deep Dive

**Retitle recommended.** 9.2 already said this directly: "Chapter 12.4 was planned as an AutoGen
and Semantic Kernel deep-dive before the two merged into Microsoft Agent Framework; expect that
chapter to cover the merged framework directly rather than the two predecessors separately by
the time it is written." That time has come. Recommend retitling to **"Microsoft Agent
Framework — Deep Dive"** and covering the merged framework as the chapter's actual subject,
mentioning AutoGen and Semantic Kernel only as lineage/context, consistent with AutoGen's own
maintainer statement (quoted in 9.2) that it is in maintenance mode, not a currently recommended
starting point.

**Already covered, don't re-derive:** GroupChat speaker-selection methods were checked and quoted
in 11.5. The five named workflow-orchestration patterns — Sequential, Concurrent, Handoff, Group
Chat, Magentic — were checked fresh against Microsoft's own Agent Framework docs in 11.7 and
quoted directly, including that Handoff explicitly uses "a mesh topology" and Group Chat "a star
topology." Semantic Kernel's carried-over enterprise features (session-based state management,
type safety, middleware, telemetry) are named in 9.2 and referenced again in 9.6.

**Genuinely new:** Real code for the merged framework — building a multi-agent workflow using at
least two of the five named orchestration patterns, session-based state management in practice,
and what middleware/telemetry actually look like wired up, not just named.

### 12.5 — OpenAI Agents SDK / Assistants API — Deep Dive

**Retitle required, not just recommended.** The Assistants API is not a live product to teach:
9.1 already states its full shutdown was August 26, 2026, and that OpenAI's own migration
guidance names the Responses API (paired with the Conversations API for state) as the successor
— explicitly *not* a wholesale move to the Agents SDK. Teaching "Assistants API" as current
content would ship a chapter that is wrong on day one. Recommend retitling to **"OpenAI Agents
SDK, Responses API & Conversations API — Deep Dive"** and covering the actual current stack:
the Agents SDK for orchestration, the Responses API as the underlying model-call interface, and
the Conversations API for persisted state. If a reader needs to migrate an old Assistants API
integration, that migration path (not a live tutorial on the dead API) belongs here as a specific
subsection.

**Already covered, don't re-derive:** The three primitives — agents, handoffs, guardrails — plus
the separate sessions feature for persistent memory, are named in 9.2. Handoffs documentation was
checked fresh in 11.7 (agents that "transfer control to each other based on context"). The
Swarm lineage ("a production-ready upgrade of our previous experimentation for agents") is
quoted in 9.2.

**Genuinely new:** Real code for all three primitives, a runnable handoff between two agents, a
guardrail implementation (input and output validation), and how the Responses/Conversations
APIs actually work underneath the SDK — none of that exists on the site yet.

### 12.6 — Model Context Protocol (MCP) — Deep Dive & Architecture

**Already covered, don't re-derive:** 9.4 already covers MCP's origin (Anthropic, November
2024), its client-server architecture (an MCP host runs one client per server), what a server
exposes (tools, resources, prompts) over JSON-RPC, and its December 2025 donation to the Linux
Foundation's Agentic AI Foundation, all with direct quotes from MCP's own documentation.

**Genuinely new:** Everything at implementation depth — building an actual MCP server (tool and
resource definitions in code), the host/client side of a real integration, the specific transport
mechanisms (stdio vs. HTTP/SSE) and when each applies, authentication and security
considerations for an MCP server exposed beyond localhost, and testing an MCP server before
shipping it. Run a currency check first: verify the spec version and transport details against
MCP's current docs before drafting, since 9.4 was written to a September 2026 snapshot.

### 12.7 — Agent-to-Agent (A2A) Protocols & Interoperability Standards

**Already covered, don't re-derive:** 9.4 already covers A2A's origin (Google, April 2025), its
donation to the Linux Foundation and subsequent move into the same Agentic AI Foundation as MCP,
its Technical Steering Committee membership, and that official SDKs exist in six languages. 9.4
also already frames MCP and A2A as complementary layers (agent-to-tool vs. agent-to-agent) rather
than rivals.

**Genuinely new, and a research gap to flag explicitly:** This chapter's own title promises "the
wider interoperability landscape," but nothing on the site so far has looked at any
interoperability effort besides MCP and A2A. Before drafting, research whether other
interoperability standards have gained real traction (this needs a fresh, dated search — do not
assume any specific name without verifying it against current sources). At implementation depth,
this chapter needs A2A's actual message/task lifecycle, Agent Card discovery, its auth model,
and a worked example of two agents interoperating over A2A while each also uses MCP for its own
tools, the concrete version of 9.4's "complementary layers" claim.

### 12.8 — The Wider Tool Ecosystem: Vector Stores, Orchestration, Observability

**Already covered, don't re-derive:** Vector database comparison already got full deep-dive
treatment in Phase 6, Chapter 6.3 — this chapter should point back to it for anything about
choosing or comparing vector stores, not re-litigate RAG-specific ground. LangSmith/LangSmith
Deployment and CrewAI AMP are named (not explained in depth) as each framework's own commercial
observability/deployment layer in 9.2 and 9.5; Foundry Agent Service's telemetry is named in 9.3.

**Genuinely new, and the least-covered chapter in this phase:** Almost everything else this
chapter needs is un-researched on this site. Before drafting: a fresh, dated search for
agent-specific observability platforms beyond what's already named (do not assume any product
name without verifying it against current, dated sources — the house style's "verified facts
only" rule applies with extra force here, since this sub-field moves fast and is easy to get
stale or wrong); agent-specific orchestration/workflow tooling used alongside, not instead of,
the big four frameworks (for example, durable-execution engines when an agent workflow needs to
survive process restarts); and testing/evaluation tooling specific to agentic pipelines, distinct
from traditional software testing. Treat this chapter's research phase as closer in weight to
the Chapter 10.1 NotebookLM brief than to a chapter with lots of existing site material to lean
on.

### 12.9 — Framework Comparison Matrix

**Must be written last**, after 12.2 through 12.8 all exist — it plays exactly the role 9.7
played for Phase 9: "does not introduce anything new... collects every [item] named across
[earlier chapters] into one reference table." Writing it before its own source chapters exist
would mean summarizing content that doesn't exist yet. Once 12.2–12.8 are shipped, this chapter
consolidates every framework, protocol, and tool named across them into one table, the same way
9.7 closed out Phase 9.

## 3. Suggested writing order

1. **12.1** first — the recap and selection-criteria chapter every other chapter in the phase
   points back to. (Research already done; drafting can start immediately.)
2. **12.6** (MCP) next — foundational for 12.7's interoperability example, and the protocol layer
   is independent of which orchestration framework a reader picked.
3. **12.2, 12.3, 12.4, 12.5** — the four framework deep dives. These are largely independent of
   each other and could be split across parallel sessions, but each depends on 12.1 for framing
   and should cite 11.7 rather than re-deriving framework capabilities.
4. **12.7** (A2A) — benefits from 12.6 already existing, so its worked MCP+A2A interoperability
   example has a real MCP chapter to point back to instead of re-explaining MCP inline.
5. **12.8** (wider ecosystem) — benefits from 12.2–12.5 existing, so it can name each framework's
   own observability/deployment story (LangSmith, CrewAI AMP, etc.) without re-explaining the
   framework itself, and focus its own research budget on what's genuinely new.
6. **12.9** (comparison matrix) — last, by construction.

## 4. Per-chapter kickoff prompts

Paste the relevant block into a new Claude session. Each extends the generic kickoff prompt from
`AUTHORING-WITH-CLAUDE.md` §"Kickoff prompt" with this chapter's specific constraints from §2
above.

> You are writing one chapter of the RegAITraining curriculum, a Docusaurus knowledge base
> teaching AI and agentic AI to working professionals in Financial Services, Healthcare and
> Telecom.
>
> Read these first, and follow them exactly:
> - `AUTHORING-WITH-CLAUDE.md` — the authoring contract, style rules and definition of done
> - `docs/00-orientation/0-6-content-standard-explained.md` — why the seven sections exist
> - `docs/00-orientation/0-5-glossary-notation-conventions.md` — shared vocabulary and notation
> - `_templates/concept-chapter.mdx` — the file skeleton
> - `docs/12-agentic-frameworks-protocols-deep-dive/index.md`, plus the chapters listed as
>   prerequisites below
> - This handover's own entry for the chapter you're writing (§2 above), for exactly what's
>   already covered elsewhere and what this chapter specifically has to add
>
> Write chapter **12.N — [Title — see retitle note below if this is 12.4 or 12.5]** as
> `docs/12-agentic-frameworks-protocols-deep-dive/12-N-slug.mdx`.
>
> Constraints: seven sections in order; deep-dive must add working, runnable code and mechanism,
> not paraphrase what 9.x or 11.7 already established at survey depth; cite this chapter's
> "already covered" list and do not re-derive any of it; verified facts only, dated where they
> will age (this ecosystem moves fast — run a currency check against current sources before
> asserting anything from 9.x's September 2026 snapshot is still accurate); Python for code; no
> hype. Add any new recurring term to 0.5 and update the phase `index.md`. Then run
> `npm run build` and report the result against the definition-of-done checklist.
>
> Before you start, list what you plan to cover in each of the seven sections in one line each
> and wait for my go-ahead.

**Prerequisites to list per chapter**, from each chapter's own future front matter:

| Chapter | Prerequisites |
|---|---|
| 12.1 | 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 11.7 |
| 12.2 | 9.2, 10.3, 11.2, 11.6, 11.7, 12.1 |
| 12.3 | 9.2, 11.4, 11.6, 11.7, 12.1 |
| 12.4 | 9.2, 11.5, 11.7, 12.1 |
| 12.5 | 9.1, 9.2, 11.7, 12.1 |
| 12.6 | 9.4, 12.1 |
| 12.7 | 9.4, 12.1, 12.6 |
| 12.8 | 6.3, 9.2, 9.3, 12.1 |
| 12.9 | 12.2, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8 |

## 5. Definition of done

Use `AUTHORING-WITH-CLAUDE.md` §7 unchanged, per chapter. Add one Phase-12-specific check before
marking any chapter done: **every claim carried over from a Phase 9 or Chapter 11.7 citation has
been re-verified against current sources, not copied forward on the assumption it's still true.**
This phase's whole premise is that the ecosystem keeps moving faster than the curriculum; treating
an earlier chapter's dated claim as permanently valid would undercut that premise inside the very
phase built to correct for it.

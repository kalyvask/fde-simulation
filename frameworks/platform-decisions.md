# Platform Decisions: Entry Point, Capabilities, Model, Context

> Four decisions shape the quality of every Claude deployment before any prompt is written: where users meet the model, which platform capabilities it uses, which model runs each step, and what goes into its context. Make them explicitly, per agent, and write them into the build plan. Most "the model isn't good enough" complaints in the field trace back to one of these four, not to the model.

## Why it matters

Candidates usually jump from wedge to prompt. Customers then experience the result through an entry point nobody chose, with features nobody enabled, on a model picked by default, with context assembled by accident. Each of those is a decision an FDE should be able to defend in one sentence.

This framework sits between the [3-lens scaffold](3-lens-scaffold.md) (what to build) and the [orchestration topology](orchestration-topology.md) (how agents compose). It is application-layer work in the sense of [model-vs-application-layer](model-vs-application-layer.md): all four are in the FDE's control.

## The four decisions

### 1. Entry point: where does the work happen?

| Option | Fits when | Watch out for |
|---|---|---|
| Chat app for the end user (Claude.ai / Claude Enterprise) | Knowledge work done by a person who owns the output; low integration need | Output lives outside the system of record; hard to audit at volume |
| Coding agent (Claude Code) | The users are engineers or the work is code, config or data pipelines | Needs repo access and permission settings that match the customer's controls |
| API / Agent SDK inside the customer's system | High volume, a fixed workflow, outputs that must land in a system of record | You own the UX, the trace, and the failure handling |
| Embedded in an existing tool via MCP or a connector | Users already live in another tool and will not switch | The host tool's permission model becomes yours ([trust-surface-design](trust-surface-design.md), permission inheritance) |

Rule: the entry point is where the accountable human already works. An approval that lives in a separate chat window will be skipped.

### 2. Capability features: what does the platform do so you don't have to?

Go through the list and mark each **use / don't use / later**, with a reason:

- **Tool use and MCP**: deterministic actions and lookups the model should call, not imitate
- **Agent Skills**: packaged instructions and scripts loaded only when relevant, instead of one giant system prompt
- **Structured outputs**: when a downstream system parses the result
- **Citations / document grounding**: when every claim must trace to a source
- **Files and long documents**: when the source material is large and stable
- **Web search**: almost never inside a regulated workflow; useful in research tooling
- **Batch processing**: overnight or backlog work where latency does not matter and cost does
- **Prompt caching**: any large prefix (policy library, templates, style guide) reused across calls

Rule: before you build something, check whether a platform feature already does it. Before you enable a feature, check that it doesn't open a path around a deterministic gate.

### 3. Model: which tier runs each step?

Choose per agent, not per deployment.

| Agent shape ([catalog](agent-shapes-catalog.md)) | Default tier | Move up when |
|---|---|---|
| Extractor, Classifier, Router | Smallest tier that passes the eval at pass^k | Eval failures cluster on ambiguous inputs |
| Synthesizer / Drafter | Mid tier | The lead user's quality bar is not met after context fixes |
| Critic / LLM-as-judge | Same tier as the drafter or one above | The judge disagrees with the human grader more than the drafter does |
| Compliance critic | No model: deterministic code | Never; keep policy in code |

Rule: pick the smallest model that clears the eval, then prove it with the eval, not with a demo. Record the cost per outcome, not the cost per call ([system-design-round](system-design-round.md), unit economics).

### 4. Context: what does the model see, and in what order?

- **What goes in**: only what the step needs. The drafter gets structured, extracted facts, not the raw filing.
- **What stays out**: anything a deterministic gate exists to protect (MNPI, PHI that isn't needed, other customers' data).
- **Retrieval vs. stuffing**: stuff small, stable, always-needed material (and cache it); retrieve large or changing material.
- **Order and structure**: stable instructions and reference material first (cacheable), the case-specific input last.
- **Memory and state**: for long-horizon work, keep task state outside the conversation ([agent-harness](agent-harness.md)).

Rule: when quality is bad, fix context before you change the model.

## Applied: Calder and Helix

| Decision | Calder (FNOL triage) | Helix (earnings note drafter) |
|---|---|---|
| Entry point | API inside the claims workflow; summaries and routing land in Guidewire, where adjusters work | API pipeline for the draft; delivered where analysts write notes; MCP server so Claude Code and Desktop users can call the gates ([MCP exercise](../simulations/1-full-engagement/helix-finance/02_week2_solution/MCP_EXERCISE.md)) |
| Capabilities | Tool use for policy lookup; structured outputs for routing; prompt caching for state rules; no web search | Citations for every number; structured outputs for the KPI table; prompt caching for the note template; no web search |
| Model | Small tier for intake and classification; mid tier for the drafter; deterministic compliance critic | Small tier for KPI extraction; mid tier for drafting; judge at the drafter's tier or above; deterministic MNPI and compliance gates |
| Context | Extracted claim facts plus the relevant state's rules only; PHI excluded unless the step needs it | Extracted KPIs and consensus, not the raw transcript, in the drafter; watch-listed names never reach any context |

## How to use it in the interview or the build plan

Add a four-row table to the build plan, one column per agent. If you can't fill a cell with a choice and a reason, that is the next question for discovery. In the oral grill, "why that model for that step?" and "what is in the drafter's context?" are fair questions. This table is your answer.

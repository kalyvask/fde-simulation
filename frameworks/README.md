# Frameworks

> Nineteen portable frameworks in three tiers. The first tier is the field method; learn it first. The second adds production depth. The third is communication and interview craft.

## Field method: discovery to handoff

The core. Use these on every engagement, in this order.

| Framework | One-line definition | Deploy in... |
|---|---|---|
| [4-source convergence](4-source-convergence.md) | Triangulate Buyer / Brief / Industry / Operator to find the real wedge | Discovery |
| [3-lens scaffold](3-lens-scaffold.md) | Customer / Product / Technical columns; fill before designing tech. Customer column uses AI-capability-relationship segmentation, not demographics. | Solution Strategy |
| [Outcome Risk Matrix](outcome-risk-matrix.md) | Score wedges on Value × Risk-of-irreversible-failure | Solution Strategy |
| [Workflow decomposition](workflow-decomposition.md) | 5-step method for drawing agent boundaries from a manual process | Solution Strategy |
| [Agent shapes catalog](agent-shapes-catalog.md) | 7 standard agent shapes (Extractor / Classifier / Synthesizer / Critic / Compliance critic / Router / Auditor) | Solution Strategy |
| [Platform decisions](platform-decisions.md) | The four choices that set output quality before any prompt: entry point, capability features, model tier per agent, context | Solution Strategy + build plan + oral grill |
| [Model-vs-application-layer](model-vs-application-layer.md) | Tag every solution as model-layer change / application-layer change / both. Distinguishes research-team work from product-team work. | Solution Strategy + Architecture defense |
| [4-dimensional testing](4-dimensional-testing.md) | Static eval + Pass^k + Adversarial + Production observability | Risk & Validation |
| [Trust surface design](trust-surface-design.md) | The 5 decisions that make a working agent get *used*: attribution, transparency depth, publish gate (and where it renders), permission inheritance, stakes routing — plus the onboarding-style autonomy ladder and the post-launch refinement loop | Solution Strategy + Risk & Validation + handoff |

## Production depth: architecture, security, operations

Pull these in when the system grows past one agent, faces untrusted input, or goes live.

| Framework | One-line definition | Deploy in... |
|---|---|---|
| [Orchestration topology](orchestration-topology.md) | When to add a reasoning boundary vs. a tool (6-signal boundary test), the 6 orchestration patterns, MCP vs. A2A, the 6-field delegation contract, and the governance/observability layers | Solution Strategy + System-design round |
| [The agent harness](agent-harness.md) | The control plane around the model: unifies context/tools/permissions/observability and adds the long-horizon layer (state, checkpoints, recovery, outcome verification, earn-autonomy) | Long-horizon system design + architecture review |
| [Agent exploitation taxonomy](agent-exploitation-taxonomy.md) | Operate-time security: 8 attack classes (injection, jailbreak, tool abuse, exfiltration, DoS, unsafe autonomy) each with the deterministic gate that stops it | Robustness case + architecture review |
| [Production debugging](production-debugging.md) | Customer-support agent reference architecture + latency root-cause decomposition tree + worked log-triage drill | Live-debugging case + operate-time |
| [System design round](system-design-round.md) | Design-round method + AI-architecture depth (RAG failure modes, tool design + MCP, trajectory eval, cost levers + unit economics / cost-per-outcome) + 6-prompt drill set | System-design round |

## Interview and advisory craft

How you communicate the work and read the room. Useful on the job, essential in interview loops. Company calibration is dated; verify it.

| Framework | One-line definition | Deploy in... |
|---|---|---|
| [Consulting & strategy frameworks](consulting-frameworks.md) | 8 frameworks: Trusted Advisor formula, Delta Concept, Three Whys, Cost-of-Inaction, Quick Win Milestone, Shadow IT awareness, C.A.S.E. (FDE meta-structure), DASME (AI-PM meta-structure) | Discovery + Solution + interview meta-structure |
| [Ownership language guide](ownership-language-guide.md) | Action verb + first person + specific outcome + business consequence | All rounds — the differentiator |
| [Behavioral story types](behavioral-story-types.md) | 5 required story types with a 6-section template; tied to the Trusted Advisor formula | Behavioral round (and embedded in every other round) |
| [Essentials & Unforgivables](essentials-unforgivables.md) | The hiring-side lens: 4 traits they confirm (outcome-oriented, ambiguity comfort, grit, chaos tolerance) + 3 Unforgivables that reject you anyway | Post-mortem + oral grill + reverse practice |
| [Company calibration](company-calibration.md) | 4 employer archetypes + Tier 1/2/3 AI Product Sense landscape + how to calibrate comp from current data | Pre-interview tuning |

## How to deploy them

In a 60-min interview, deploy the field method in order:
- Discovery: 4-source convergence
- Solution strategy: 3-lens scaffold, Outcome Risk Matrix, workflow decomposition, agent shapes, then orchestration topology if the system needs more than one agent
- Build plan: platform decisions, tagged model-vs-application layer
- Risk and validation: 4-dimensional testing, agent exploitation taxonomy for any untrusted input
- Adoption: trust surface design

In a 5-hour take-home, deploy them across hours 1-2 (discovery + architecture) and reference them in your deck.

In a full engagement, deploy them across weeks 1-4 and refer back to them when scope creeps. Sim 0 (qualification) and sim 5 (adoption) bookend the engagement with the same frameworks.

## Tip

By the time of your interview, you should be able to draw each field-method framework's table on a whiteboard from memory in under 30 seconds. That's the bar.

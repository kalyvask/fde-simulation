# Simulation 5: Adoption After Handoff (~20-30 min per scenario)

> Weeks 6 to 12, after the field memo is signed. The prototype is live, the eval suite is green, and usage is quietly going the wrong way. This simulation covers the part most engagements lose: getting from "shipped" to "used every day by people who would fight to keep it".

## Why this exists

Simulation 1 ends at the week 4 handoff. Real value is proven, or lost, in the following two months: the lead user finds a workaround, the champion changes jobs, a skeptic finds one bad output, the buyer wants to expand before the first slice is stable, and renewal needs a number. None of these is an engineering problem, and an eval suite catches none of them.

`frameworks/trust-surface-design.md` covers designing for adoption before launch. This simulation covers running adoption after launch.

## What it tests

| Signal | Scenario |
|---|---|
| Reading usage data, not just eval data | 1. Quiet decay |
| Building a champion network that survives one person | 2. Champion leaves |
| Responding to a single visible failure without losing the deployment | 3. Skeptic finds a bad output |
| Sequencing expansion behind evidence | 4. Expand-everywhere pressure |
| Proving value against the original baseline | 5. The renewal review |

## Files

| File | Purpose |
|---|---|
| `playbook.md` | The adoption metric stack, the 30/60/90 plan, the five scenarios with Claude prompts for both cases, and the grading rubric |

## How to run it

1. Finish Simulation 1 for the case first, or at least read the case's `00_brief.md` and `04_week4_handoff/field_memo.md`.
2. Read the "Adoption metric stack" and "30/60/90 plan" sections of `playbook.md` (~10 min).
3. Pick one scenario. Paste its prompt into Claude, or in Claude Code run `/fde-adoption <case> <scenario number>`.
4. Run it live for 20-30 minutes. End with a specific commitment: what you will do, by when, and who else needs to know.
5. Ask Claude to drop character and grade you on the rubric at the bottom of `playbook.md`.

One scenario per sitting. Scenario 5 works best last, because it reuses decisions from the others.

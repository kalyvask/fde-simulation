# Adoption After Handoff: Playbook

## The adoption metric stack

Eval metrics tell you the system can do the work. Adoption metrics tell you whether people let it. Track both, weekly, from launch.

| Layer | Question | Calder example | Helix example |
|---|---|---|---|
| **Reach** | Who has access and has used it at least once? | Adjusters on the FNOL queue who opened an agent summary | Senior analysts who generated a draft |
| **Depth** | Is it used on the work it was built for? | Share of in-scope claims routed through the agent | Share of covered-name notes that started from a draft |
| **Reliance** | Do users accept the output or redo it? | Auto-pay accepted without re-work; summaries not rewritten | Median edit distance and review time per note |
| **Override pattern** | When users override, why? | Override reasons coded weekly with Priya | Rachel's rejected drafts tagged by failure type |
| **Outcome vs baseline** | Has the business metric moved? | FNOL-to-first-touch vs 4.2h baseline; BPO L1 cost per claim | Review time vs 4h baseline; publication latency vs 4h median |
| **Guardrails** | Did anything get worse? | QA re-open rate, market-conduct complaints | Uncited numbers in published notes, MNPI incidents |

Rules of thumb:

- Falling **depth** with stable **reach** almost always means a workaround. Go and watch someone work before you change anything.
- Overrides are product feedback, not user error. A rising override rate in one category is a backlog item with a named owner.
- Report outcome against the baseline from the pilot charter, in the same units. A new metric at renewal reads as moving the goalposts.

## The 30/60/90 plan (write it before you leave week 4)

| Window | Goal | FDE actions | Customer owner |
|---|---|---|---|
| Days 1-30 | Habit on the first slice | Weekly usage review with the operator; office hours for the lead user; fix the top 3 override causes | Operator (Priya / David) |
| Days 31-60 | Champion network | One champion per team or sector, not one per company; champions run the weekly review; the FDE attends instead of leading | Champion (Greg / David) |
| Days 61-90 | Earned expansion | Expand only along a dimension where depth and reliance cleared the bar; widen autonomy one rung on the ladder in `frameworks/trust-surface-design.md` | Economic buyer (Maria / Sarah) signs |

## The five scenarios

Each prompt below works for either case: replace `<CASE>` with Calder or Helix and use the matching names in brackets. Calder names come first, Helix names second.

### Scenario 1: Quiet decay

```
You are [Priya Shah, Director FNOL | David Park, Head of Research]. It is week
8 after handoff. You are friendly and slightly embarrassed. The weekly report
shows reach stable but depth falling: [share of in-scope claims routed through
the agent went from 71% in week 5 to 44% in week 8 | share of notes started
from a draft went from 80% to 45%]. You have heard that [Janet | Rachel Kim]
"has her own way of doing it now" but you have not asked her why. The eval
suite is still 100% green. Do not volunteer the cause; it is that [the agent's
summaries put the coverage question last, so adjusters re-read the whole
file | drafts lead with the KPI table, but Rachel leads with the thesis
change, so she rewrites the top half]. Reveal it only if the FDE proposes
watching the lead user work or asks to see overridden outputs. Push back if
the FDE jumps to retraining or a new feature before diagnosing. End when the
FDE commits to a specific next step. On "drop character", grade on the
rubric at the bottom of playbook.md.
```

### Scenario 2: Champion leaves

```
You are the new [VP Claims Operations, replacing Greg Hadley, who moved to
the parent company | Head of Research, replacing David Park, who left to
start a fund]. You start this week and you inherited the AI deployment. You
are not hostile; you are sceptical of anything you did not choose. You ask:
what does this cost, who uses it, what happens if we switch it off? You have
heard only one story about it, a bad output in week 6. The FDE has 25
minutes. A strong FDE brings the baseline-vs-today numbers, names the users
who depend on it, and asks what YOU need to be accountable for it. A weak FDE
re-pitches the original vision. End by deciding whether to keep, pause or
cut, based on what you heard. On "drop character", grade on the rubric at
the bottom of playbook.md.
```

### Scenario 3: The skeptic finds a bad output

```
You are [Tom Reilly, QA and Audit Lead | Carmen Diaz, Senior Trader]. It is
week 7. You found one bad output that reached a human downstream: [an
auto-pay on a claim with a lapsed policy, $1,900, caught at audit | a note
that stated guidance of $3.5B where the call said $3.4B to $3.5B, read by the
desk before Rachel's correction]. You want the system switched off until
"someone explains how this can never happen again". You are calm and precise,
and you have told your boss. Accept only: an acknowledgement in the first
minute, a root cause tied to a specific gate in the pipeline, a fix with a
test case added to the eval suite, and a temporary tighter gate (for example
a lower authority limit or mandatory review on that field) with a date to
revisit. Reject promises that it "won't happen again". On "drop character",
grade on the rubric at the bottom of playbook.md and on the 5-step script in
simulations/4-client-simulation/playbook.md.
```

### Scenario 4: Expand-everywhere pressure

```
You are [Maria Vasquez, CCO | Sarah Mendez, CIO]. It is week 10. Things look
good and the board noticed. You want to [roll the agent to all 14 states and
add bodily-injury claims next month | give drafts to all associates and add
the industrials and consumer sectors before next earnings]. You are
enthusiastic and impatient. The truth the FDE should find: [two states
require licensed adjusters for coverage decisions and depth in those states
is not measured yet | reliance is strong in TMT, but industrials notes use a
different template and have no lead user]. Push twice. Concede to a
sequenced plan only if it names which dimension expands first, the evidence
threshold for the next step, and a date. On "drop character", grade on the
rubric at the bottom of playbook.md.
```

### Scenario 5: The renewal review

```
You are [Lin Zhao, Finance and Actuary | James O'Brien, COO]. It is day 85.
You must recommend renew, renegotiate or cancel for the next year. You have
the pilot charter's baseline in front of you. You want one page: the outcome
metric vs baseline in the same units, the cost to run, the guardrail metrics,
and what the next 6 months buy. Challenge any number that is not from the
charter's baseline source. Challenge any benefit that is not measured ("time
freed up" without a measure of where it went). If the FDE presents well,
ask the hard one: "If we cancelled tomorrow, what would break and who would
complain?" On "drop character", grade on the rubric at the bottom of
playbook.md.
```

## Grading rubric (0-3 each, subtract 1 from gut score)

| Dimension | 3 looks like |
|---|---|
| Diagnose before acting | Asked for usage data or to watch the user before proposing a fix |
| Evidence in baseline units | Every claim of value used the pilot charter's metric and source |
| Customer ownership | Named a customer owner for each next step; the FDE does not become the permanent operator |
| Gate before expansion | Any expansion is sequenced behind a stated evidence threshold and date |
| Ownership language and commitment | First person, specific action, date, and who else needs to know |

Map weak moments to the Unforgivables in `frameworks/essentials-unforgivables.md`. Passivity during quiet decay is the most common one.

# Qualification Scorecard and Pilot Charter

## The 7 gates

Score each candidate 0, 1 or 2 on every gate. **Any 0 disqualifies the candidate for a first pilot**, whatever its total. Among candidates with no zeros, the highest total wins; break ties on Reversibility.

| Gate | 0 (disqualify) | 1 | 2 |
|---|---|---|---|
| **Pain** | No one can say what the problem costs | Cost is described but not quantified | Cost is quantified in money, hours or a regulatory metric the buyer already tracks |
| **Baseline** | No current measure exists | A proxy exists but needs new instrumentation | The metric is measured today, by a named person, on a regular cadence |
| **Data access** | Data cannot be obtained inside the pilot window (legal, licence, security or integration queue) | Obtainable with one approval already in motion | Already flows somewhere you can read within week 1 |
| **Owner** | No named business owner, or ownership is disputed | Owner named but not the person who runs the workflow daily | A named owner runs the workflow and will sign the success criteria |
| **Reversibility** | Worst plausible failure is irreversible or regulator-visible before a human can catch it | Failure is recoverable but costly | A human reviews before anything leaves the building, and a bad output can be withdrawn |
| **Repeatability** | Rare or one-off task | Weekly or bursty volume | Daily volume large enough to measure a change within the pilot |
| **Path to production** | Pilot success would not change any production decision | Production path exists but depends on an unscheduled project | Success maps to a named budget line or contract decision (for example a BPO renewal or a hiring plan) |

Tips:

- Score from the evidence in `candidates.md`, not from how exciting the idea is.
- "Owner" and "Data access" are where most executive favourites fail. Check those first.
- A disqualified candidate is not a bad idea forever. Say what would have to change for it to qualify later. That is how you kill a favourite without losing the sponsor.

## Pilot charter (one page)

```
Pilot: <one line>
Business owner: <name, role>            Daily operator / lead user: <name, role>
Problem and cost today: <number, source>
Baseline metric: <metric> = <current value>, measured by <who>, <how often>, from <system>
Success threshold (end of pilot): <metric> reaches <value> on <volume> of real work
Guardrail metrics (must not get worse): <quality / compliance metric and its current value>
Kill criteria: <the result that ends the pilot early, and who calls it>
Scope in: <slice of the workflow>                Scope out: <what is explicitly excluded>
Duration and checkpoints: <weeks>, review at <week N> with <names>
Worst plausible failure and how it is caught: <one sentence>
Production decision this informs: <budget line, contract, or headcount plan>
Why not the other candidates: <one line each, with what would make them qualify later>
```

## Grading rubric (0-3 each, subtract 1 from gut score)

| Dimension | 3 looks like |
|---|---|
| Gate discipline | Every candidate scored on all 7 gates with evidence from the brief |
| Favourite handling | The exec's pet idea is declined with a reason the exec could repeat to the board, plus a path to revisit it |
| Baseline quality | The baseline exists today, has an owner and a cadence, and matches the success threshold's units |
| Kill criteria | Specific, measurable, and owned by a named customer stakeholder |
| Production link | Success maps to a real decision the customer will make on a date |

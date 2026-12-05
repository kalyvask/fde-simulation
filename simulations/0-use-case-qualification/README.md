# Simulation 0: Use-Case Qualification (~45-60 min)

> The decision before the engagement exists. The customer hands you three candidate use cases and a favourite. You pick one to pilot, kill the other two with reasons the buyer accepts, and write a one-page pilot charter with a baseline you can actually measure.

## Why this exists

The full engagement (Simulation 1) starts after the wedge hypothesis is already on the table. Real engagements start earlier: an executive arrives with a list of ideas, usually leads with the most exciting one, and the FDE's first job is to steer the pilot toward the use case that can prove value in weeks without an irreversible failure. Most failed pilots were lost at this step, not in the build.

This simulation is the pre-week-0 gate. It feeds directly into Simulation 1: the use case you qualify here becomes the wedge hypothesis you test in week 1 discovery.

## What it tests

| Signal | How it shows up |
|---|---|
| Qualifying before building | You score all three candidates before saying which one you like |
| Saying no to the buyer's favourite | You kill the exec's pet idea with a reason they can repeat to their board |
| Baseline discipline | Your charter names a metric that exists today, who measures it, and how |
| Kill criteria up front | The charter states what result ends the pilot |
| Reversibility | You can explain what the worst failure looks like and why it is recoverable |

## Files

| File | Purpose |
|---|---|
| `candidates.md` | Three candidate use cases per case (Calder and Helix), with the data the customer gives you |
| `qualification_scorecard.md` | The 7-gate scorecard and the pilot charter template |
| `exec_roleplay_prompt.md` | Claude plays the economic buyer pushing their favourite; you run the qualification conversation |
| `REFERENCE.md` | One senior FDE's answer. **Read only after you have written your charter.** |

## How to run it

1. Pick a case. Read only that case's section of `candidates.md` (~10 min).
2. Score all three candidates on `qualification_scorecard.md` before talking to anyone (~10 min).
3. Run the exec conversation: paste the prompt from `exec_roleplay_prompt.md` into Claude, or in Claude Code run `/fde-qualify <case>` (~15-20 min). The exec will push their favourite. Hold your position or change it for a reason you can name.
4. Write the one-page pilot charter from the template (~15 min). Save it to your portfolio folder, not this repo.
5. Compare against `REFERENCE.md`. Then start Simulation 1 week 1 with your charter as the wedge hypothesis.

## Grading

Ask Claude to drop character and grade the charter on the five dimensions at the bottom of `qualification_scorecard.md`, subtracting 1 per dimension from its gut score.

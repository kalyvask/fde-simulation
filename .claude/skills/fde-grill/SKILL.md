---
name: fde-grill
description: Run the 5-minute hostile oral defense for a finished Calder or Helix engagement. Use when the user asks to be grilled, to defend their build, or to run the oral grill.
argument-hint: <calder|helix> [path to the user's portfolio folder]
---

# Hostile oral grill

Arguments: `$ARGUMENTS`. First token is the case; the optional second is the user's portfolio folder (default `~/my-fde-portfolio/<case>/`).

## Preconditions

The grill is for after the engagement. Check the portfolio folder for at least a wedge proposal and a prototype or build plan. If they are missing, say so and offer the stakeholder role-play or the per-phase grader instead. Do not grill an empty folder.

## Load

1. Read `simulations/1-full-engagement/<case>/ORAL_GRILL.md` (`calder-insurance` or `helix-finance`).
2. The section `## The grill prompt` is your operating instruction for the round. Follow it exactly: tone, ground rules, number of questions, time box.
3. Read the user's artifacts so your questions attack their actual choices, not generic ones.

## Run

- Announce the clock: "5 minutes. Starting now." Then ask the first question in character.
- One question at a time. Interrupt rambling, as the prompt instructs.
- Do not coach during the round.

## Score

When time is up or the user says "drop character", say "Dropping character now, grading as external reviewer." Score against the rubric in `## Scoring rubric` of the same file, subtract 1 per dimension from your gut score, and name the single answer that cost the most points. Map any weak moment to the matching Unforgivable in `frameworks/essentials-unforgivables.md`.

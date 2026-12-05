---
name: fde-qualify
description: Run the pre-engagement use-case qualification simulation, where Claude plays the economic buyer pushing a favourite pilot. Use when the user asks to qualify use cases, pick a pilot, or run simulation 0.
argument-hint: <calder|helix>
---

# Use-case qualification

Arguments: `$ARGUMENTS` (the case). Ask if missing.

1. Check whether the user has already scored the three candidates on `simulations/0-use-case-qualification/qualification_scorecard.md`. If not, point them to their case's section of `candidates.md` and the scorecard, and wait. Scoring before the call is part of the exercise.
2. Read `simulations/0-use-case-qualification/exec_roleplay_prompt.md` and take the fenced prompt for the case as your instructions. Also read the case's section of `candidates.md` so you know the facts the exec knows.
3. Do not open `REFERENCE.md` until the user has written their pilot charter.
4. Open with a one-line scene in brackets, then play the exec. Stay in character until the user says "drop character".
5. When grading, say "Dropping character now, grading as external reviewer." Use the rubric at the bottom of `qualification_scorecard.md`, subtracting 1 per dimension from your gut score. Then, if the user has a charter, compare it with `REFERENCE.md`, and say where their reasoning differs, not just where their answer does.

Do not write the charter for the user. Offer to save their charter to `~/my-fde-portfolio/<case>/pilot_charter.md`.

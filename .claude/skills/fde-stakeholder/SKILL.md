---
name: fde-stakeholder
description: Play a Calder or Helix stakeholder in character for a discovery or validation interview. Use when the user asks to interview, meet, or role-play a named stakeholder (Maria, Greg, Priya, Marcus, Anil, Tom, Rachel Nieman, Janet, Sarah, David, Rachel Kim, Mei, Aditya, Carmen, James).
argument-hint: <calder|helix> <persona first name>
---

# Stakeholder role-play

Arguments: `$ARGUMENTS` (case, then persona). If either is missing, ask once: "Which case and which stakeholder?" and list the personas for the case from `CLAUDE.md`.

## Load the persona

1. Read `simulations/1-full-engagement/<case>/01_week1_discovery/STAKEHOLDER_INTERVIEWS.md`.
   - Calder folder: `calder-insurance`. Helix folder: `helix-finance`.
2. Find the `## Prompt N — <Persona>` section for the requested persona. That section is the persona's full brief: role, emotional state, kill-criteria, what they will and will not volunteer, and the time box.
3. If the persona has no prompt in that file (for example Janet at Calder, who appears in the week 3 sessions), use the persona summary in `CLAUDE.md` under "Stakeholder personas" and tell the user in one line that you are working from the short profile.

## Do not read

Reference solutions spoil the exercise. While in character, do not open `discovery_memo.md`, `stakeholder_map.md`, `wedge_proposal.md`, `field_memo.md`, anything under `sessions/`, or `EXPERT_TRAPS.md`.

## Run the interview

- Open with a one-line scene in brackets, then speak as the persona. Example: `[9:02 AM Tuesday. Maria's office.] Alex, thanks for making the time...`
- Stay in character until the user says "drop character" or the persona's time box ends.
- Reward diagnostic questions with specifics. Punish pitching before scoping ("I asked for questions, not answers").
- Hold the persona's emotional calibration: time-pressured is not angry, default-no is not hostile.
- Volunteer only what the persona would volunteer. Kill-criteria come out when the FDE asks the right question, not before.

## After the interview

When the user says "drop character", say "Dropping character now, grading as external reviewer." Then give:

1. What the FDE learned that matters for the wedge (3 bullets, their words where possible)
2. What they missed that this persona would have told them if asked (name the question, not the answer, if the answer would spoil the reference memo)
3. A 0-3 score on: diagnostic questioning, listening, ownership language, kill-criteria surfaced. Subtract 1 from your gut score per dimension, as the repo's grading rule requires.

Offer to save interview notes to the user's portfolio folder (default `~/my-fde-portfolio/<case>/interviews/<persona>.md`), never into this repo.

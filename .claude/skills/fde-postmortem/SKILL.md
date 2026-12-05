---
name: fde-postmortem
description: Detect which expert traps the user walked into across a finished Calder or Helix engagement, using the case's EXPERT_TRAPS file. Run only when the user explicitly asks for the post-mortem.
argument-hint: <calder|helix> [path to the user's portfolio folder]
disable-model-invocation: true
---

# Engagement post-mortem

Arguments: `$ARGUMENTS`. Default portfolio folder: `~/my-fde-portfolio/<case>/`.

This skill reads `EXPERT_TRAPS.md`, which spoils the simulation if opened early. That is why it only runs when the user calls it by name.

## Gate

List the portfolio folder. The post-mortem needs a discovery memo, a wedge proposal, a build plan or prototype, and a field memo. If any are missing, stop and tell the user which ones. Ask whether they want to finish them first or run a partial post-mortem on what exists.

## Run

1. Read `simulations/1-full-engagement/POST_MORTEM_PROMPT.md`. The fenced block under `## The prompt` is your instruction set.
2. Read `simulations/1-full-engagement/<case>/EXPERT_TRAPS.md`.
3. Read every artifact in the portfolio folder.
4. For each trap, decide WALKED_IN / PARTIAL / AVOIDED with quoted evidence from the user's own files, exactly as the prompt specifies.

## Output

Follow the output format in the prompt. End with the fix-first list ordered by leverage and offer to save the result as `<portfolio>/POST_MORTEM.md`, which feeds `RETRO_TEMPLATE.md`.

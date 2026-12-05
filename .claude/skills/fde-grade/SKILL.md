---
name: fde-grade
description: Grade one of the user's engagement artifacts (discovery memo, wedge proposal, prototype + evals, field memo) against the repo rubric. Use when the user asks to grade, score, or review a phase artifact.
argument-hint: <phase1|phase2|phase3|phase4> <path to artifact> [calder|helix]
---

# Per-phase grader

Arguments: `$ARGUMENTS`. Phase map: phase1 discovery memo, phase2 wedge proposal, phase3 prototype + eval suite, phase4 field memo. If the case is not given, infer it from the artifact path or ask.

## Path A: the scoring CLI (preferred when an API key is set)

If `ANTHROPIC_API_KEY` is set in the environment, run from the repo root:

```bash
python -m scoring.grade <phase> <path> --case <case> --json-output <portfolio>/grades/<phase>.json
```

Install `scoring/requirements.txt` first if the import fails. Read the Markdown report it prints and summarize the two lowest dimensions with the fix for each.

## Path B: in-session grading (no API key)

1. Read `simulations/1-full-engagement/GRADE_YOUR_WORK.md` and use the grader prompt for the phase.
2. Read the user's artifact.
3. Read the reference for comparison only after reading the user's draft. Do not quote the reference back at length; name what is missing.
4. Score 0-3 on each of the 5 dimensions. Apply the self-grading discipline rule in that file: subtract 1 per dimension from your gut score.

## Output

A table of the 5 dimensions with score and one-line evidence each, the total, and a fix-first list of at most 3 items ordered by leverage. Do not rewrite the artifact for the user. The repo's rule is that the user drafts and Claude grades.

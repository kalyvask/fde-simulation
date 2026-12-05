"""Claude Code PostToolUse hook: re-run a prototype's tests and eval after Claude edits it.

Opt-in. Enable it by copying the "hooks" block from tools/hooks/settings.example.json
into .claude/settings.local.json (personal) or .claude/settings.json (team).

Reads the hook payload on stdin. If the edited file is inside a case prototype,
runs pytest and scripts/run_eval.py there in mock mode. On failure it exits with
code 2, which Claude Code feeds back to Claude so it fixes the regression before
moving on. Edits anywhere else are ignored.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

PROTOTYPES = [
    "simulations/1-full-engagement/calder-insurance/02_week2_solution/prototype",
    "simulations/1-full-engagement/helix-finance/02_week2_solution/prototype",
]


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    file_path = (payload.get("tool_input") or {}).get("file_path") or ""
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or ".").resolve()
    edited = (root / file_path).resolve() if not os.path.isabs(file_path) else Path(file_path).resolve()

    for rel in PROTOTYPES:
        proto = (root / rel).resolve()
        if proto in edited.parents:
            env = {**os.environ, "ANTHROPIC_API_KEY": ""}  # mock mode: fast, free, deterministic
            for cmd in ([sys.executable, "-m", "pytest", "-q"], [sys.executable, "scripts/run_eval.py"]):
                run = subprocess.run(cmd, cwd=proto, env=env, capture_output=True, text=True, timeout=300)
                if run.returncode != 0:
                    tail = (run.stdout + run.stderr).strip().splitlines()[-25:]
                    print(f"{' '.join(cmd[1:])} failed in {rel}:\n" + "\n".join(tail), file=sys.stderr)
                    return 2
            print(f"Tests and eval passed for {rel}")
            return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())

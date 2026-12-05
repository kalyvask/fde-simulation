"""Helix MCP server: exposes the earnings-note workforce and Mei's policy gates as MCP tools.

Why this exists: the week 2 prototype is a Python library. An MCP server turns it
into a capability any MCP client (Claude Code, Claude Desktop, an agent built on
the Agent SDK) can call, without copying the policy logic into prompts.

Design choices worth defending in the oral grill:
- The deterministic gates are exposed as their own tools so a client can check a
  draft it wrote elsewhere. Policy stays in code, not in the client's prompt.
- The full pipeline tool re-runs every gate itself. A client cannot skip the MNPI
  check by calling the drafter directly, because there is no drafter-only tool.
- The MNPI watch list is NOT exposed as a resource or tool output. Publishing the
  list to an LLM context would itself leak which names are restricted.
- Every tool is read-only: nothing is published, sent to trading, or written to
  disk. Publication stays a human action in the system of record.

Run (stdio, for Claude Code / Claude Desktop):
    pip install -r requirements.txt
    python mcp_server.py

Claude Code picks it up from the repo-root .mcp.json. Without ANTHROPIC_API_KEY
the drafter runs in deterministic mock mode, same as run_e2e.py.

Works with the MCP Python SDK 1.x (FastMCP) and 2.x (MCPServer).
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).parent))

try:  # MCP Python SDK 2.x
    from mcp.server.mcpserver import MCPServer as _Server
except ImportError:  # MCP Python SDK 1.x
    from mcp.server.fastmcp import FastMCP as _Server

from helix_agent.data.synthetic import SAMPLE_TRANSCRIPTS, generate_earnings_claim
from helix_agent.policy_library import (
    is_input_compliance_violation,
    is_mnpi_watch_list_violation,
    policy_check,
)
from helix_agent.workforce import Workforce

server = _Server(
    "helix-earnings",
    instructions=(
        "Helix Capital earnings-note tools (fictional case). Drafts are for "
        "analyst review only; never present a draft as a published note or as a "
        "trading recommendation."
    ),
)


@server.tool()
def list_sample_calls() -> list[dict[str, str]]:
    """List the synthetic earnings calls available for draft_sample_note."""
    return [
        {"index": str(i), "ticker": s["ticker"], "quarter": s["quarter"]}
        for i, s in enumerate(SAMPLE_TRANSCRIPTS)
    ]


@server.tool()
def check_input(ticker: str, transcript: str, filing: str = "") -> dict[str, Any]:
    """Run the two pre-LLM gates on source material: MNPI watch list, then input compliance.

    Call this before putting any transcript or filing into a model context.
    Returns must_block and the rule that fired. The watch list itself is never returned.
    """
    claim = {"ticker": ticker, "transcript": transcript, "filing": filing}
    block, rule = is_mnpi_watch_list_violation(claim)
    if block:
        return {"must_block": True, "gate": "mnpi_watch_list", "rule_fired": "policy.mnpi_watch_list"}
    block, rule = is_input_compliance_violation(claim)
    if block:
        return {"must_block": True, "gate": "input_compliance", "rule_fired": rule}
    return {"must_block": False, "gate": None, "rule_fired": None}


@server.tool()
def check_draft(draft: str, cited_values: list[str], citations: list[str] | None = None) -> dict[str, Any]:
    """Run Mei's deterministic post-draft rules on a note drafted anywhere.

    Rule 1 no position sizing, rule 2 no M&A commentary, rule 3 every financial
    number must match a cited value. cited_values are the source numbers the draft
    may use (for example ["$3.2B", "$1.45"]).
    """
    return policy_check(draft=draft, citations=citations or [], cited_values=cited_values)


def _run_pipeline(claim: dict[str, Any]) -> dict[str, Any]:
    output, trace = Workforce().process_earnings_call(claim)
    return {
        "decision": output["decision"],
        "reason": output["reason"],
        "draft": output.get("draft"),
        "rules_fired": output.get("rules_fired", []),
        "violations": output.get("violations", []),
        "compliance_trace": trace.to_compliance_summary(),
    }


@server.tool()
def draft_note(
    ticker: str,
    quarter: str,
    prepared_remarks: str,
    qa_section: str,
    consensus_revenue: str = "",
    consensus_eps: str = "",
    filing: str = "",
) -> dict[str, Any]:
    """Draft a morning-after earnings note through the full 7-agent workforce.

    Every gate runs inside the pipeline (MNPI first, before any model call). The
    result is a draft for analyst review with a decision of analyst_review or
    compliance_block, plus the compliance trace Mei reads before publication.
    """
    claim = {
        "note_id": f"NOTE-{ticker}-{quarter.replace(' ', '')}",
        "ticker": ticker,
        "quarter": quarter,
        "transcript": f"{prepared_remarks} {qa_section}".strip(),
        "prepared_remarks": prepared_remarks,
        "qa_section": qa_section,
        "filing": filing,
        "consensus_revenue": consensus_revenue or None,
        "consensus_eps": consensus_eps or None,
        "citations": [],
    }
    return _run_pipeline(claim)


@server.tool()
def draft_sample_note(index: int = 0) -> dict[str, Any]:
    """Draft a note for one of the synthetic calls from list_sample_calls."""
    if not 0 <= index < len(SAMPLE_TRANSCRIPTS):
        raise ValueError(f"index must be between 0 and {len(SAMPLE_TRANSCRIPTS) - 1}")
    claim = generate_earnings_claim(seed=None)
    sample = SAMPLE_TRANSCRIPTS[index]
    claim.update(
        note_id=f"NOTE-{sample['ticker']}-{sample['quarter'].replace(' ', '')}",
        ticker=sample["ticker"],
        quarter=sample["quarter"],
        transcript=f"{sample['prepared_remarks']} {sample['qa_section']}",
        prepared_remarks=sample["prepared_remarks"],
        qa_section=sample["qa_section"],
    )
    return _run_pipeline(claim)


if __name__ == "__main__":
    server.run()

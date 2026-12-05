"""Tests for the Helix MCP server tools (called as plain functions, mock mode)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

os.environ.setdefault("ANTHROPIC_API_KEY", "")
sys.path.insert(0, str(Path(__file__).parent.parent))

pytest.importorskip("mcp")

import mcp_server  # noqa: E402
from helix_agent.policy_library import WATCH_LIST  # noqa: E402


def test_check_input_blocks_mnpi_without_leaking_watch_list():
    pattern = sorted(WATCH_LIST)[0]
    result = mcp_server.check_input(ticker=pattern, transcript="Quarter results.")
    assert result["must_block"] is True
    assert result["gate"] == "mnpi_watch_list"
    assert pattern not in str(result)


def test_check_input_blocks_position_sizing():
    result = mcp_server.check_input(ticker="SAMPLE_TMT", transcript="We recommend a long position at 3% of book.")
    assert result["must_block"] is True
    assert result["gate"] == "input_compliance"


def test_check_input_clean_passes():
    result = mcp_server.check_input(ticker="SAMPLE_TMT", transcript="Revenue of $3.2B.")
    assert result["must_block"] is False


def test_check_draft_flags_uncited_number():
    result = mcp_server.check_draft(draft="Revenue was $9.9B.", cited_values=["$3.2B"])
    assert result["must_block"] is True
    assert "uncited_numbers" in result["flags"]


def test_draft_note_mnpi_blocks_before_any_draft():
    result = mcp_server.draft_note(
        ticker=sorted(WATCH_LIST)[0], quarter="Q3 2026", prepared_remarks="Results.", qa_section=""
    )
    assert result["decision"] == "compliance_block"
    assert result["draft"] is None


def test_draft_sample_note_runs_pipeline():
    assert len(mcp_server.list_sample_calls()) >= 1
    result = mcp_server.draft_sample_note(index=0)
    assert result["decision"] in {"analyst_review", "compliance_block"}
    assert "NOTE TRACE" in result["compliance_trace"]


def test_no_tool_exposes_drafter_alone():
    names = {"list_sample_calls", "check_input", "check_draft", "draft_note", "draft_sample_note"}
    exposed = {n for n in dir(mcp_server) if not n.startswith("_") and callable(getattr(mcp_server, n))}
    assert "draft_only" not in exposed
    assert names <= exposed

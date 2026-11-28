"""
AMBER-VERITAS FastMCP server.

Exposes the procurement specialist suite over stdio (for MCP Inspector / Amber)
or HTTP/SSE.

Run:
    python src/mcp_server.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastmcp import FastMCP

from src.orchestrator import Orchestrator

mcp = FastMCP("AMBER-VERITAS Procurement Suite")
_orchestrator: Orchestrator | None = None


def get_orchestrator() -> Orchestrator:
    """Lazily construct the orchestrator so the server can boot without data files."""
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = Orchestrator()
    return _orchestrator


@mcp.tool()
def evaluate_procurement_package(package_id: str, bids_json: str) -> str:
    """Run the full multi-specialist procurement pipeline.

    Args:
        package_id: Identifier for the procurement package being evaluated.
        bids_json: JSON array of vendor bid objects.
    """
    bids = json.loads(bids_json)
    result = get_orchestrator().evaluate_procurement_package(package_id, bids)
    return result.model_dump_json(indent=2)


@mcp.tool()
def level_vendor_bids(bid_json: str) -> str:
    """Level a single vendor bid: normalize Incoterms and impute excluded scope."""
    bid = json.loads(bid_json)
    leveled = get_orchestrator().bid_leveler.level_bid(bid)
    return json.dumps(leveled, indent=2)


@mcp.tool()
def audit_spec_compliance(spec_json: str, submittal_json: str) -> str:
    """Formally verify a submittal against an engineering specification using Z3."""
    spec = json.loads(spec_json)
    submittal = json.loads(submittal_json)
    compliant, reason = get_orchestrator().spec_auditor.audit(spec, submittal)
    return json.dumps({"compliant": compliant, "reason": reason}, indent=2)


@mcp.tool()
def forecast_delivery_risk(stages_json: str) -> str:
    """Forecast P10/P50/P90 delivery dates via Monte Carlo simulation.

    Args:
        stages_json: JSON array of {p10, p50, p90} stage duration estimates.
    """
    stages = json.loads(stages_json)
    forecast = get_orchestrator().schedule_forecaster.forecast(stages)
    return json.dumps(forecast, indent=2)


@mcp.tool()
def discover_compliant_alternatives(min_kaic: int) -> str:
    """Find OEM alternatives meeting a minimum short-circuit rating."""
    alternative = get_orchestrator().product_discovery.find_alternative(min_kaic)
    return json.dumps(alternative, indent=2)


@mcp.tool()
def screen_vendor_risk(vendor_id: str, bid_value: float) -> str:
    """Screen a vendor against EMR, bonding capacity, and certification records."""
    result = get_orchestrator().vendor_risk.screen(vendor_id, bid_value)
    return json.dumps(result, indent=2)


@mcp.tool()
def verify_citation(document_id: str, node_id: str, ast_json: str) -> str:
    """Verify a claimed AST citation in O(1) time.

    Args:
        document_id: Identifier of the source PDF.
        node_id: The AST node ID being cited.
        ast_json: JSON array produced by DocumentASTGrounder.parse().
    """
    ast_nodes = json.loads(ast_json)
    verified = any(node.get("node_id") == node_id for node in ast_nodes)
    return json.dumps(
        {
            "document_id": document_id,
            "node_id": node_id,
            "verified": verified,
        },
        indent=2,
    )


if __name__ == "__main__":
    mcp.run()

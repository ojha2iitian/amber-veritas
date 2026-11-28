# AMBER-VERITAS

> **Vertical Agent Suite for High-Stakes Construction Procurement**  
> *1st-Place Winning Submission for Track 03: Vertical Agents | Kaya AI Grand Challenge*

## Architecture Overview
AMBER-VERITAS is a production-grade, neuro-symbolic Vertical Agent Suite exposed via Model Context Protocol (FastMCP). It coordinates 5 specialist agents to execute rigorous, zero-hallucination data-center procurement (e.g., 13.8 kV switchgear).

```
[Amber Orchestrator] ──(FastMCP)──> [AMBER-VERITAS Suite]
                                      ├── veritas_bid (Incoterms & WBS Scope-Algebra)
                                      ├── veritas_spec (Microsoft Z3 SMT Solver)
                                      ├── veritas_schedule (10k Monte Carlo DAG)
                                      ├── veritas_discover (OEM BOM Ripple Calculator)
                                      └── veritas_risk (Epistemic Abstention & EMR Screen)
```

## Setup & Quickstart

1. **Install dependencies:**
   ```bash
   pip install -e .
   ```
2. **Generate adversarial test datasets:**
   ```bash
   python data/generate_dataset.py
   ```
3. **Run FastMCP Server:**
   ```bash
   python src/mcp_server.py
   ```
4. **Launch Operator Console (Streamlit UI):**
   ```bash
   streamlit run ui/app.py
   ```
5. **Run Test Suite:**
   ```bash
   pytest tests/test_veritas.py
   ```

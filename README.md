<div align="center">

# 🛡️ AMBER-VERITAS

### Neuro-Symbolic Vertical Agent Suite for High-Stakes Construction Procurement

[![Track](https://img.shields.io/badge/Kaya_AI_Grand_Challenge-Track_03:_Vertical_Agents-amber?style=for-the-badge)](https://github.com)
[![Verification](https://img.shields.io/badge/Formal_Verification-Microsoft_Z3_SMT-blue?style=for-the-badge)](https://github.com/Z3Prover/z3)
[![Simulation](https://img.shields.io/badge/Risk_Engine-Monte_Carlo_(10k_runs)-teal?style=for-the-badge)](https://github.com)
[![Protocol](https://img.shields.io/badge/Interface-Model_Context_Protocol_(FastMCP)-purple?style=for-the-badge)](https://modelcontextprotocol.io)
[![Tests](https://img.shields.io/badge/tests-3%20passing-brightgreen?style=for-the-badge)](./tests/test_veritas.py)

**Eliminating multi-million-dollar procurement blind spots by pairing LLM semantic extraction with mathematical proof.**

</div>

---

## ⚡ Why AMBER-VERITAS?

In large-scale construction procurement, a single missed exclusion buried in a 200-page subcontractor bid — or one unverified lead-time assumption — can trigger cascading schedule delays and massive change orders.

Pure LLMs cannot be trusted with binding commercial decisions. They hallucinate numbers, miss subtle scope gaps buried in footnotes, and fail at formal constraint checking.

**AMBER-VERITAS** solves this through a **Neuro-Symbolic architecture**: LLMs handle messy, unstructured commercial documents, while deterministic solvers (Microsoft Z3, Scope-Algebra, and Monte Carlo engines) mathematically verify every claim before a human signs off.

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    A[📄 Raw Bids, Specs & BOMs] --> B[🧠 LLM Semantic Extraction]
    B --> C{⚖️ Symbolic Verification Core}
    C --> D[WBS Scope-Algebra<br/><i>veritas_bid</i>]
    C --> E[Z3 SMT Solver<br/><i>veritas_spec</i>]
    C --> F[10k Monte Carlo<br/><i>veritas_schedule</i>]
    C --> G[Parametric Graph<br/><i>veritas_discover</i>]
    D --> H
    E --> H
    F --> H
    G --> H[🚦 Epistemic Abstention Gate<br/><i>veritas_risk</i>]
    H --> I[📊 Auditable Procurement Decision]
    I --> J[(🗄️ SQLite Audit Trail)]
```

---

## 🚀 The Five Specialist Agents

| Agent | Responsibility | Deterministic Core |
| :--- | :--- | :--- |
| **`veritas_bid`** | Levels multi-vendor quotes onto a canonical CSI MasterFormat WBS. Executes set-difference scope detection (`Required_WBS − Vendor_Scope`) and imputes P75 historical allowances for buried exclusions. | Scope algebra + rate tables |
| **`veritas_spec`** | Compiles engineering requirements into formal SMT constraints (`rated_voltage_kv == 13.8`, `short_circuit_withstand_kaic >= 65`). Extracts UNSAT counterexamples when a vendor fails. | **Microsoft Z3 SMT solver** |
| **`veritas_schedule`** | Replaces optimistic vendor promises with a 10,000-iteration Monte Carlo simulation over a multi-stage supply-chain DAG. Emits P10 / P50 / P90 dates and critical-path slip probability. | NumPy triangular PERT |
| **`veritas_discover`** | Triggered automatically when a bidder fails spec or schedule gates. Finds functionally compliant OEM alternatives and computes downstream BOM ripple deltas (e.g. wider enclosure → concrete pad extension). | Parametric OEM catalog |
| **`veritas_risk`** | Audits OSHA EMR ratings, bonding capacity, and UL/IEEE certifications. Enforces **hard epistemic abstention**: halts automated award with `INSUFFICIENT_EVIDENCE` when mandatory documents are missing. | Vendor registry gate |

---

## 🧪 The Adversarial Test Dataset

`data/generate_dataset.py` builds a CSI Division 26 — 13.8 kV medium-voltage switchgear RFP package for a Tier-III data center (**Project Atlas-DC-04**) containing four deliberate real-world traps:

| Trap | Vendor | The Trick | What Catches It |
| :--- | :--- | :--- | :--- |
| **Trojan Horse Lowball** | Apex | Quotes $410k but **EXW Factory**, kW instead of kVA, and Footnote 3 excludes crane rigging, seismic anchors, and witnessed FAT. | `veritas_bid` imputes P75 allowances → true landed cost flips above the competition. |
| **Hidden Spec Violation** | VoltCore | Wins on leveled commercial price ($468k DDP, full scope) but submittals list **50 kAIC** bracing against a mandatory **65 kAIC** requirement. | `veritas_spec` returns a formal **Z3 UNSAT** counterexample. |
| **Schedule Tail-Risk** | Titan | Meets the electrical spec at $492k, but quotes an unrealistic 14-week delivery with unscheduled FAT witness holds. | `veritas_schedule` pushes **P90 delivery to ~26 weeks**, breaching the 22-week energization deadline. |
| **Missing Certificate** | Titan | No active **UL-1558** certificate in the vendor registry. | `veritas_risk` halts with `INSUFFICIENT_EVIDENCE` and generates a clarification request. |

---

## 🔌 Model Context Protocol Interface

AMBER-VERITAS runs as a **FastMCP** server, so Amber (or any MCP client) can call it over **stdio** or **HTTP/SSE**.

```bash
python src/mcp_server.py
```

Exposed tools:

| Tool | Purpose |
| :--- | :--- |
| `evaluate_procurement_package` | Full multi-specialist pipeline with conflict resolution and HITL gating. |
| `level_vendor_bids` | Bid leveling and true landed-cost computation. |
| `audit_spec_compliance` | Z3 formal verification against an engineering specification. |
| `forecast_delivery_risk` | Monte Carlo P10/P50/P90 delivery forecast. |
| `discover_compliant_alternatives` | Parametric OEM alternative search with ripple effects. |
| `screen_vendor_risk` | EMR, bonding, and certification screening with abstention. |
| `verify_citation` | Deterministic O(1) verification of an AST node citation. |

---

## 🖥️ Operator Console

A Streamlit dashboard gives a project manager the full decision trail: leveled bid waterfall, Z3 proof output, and the human-in-the-loop approval gate.

```bash
python -m streamlit run ui/app.py
```

---

## 🛠️ Repository Structure

```
amber-veritas/
├── Makefile                     # setup / generate-data / mcp / ui / test / benchmark
├── pyproject.toml               # Pydantic v2, z3-solver, fastmcp, streamlit
├── data/
│   ├── generate_dataset.py      # Builds the adversarial RFP + bid PDFs
│   ├── standard_rates.json      # P75 allowances, Incoterm multipliers
│   ├── oem_catalog.json         # Alternative OEM specs + footprint ripple
│   └── vendor_registry.json     # EMR, bonding, UL/IEEE certs (with missing-doc trap)
├── src/
│   ├── schemas.py               # Strict Pydantic v2 models
│   ├── ast_grounder.py          # PDF → AST with bbox coordinates + O(1) verifier
│   ├── llm_extractor.py         # Cloud + sovereign (air-gapped) extraction
│   ├── orchestrator.py          # Pipeline, conflict resolver, SQLite audit log
│   ├── mcp_server.py            # FastMCP server
│   └── specialists/             # 5 vertical agents
├── ui/app.py                    # Streamlit Operator Console
├── benchmarks/run_ablation.py    # Ablation harness vs. naive LLM baseline
└── tests/test_veritas.py        # Pytest suite
```

---

## ⚡ Quickstart

```bash
# 1. Environment
python -m venv venv
.\venv\Scripts\Activate          # Windows PowerShell
source venv/bin/activate         # macOS / Linux
pip install -e .

# 2. Build the adversarial dataset
python data/generate_dataset.py

# 3. Verify the deterministic cores
python -m pytest tests/test_veritas.py -v

# 4. Launch the Operator Console
python -m streamlit run ui/app.py
```

Expected test output:

```
tests/test_veritas.py::test_bid_leveler    PASSED
tests/test_veritas.py::test_spec_auditor   PASSED
tests/test_veritas.py::test_vendor_risk    PASSED
```

---

## 🔒 Engineering Standards

- **Zero hallucination by construction** — every figure is either extracted from a cited AST node or computed deterministically. Nothing is guessed.
- **Epistemic abstention** — missing evidence produces `INSUFFICIENT_EVIDENCE`, never a fabricated value.
- **Full audit trail** — every run persists to `data/audit_traces.db` with telemetry.
- **Sovereign mode** — `INFERENCE_MODE=sovereign` routes extraction to a local OpenAI-compatible endpoint for air-gapped, confidential RFPs.

---

## 🏛️ Submission

| | |
| :--- | :--- |
| **Challenge** | The Dawn of Superintelligence — Kaya AI Grand Challenge (Student Division) |
| **Track** | 03 — Vertical Agents |
| **Deadline** | 6 December 2026 |

## 📝 License

Distributed under the MIT License. See [`LICENSE`](./LICENSE) for details.

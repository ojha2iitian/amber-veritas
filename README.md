<div align="center">
# 🛡️ AMBER-VERITAS
### Neuro-Symbolic Vertical Agent Suite for High-Stakes Construction Procurement
**1st-Place Submission for Track 03: Vertical Agents | Kaya AI Grand Challenge**
</div>
---
## 🏗️ System Architecture
AMBER-VERITAS combines LLM semantic extraction with Microsoft Z3 SMT formal verification and WBS Scope-Algebra.
- **veritas_bid**: Bid leveling & scope algebra
- **veritas_spec**: Microsoft Z3 SMT formal spec compliance auditor
- **veritas_schedule**: 10,000-iteration Monte Carlo lead-time forecaster
- **veritas_discover**: Parametric OEM alternative & BOM ripple discoverer
- **veritas_risk**: Vendor pre-qualification & epistemic abstention gate
---
## 🚀 Quickstart
```bash
python -m venv venv
.\venv\Scripts\Activate
pip install -e .
python data/generate_dataset.py
python -m pytest tests/test_veritas.py -v
python -m streamlit run ui/app.py

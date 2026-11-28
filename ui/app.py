import streamlit as st
import json
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.orchestrator import Orchestrator

# 1. Custom CSS for an "Industrial/Construction" Look
st.set_page_config(page_title="AMBER-VERITAS", layout="wide")
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: #ffffff; }
    .css-1544g2n { background-color: #1e2530; padding: 20px; border-radius: 10px; }
    h1 { color: #3b82f6; text-align: center; }
    .metric-card { background: #1e2530; padding: 20px; border-radius: 10px; border-left: 5px solid #3b82f6; }
    </style>
""", unsafe_allow_html=True)

if "orchestrator" not in st.session_state:
    st.session_state.orchestrator = Orchestrator()

st.title("🛡️ AMBER-VERITAS | Procurement Orchestrator")
st.markdown("---")

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📦 Input: Procurement Package")
    bids_json = st.text_area("Bids JSON", height=350, value=json.dumps([
        {"vendor_id": "apex", "quoted_price": 410000, "kaic": 65},
        {"vendor_id": "voltcore", "quoted_price": 468000, "kaic": 50}
    ], indent=2))

    if st.button("🚀 Run Analysis"):
        with st.spinner("Specialist agents calculating risk..."):
            bids = json.loads(bids_json)
            st.session_state.res = st.session_state.orchestrator.evaluate_procurement_package("DC-04", bids)

with col2:
    st.subheader("⚖️ Audit Results")
    if "res" in st.session_state:
        res = st.session_state.res

        # Display Status Banner
        if res.requires_human_review:
            st.error("⚠️ ACTION REQUIRED: Human Intervention Necessary")
        else:
            st.success("✅ AUTOMATED AWARD APPROVED")

        # Display Stats in Columns
        c1, c2 = st.columns(2)
        c1.metric("Leveled Cost", f"${res.leveled_cost:,.2f}")
        c2.metric("Confidence", f"{res.calibrated_confidence*100:.1f}%")

        st.markdown("### Agent Attribution Log")
        for rec in res.recommendations:
            with st.expander(f"Vendor: {rec['vendor_id'].upper()}"):
                st.write(f"**Compliant:** {rec['compliant']}")
                st.write(f"**Spec Reasoning:** {rec['spec_reason']}")
                st.write(f"**Risk Status:** {rec['risk_status']}")

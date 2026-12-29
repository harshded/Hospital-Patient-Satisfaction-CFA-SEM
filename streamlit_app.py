"""Interactive Healthcare Quality & SEM Simulator: Hospital Patient Satisfaction (CFA/SEM)."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.sem_patient_satisfaction import (
    CONSTRUCT_CORRELATIONS,
    MEASUREMENT_MODEL_STATA,
    STRUCTURAL_PATHS_STATA,
    STUDY_METADATA,
    compute_construct_validity,
    compute_fornell_larcker_check,
    simulate_satisfaction_uplift,
)

st.set_page_config(
    page_title="Hospital Patient Satisfaction | CFA & SEM Analytics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#1D4ED8"
TEAL = "#0D9488"
AMBER = "#D97706"

with st.sidebar:
    st.title("🏥 Healthcare SEM")
    st.caption("Confirmatory Factor Analysis & Structural Equation Modeling (N = 300)")
    st.divider()
    st.markdown(
        """
        **SERVQUAL Latent Constructs:**
        - **SP:** Service Process (`checkup`, `wait_time`)
        - **MQ:** Medical Quality (`doc_quality`, `diagnosis`)
        - **FQ:** Facility Quality (`hygiene`, `room_quality`)
        - **SS:** Support Services (`friendliness`, `amenities`)
        """
    )
    st.info("Exact standardized loadings and structural paths extracted from Stata 16 SEM.")
    st.caption("Role: Individual Project (MBA Multivariate Data Analysis)")

validity_df = pd.DataFrame(compute_construct_validity())
fl_df = pd.DataFrame(compute_fornell_larcker_check())

st.title("Hospital Patient Satisfaction: CFA & Structural Equation Modeling (SEM)")
st.caption("Validating 4 SERVQUAL Latent Dimensions (8 Indicators, N = 300) and Prioritizing Healthcare Quality Investments")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Survey Sample Size", f"N = {STUDY_METADATA['sample_size']}", "5-Point SERVQUAL Likert")
k2.metric("Measurement Loadings", "0.80 – 0.98", "All 4 AVE > 0.74 (Valid)")
k3.metric("Top Satisfaction Drivers", "SP & MQ (β = 0.26)", "Tied #1 Structural Impact")
k4.metric("Discriminant Validity", "4 / 4 Passed", "Fornell-Larcker Confirmed")

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. Structural Impact Ranking",
        "2. CFA Measurement & Reliability",
        "3. Discriminant Validity Check",
        "4. Hospital Quality ROI Simulator",
    ]
)

with tab1:
    st.subheader("Direct Structural Paths onto Overall Patient Satisfaction (sat)")
    sp_df = pd.DataFrame(STRUCTURAL_PATHS_STATA)
    fig_b = go.Figure(
        go.Bar(
            x=sp_df["construct"],
            y=sp_df["beta"],
            marker_color=[NAVY, NAVY, TEAL, AMBER],
            text=[f"β = {v:.2f}" for v in sp_df["beta"]],
            textposition="outside",
        )
    )
    fig_b.update_layout(yaxis_range=[0, 0.34], yaxis_title="Standardized Path Coefficient (β)", height=360, plot_bgcolor="white")
    st.plotly_chart(fig_b, use_container_width=True)
    st.dataframe(sp_df[["priority_rank", "construct", "beta", "corr_with_sat", "action_lever"]], use_container_width=True, hide_index=True)

with tab2:
    st.subheader("CFA Standardized Factor Loadings (Stata 16 Output)")
    mdf = pd.DataFrame(MEASUREMENT_MODEL_STATA)
    fig_l = go.Figure(
        go.Bar(
            y=mdf["indicator"] + " (" + mdf["code"] + ")",
            x=mdf["loading"],
            orientation="h",
            marker_color=NAVY,
            text=[f"{v:.2f}" for v in mdf["loading"]],
            textposition="outside",
        )
    )
    fig_l.update_layout(xaxis_range=[0, 1.1], xaxis_title="Standardized Factor Loading", height=390, plot_bgcolor="white")
    st.plotly_chart(fig_l, use_container_width=True)
    st.subheader("Convergent Validity & Reliability (AVE ≥ 0.50, CR ≥ 0.70)")
    st.dataframe(validity_df, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Fornell-Larcker Discriminant Validity Check")
    st.dataframe(fl_df, use_container_width=True, hide_index=True)
    st.subheader("Inter-Construct Correlation Matrix (Stata 16 SEM)")
    st.dataframe(pd.DataFrame(CONSTRUCT_CORRELATIONS), use_container_width=True)
    st.success("All 4 constructs exhibit near-zero inter-construct correlations (|r| <= 0.16) far below sqrt(AVE) (>= 0.86), proving clean discriminant validity.")

with tab4:
    st.subheader("Interactive Hospital Quality Improvement Simulator")
    st.caption("Adjust planned operational improvements (in Standard Deviations) across each SERVQUAL dimension to forecast patient satisfaction uplift.")
    s1, s2 = st.columns(2)
    with s1:
        d_sp = st.slider("Service Process (SP) — Wait Time & Checkup (+SD)", 0.0, 1.5, 0.5, step=0.1)
        d_mq = st.slider("Medical Quality (MQ) — Doctor & Diagnosis (+SD)", 0.0, 1.5, 0.5, step=0.1)
    with s2:
        d_fq = st.slider("Facility Quality (FQ) — Hygiene & Rooms (+SD)", 0.0, 1.5, 0.2, step=0.1)
        d_ss = st.slider("Support Services (SS) — Staff & Amenities (+SD)", 0.0, 1.5, 0.2, step=0.1)

    sim = simulate_satisfaction_uplift(d_sp, d_mq, d_fq, d_ss)
    r1, r2, r3 = st.columns(3)
    r1.metric("Baseline Satisfaction Index", f"{sim['baseline_satisfaction_index']:.2f}")
    r2.metric("Projected Satisfaction Index", f"{sim['projected_satisfaction_index']:.2f}", f"+{sim['total_satisfaction_lift']:.3f} pts")
    r3.metric("Relative Uplift", f"+{sim['pct_lift_over_baseline']:.2f}%")

    contribs = sim["contributions_by_construct"]
    fig_u = go.Figure(
        go.Bar(
            x=list(contribs.keys()),
            y=list(contribs.values()),
            marker_color=[NAVY, NAVY, TEAL, AMBER],
            text=[f"+{v:.3f}" for v in contribs.values()],
            textposition="outside",
        )
    )
    fig_u.update_layout(title="Satisfaction Uplift Attribution by Construct", yaxis_title="Expected Index Lift", height=340, plot_bgcolor="white")
    st.plotly_chart(fig_u, use_container_width=True)

import streamlit as st
from utils.dashboard_ai import generate_kpis
from utils.auto_dashboard import generate_auto_dashboard

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🚀 AI Generated Dashboard")

working_df = st.session_state.get("working_df")

if working_df is None:
    st.warning("Please upload a dataset first.")
    st.stop()
    st.warning("Please upload a dataset from Home.")
    st.stop()

working_df = st.session_state["working_df"]

if "auto_charts" not in st.session_state:

    st.info("Dashboard has not been generated yet.")

    if st.button("🚀 Generate Dashboard"):

        with st.spinner("🤖 AI is generating your dashboard..."):

            auto_charts = generate_auto_dashboard(
                working_df
            )

        st.session_state["auto_charts"] = auto_charts

        st.rerun()
    if "auto_charts" not in st.session_state:

        st.info("Dashboard has not been generated yet.")

    if st.button("🚀 Generate Dashboard"):

        with st.spinner("Generating AI Dashboard..."):

            st.session_state["auto_charts"] = generate_auto_dashboard(
                st.session_state["working_df"]
            )

        st.rerun()
    st.stop()

# -----------------------------
# KPIs
# -----------------------------

st.header("📌 AI Generated KPIs")

kpis = generate_kpis(working_df)

if len(kpis):

    cols = st.columns(4)

    i = 0

    for column, values in kpis.items():

        cols[i % 4].metric(
            column,
            f"{values['Average']:.2f}"
        )

        i += 1

st.divider()

# -----------------------------
# Charts
# -----------------------------

st.header("📊 AI Generated Charts")

col1, col2 = st.columns(2)

for i, chart in enumerate(st.session_state["auto_charts"]):

    if i % 2 == 0:

        with col1:

            st.subheader(chart["name"])

            st.plotly_chart(
                chart["figure"],
                width="stretch",
                key=f"chart_{i}"
            )

    else:

        with col2:

            st.subheader(chart["name"])

            st.plotly_chart(
                chart["figure"],
                width="stretch",
                key=f"chart_{i}"
            )
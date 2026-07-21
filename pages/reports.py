import streamlit as st

from utils.report_generator import generate_report
from utils.insights import (
    dataset_summary,
    ai_insights
)

st.set_page_config(
    page_title="Reports",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Reports")

if "working_df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

working_df = st.session_state["working_df"]

st.subheader("Generate AI Report")

if st.button("Generate PDF Report"):

    report = generate_report(
        dataset_summary(working_df),
        ai_insights(working_df)
    )

    with open(report, "rb") as file:

        st.download_button(
            "Download PDF",
            file,
            "AI_Report.pdf",
            "application/pdf",
            width="stretch"
        )

    st.success("Report Generated Successfully")
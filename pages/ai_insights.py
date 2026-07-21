import streamlit as st

from utils.insights import (
    ai_insights,
    dataset_summary
)

st.set_page_config(
    page_title="AI Insights",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Insights")

if "working_df" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

working_df = st.session_state["working_df"]

st.header("AI Dataset Insights")

insights = ai_insights(working_df)

for insight in insights:
    st.success(insight)

st.divider()

st.header("Dataset Quality Score")

summary = dataset_summary(working_df)

score = 100

score -= summary["missing"] * 0.05
score -= summary["duplicates"] * 0.2

score = max(0, round(score))

st.metric("Quality Score", f"{score}%")

if score >= 90:
    st.success("Excellent Dataset")

elif score >= 70:
    st.warning("Good Dataset")

else:
    st.error("Poor Dataset")
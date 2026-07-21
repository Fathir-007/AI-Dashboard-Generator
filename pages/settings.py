import streamlit as st

st.set_page_config(
    page_title="Settings",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Settings")

st.subheader("Reset")

if st.button("Reset Session"):

    st.session_state.clear()

    st.success("Session Reset Successfully")

st.divider()

st.subheader("About")

st.info(
    """
AI Dashboard Generator

Version : 1.0

Developed using Streamlit, Python and Plotly.
"""
)
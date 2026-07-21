import pandas as pd
import streamlit as st


def load_dataset(uploaded_file):
    """
    Load CSV or Excel dataset.
    Returns DataFrame or None.
    """

    if uploaded_file is None:
        return None

    try:

        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        elif uploaded_file.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)

        else:
            st.error("Unsupported file format.")
            return None

        return df

    except Exception as e:
        st.error(f"Error loading dataset : {e}")
        return None
import streamlit as st
import pandas as pd


def apply_filters(df):

    filtered_df = df.copy()

    st.sidebar.markdown("---")
    st.sidebar.subheader("🔍 Filters")

    # Categorical Filters
    categorical_cols = filtered_df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    for col in categorical_cols:

        options = st.sidebar.multiselect(
            f"{col}",
            filtered_df[col].dropna().unique()
        )

        if options:

            filtered_df = filtered_df[
                filtered_df[col].isin(options)
            ]

    # Numeric Filters
    numeric_cols = filtered_df.select_dtypes(
        include="number"
    ).columns.tolist()

    for col in numeric_cols:

        minimum = float(filtered_df[col].min())

        maximum = float(filtered_df[col].max())

        values = st.sidebar.slider(
            col,
            minimum,
            maximum,
            (minimum, maximum)
        )

        filtered_df = filtered_df[
            filtered_df[col].between(
                values[0],
                values[1]
            )
        ]

    return filtered_df
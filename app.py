import streamlit as st
import pandas as pd

from utils.chatbot import dataset_chat
from utils.filters import apply_filters
from utils.data_loader import load_dataset
from utils.data_cleaner import (
    remove_duplicates,
    fill_missing_values,
    standardize_columns
)

from utils.insights import (
    dataset_summary,
    ai_insights
)



from utils.dashboard_ai import (
    generate_kpis,
    recommend_charts
)


# ----------------------------------------------------
# Page Config
# ----------------------------------------------------

st.set_page_config(
    page_title="AI Dashboard Generator",
    page_icon="📊",
    layout="wide"
)


# ----------------------------------------------------
# CSS
# ----------------------------------------------------

st.markdown("""
<style>

.main{
    padding-top:10px;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.metric-card{
    background:#f7f7f7;
    padding:15px;
    border-radius:12px;
    border:1px solid #e5e5e5;
}

footer{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------
# Title
# ----------------------------------------------------

st.title("🤖 AI Dashboard Generator")

st.caption(
    "Upload your dataset and automatically generate insights, KPIs and visualizations."
)



# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------

st.sidebar.title("Navigation")




st.sidebar.subheader("📂 Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel",
    type=["csv", "xlsx"],
    key="main_upload"

)

if uploaded_file is not None:
    st.session_state["uploaded_file"] = uploaded_file

uploaded_file = st.session_state.get("uploaded_file")



st.sidebar.markdown("---")

clean_dataset = st.sidebar.checkbox(
    "Enable Data Cleaning",
    value=False
)

st.sidebar.markdown("---")

st.sidebar.success("Supported Files")

st.sidebar.write("• CSV")

st.sidebar.write("• XLSX")


# ----------------------------------------------------
# Load Dataset
# ----------------------------------------------------

if uploaded_file is not None:
    df = load_dataset(uploaded_file)
    st.session_state["df"] = df
else:
    df = st.session_state.get("df")


if df is None:

    st.info("Upload a dataset to begin.")

    st.stop()



# ----------------------------------------------------
# Cleaning
# ----------------------------------------------------

working_df = df.copy()
st.session_state["working_df"] = working_df
working_df = apply_filters(working_df)

if clean_dataset:

    working_df = remove_duplicates(working_df)

    working_df = fill_missing_values(working_df)

    working_df = standardize_columns(working_df)

st.session_state["working_df"] = working_df



    

    # ----------------------------------------------------
    # Dataset Preview
    # ----------------------------------------------------

st.header("📁 Dataset Preview")

st.dataframe(
    working_df,
    width="stretch",
    height=400
)
# ----------------------------------------------------
# Dataset Summary
# ----------------------------------------------------

summary = dataset_summary(working_df)

st.header("📈 Dataset Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Rows", summary["rows"])

c2.metric("Columns", summary["columns"])

c3.metric("Missing Values", summary["missing"])

c4.metric("Duplicates", summary["duplicates"])

c5, c6, c7 = st.columns(3)

c5.metric("Memory (MB)", summary["memory"])

c6.metric("Numeric Columns", summary["numeric"])

c7.metric("Categorical Columns", summary["categorical"])


# ----------------------------------------------------
# Column Information
# ----------------------------------------------------

st.header("🧾 Column Information")

column_info = pd.DataFrame({

    "Column": working_df.columns,

    "Datatype": working_df.dtypes.astype(str),

    "Missing": working_df.isna().sum().values,

    "Unique Values": working_df.nunique().values

})

st.dataframe(
    column_info,
    width="stretch"
)


# ----------------------------------------------------
# Statistical Summary
# ----------------------------------------------------

st.header("📊 Statistical Summary")

st.dataframe(
    working_df.describe(include="all").transpose(),
    width="stretch"
)

# ----------------------------------------------------
# Download Clean Dataset
# ----------------------------------------------------

st.header("💾 Download Clean Dataset")

csv = working_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Clean Dataset (CSV)",
    data=csv,
    file_name="clean_dataset.csv",
    mime="text/csv",
    width="stretch"
)




# ----------------------------------------------------
# AI KPI Generator
# ----------------------------------------------------

st.header("📌 AI KPI Generator")

kpis = generate_kpis(working_df)

if len(kpis) == 0:

    st.info("No numeric columns available.")

else:

    selected_kpi = st.selectbox(
        "Select Numeric Column",
        list(kpis.keys())
    )

    k1, k2 = st.columns(2)

    k3, k4 = st.columns(2)

    k1.metric(
        "Total",
        kpis[selected_kpi]["Total"]
    )

    k2.metric(
        "Average",
        kpis[selected_kpi]["Average"]
    )

    k3.metric(
        "Maximum",
        kpis[selected_kpi]["Maximum"]
    )

    k4.metric(
        "Minimum",
        kpis[selected_kpi]["Minimum"]
    )


# ----------------------------------------------------
# AI Recommended Charts
# ----------------------------------------------------

st.header("📊 AI Recommended Charts")

recommendations = recommend_charts(working_df)

if len(recommendations) == 0:

    st.warning("No recommendations available.")

else:

    rec_df = pd.DataFrame(recommendations)

    st.dataframe(
        rec_df,
        width="stretch"
    )

# ----------------------------------------------------
# AI Recommendation
# ----------------------------------------------------

st.header("🧠 AI Recommendation")

summary = dataset_summary(working_df)

score = 100

score -= summary["missing"] * 0.05

score -= summary["duplicates"] * 0.2

score = max(0, round(score))

if score >= 90:

    st.success(
        "Dataset Quality : Excellent\n\nRecommended for dashboard generation and predictive analytics."
    )

elif score >= 70:

    st.warning(
        "Dataset Quality : Good\n\nMinor cleaning is recommended before advanced analytics."
    )

else:

    st.error(
        "Dataset Quality : Poor\n\nClean the dataset before visualization."
    )


# ----------------------------------------------------
# AI Dataset Chat
# ----------------------------------------------------

st.markdown("---")

st.header("💬 Chat With Dataset")
user_question = st.text_input(
        "Ask a question about your dataset"
    )

if st.button("Ask AI"):

    if user_question:
        answer = dataset_chat(
                working_df,
                user_question
            )

        st.info(answer)

    else:

            st.warning(
                "Please enter a question."
            )
            
        

# ====================================================
# Footer
# ====================================================

st.markdown("---")

st.caption(
    "🤖 AI Dashboard Generator | Streamlit • Plotly • Python"
)
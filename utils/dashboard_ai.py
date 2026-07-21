import pandas as pd


def generate_kpis(df):

    kpis = {}

    numeric = df.select_dtypes(include="number")

    if numeric.empty:
        return kpis

    for col in numeric.columns:

        kpis[col] = {
            "Total": round(df[col].sum(), 2),
            "Average": round(df[col].mean(), 2),
            "Maximum": round(df[col].max(), 2),
            "Minimum": round(df[col].min(), 2)
        }

    return kpis


def recommend_charts(df):

    recommendations = []

    numeric = df.select_dtypes(include="number").columns.tolist()

    categorical = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    if len(numeric) >= 1:

        recommendations.append({
            "Chart": "Histogram",
            "Reason": "Numeric columns detected."
        })

        recommendations.append({
            "Chart": "Box Plot",
            "Reason": "Useful for outlier detection."
        })

    if len(numeric) >= 2:

        recommendations.append({
            "Chart": "Scatter Plot",
            "Reason": "Compare two numeric columns."
        })

        recommendations.append({
            "Chart": "Correlation Heatmap",
            "Reason": "Check feature relationships."
        })

    if len(categorical) >= 1 and len(numeric) >= 1:

        recommendations.append({
            "Chart": "Bar Chart",
            "Reason": "Compare categories."
        })

        recommendations.append({
            "Chart": "Pie Chart",
            "Reason": "Show category distribution."
        })

    return recommendations
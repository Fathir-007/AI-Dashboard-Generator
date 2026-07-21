import pandas as pd

from utils.charts import (
    histogram,
    bar_chart,
    line_chart,
    scatter_chart,
    pie_chart,
    box_plot,
    correlation_heatmap
)


def generate_auto_dashboard(df):

    charts = []

    numeric = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()


    # Histogram

    if len(numeric) >= 1:

        charts.append({
            "name": "Histogram",
            "figure": histogram(
                df,
                numeric[0]
            )
        })


    # Scatter

    if len(numeric) >= 2:

        charts.append({
            "name": "Scatter Plot",
            "figure": scatter_chart(
                df,
                numeric[0],
                numeric[1]
            )
        })


    # Box Plot

    if len(numeric) >= 1:

        charts.append({
            "name": "Box Plot",
            "figure": box_plot(
                df,
                numeric[0]
            )
        })


    # Bar Chart

    if len(categorical) >= 1 and len(numeric) >= 1:

        grouped = (
            df.groupby(categorical[0])[numeric[0]]
            .sum()
            .reset_index()
        )

        charts.append({
            "name": "Bar Chart",
            "figure": bar_chart(
                grouped,
                categorical[0],
                numeric[0]
            )
        })


    # Pie Chart

    if len(categorical) >= 1 and len(numeric) >= 1:

        grouped = (
            df.groupby(categorical[0])[numeric[0]]
            .sum()
            .reset_index()
        )

        charts.append({
            "name": "Pie Chart",
            "figure": pie_chart(
                grouped,
                categorical[0],
                numeric[0]
            )
        })


    # Heatmap

    heatmap = correlation_heatmap(df)

    if heatmap is not None:

        charts.append({
            "name": "Correlation Heatmap",
            "figure": heatmap
        })


    return charts
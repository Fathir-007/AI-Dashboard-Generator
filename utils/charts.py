import plotly.express as px


def histogram(df, column):
    return px.histogram(
        df,
        x=column,
        title=f"Histogram - {column}"
    )


def bar_chart(df, x, y):
    return px.bar(
        df,
        x=x,
        y=y,
        title=f"{y} by {x}"
    )


def line_chart(df, x, y):
    return px.line(
        df,
        x=x,
        y=y,
        markers=True,
        title=f"{y} Trend"
    )


def scatter_chart(df, x, y):
    return px.scatter(
        df,
        x=x,
        y=y,
        title=f"{x} vs {y}"
    )


def box_plot(df, y):
    return px.box(
        df,
        y=y,
        title=f"Box Plot - {y}"
    )


def pie_chart(df, names, values):
    return px.pie(
        df,
        names=names,
        values=values,
        title=f"{values} Distribution"
    )


def correlation_heatmap(df):

    numeric = df.select_dtypes(include="number")

    if numeric.shape[1] < 2:
        return None

    return px.imshow(
        numeric.corr(),
        text_auto=True,
        aspect="auto",
        title="Correlation Heatmap"
    )
import pandas as pd


def dataset_summary(df):

    summary = {}

    summary["rows"] = df.shape[0]

    summary["columns"] = df.shape[1]

    summary["missing"] = int(df.isnull().sum().sum())

    summary["duplicates"] = int(df.duplicated().sum())

    summary["memory"] = round(
        df.memory_usage(deep=True).sum() / 1024 / 1024,
        2
    )

    summary["numeric"] = len(
        df.select_dtypes(include="number").columns
    )

    summary["categorical"] = len(
        df.select_dtypes(include="object").columns
    )

    return summary


def ai_insights(df):

    insights = []

    rows = df.shape[0]

    cols = df.shape[1]

    missing = int(df.isnull().sum().sum())

    duplicate = int(df.duplicated().sum())

    numeric = len(df.select_dtypes(include="number").columns)

    categorical = len(df.select_dtypes(include="object").columns)

    quality = 100

    quality -= duplicate * 0.2

    quality -= missing * 0.05

    quality = max(0, round(quality))

    insights.append(f"Dataset contains {rows} rows.")

    insights.append(f"Dataset contains {cols} columns.")

    insights.append(f"Numeric columns : {numeric}")

    insights.append(f"Categorical columns : {categorical}")

    insights.append(f"Missing values : {missing}")

    insights.append(f"Duplicate rows : {duplicate}")

    insights.append(f"AI Quality Score : {quality}%")

    if quality >= 90:

        insights.append("Excellent dataset for dashboard generation.")

    elif quality >= 70:

        insights.append("Dataset is good but minor cleaning recommended.")

    else:

        insights.append("Dataset quality is poor.")

    return insights
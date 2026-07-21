import pandas as pd


def dataset_chat(df, question):

    question = question.lower()

    numeric = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()


    # Row count
    if "how many rows" in question or "row count" in question:
        return f"The dataset contains {len(df)} rows."


    # Column count
    if "how many columns" in question or "column count" in question:
        return f"The dataset contains {len(df.columns)} columns."


    # Missing values
    if "missing" in question:
        missing = df.isnull().sum().sum()
        return f"The dataset contains {missing} missing values."


    # Duplicate values
    if "duplicate" in question:
        duplicate = df.duplicated().sum()
        return f"The dataset contains {duplicate} duplicate rows."


    # Average
    if "average" in question or "mean" in question:

        if numeric:

            result = df[numeric].mean().sort_values(
                ascending=False
            ).head(5)

            return (
                "Average values:\n\n"
                + result.to_string()
            )

        return "No numeric columns available."


    # Maximum
    if "maximum" in question or "highest" in question or "max" in question:

        if numeric:

            result = df[numeric].max()

            return (
                "Maximum values:\n\n"
                + result.to_string()
            )


    # Minimum
    if "minimum" in question or "lowest" in question or "min" in question:

        if numeric:

            result = df[numeric].min()

            return (
                "Minimum values:\n\n"
                + result.to_string()
            )


    # Numeric columns
    if "numeric columns" in question:

        return (
            "Numeric columns:\n\n"
            + "\n".join(numeric)
        )


    # Categorical columns
    if "categorical columns" in question:

        return (
            "Categorical columns:\n\n"
            + "\n".join(categorical)
        )


    return (
        "I can answer questions about:\n"
        "- Rows\n"
        "- Columns\n"
        "- Missing values\n"
        "- Duplicate values\n"
        "- Average\n"
        "- Maximum\n"
        "- Minimum\n"
        "- Column types"
    )
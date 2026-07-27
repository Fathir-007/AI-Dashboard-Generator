import pandas as pd


def remove_duplicates(df):
    return df.drop_duplicates()


def fill_missing_values(df):

    df = df.copy()

    for col in df.columns:

        if pd.api.types.is_numeric_dtype(df[col]):

            df[col] = df[col].fillna(df[col].mean())

        else:

            if not df[col].mode().empty:
                df[col] = df[col].fillna(df[col].mode()[0])

    return df


def standardize_columns(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df
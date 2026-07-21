import pandas as pd


def remove_duplicates(df):
    return df.drop_duplicates()


def fill_missing_values(df):

    df = df.copy()

    for col in df.columns:

        if df[col].dtype == "object":

            if not df[col].mode().empty:
                df[col] = df[col].fillna(df[col].mode()[0])

        else:

            df[col] = df[col].fillna(df[col].mean())

    return df


def standardize_columns(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df
import pandas as pd


def clean_missing_values(df):
    """
    Fill missing numeric values with column mean.
    """
    numeric_columns = df.select_dtypes(include="number").columns

    for column in numeric_columns:
        df[column] = df[column].fillna(df[column].mean())

    return df


def remove_duplicates(df):
    """
    Remove duplicate rows.
    """
    return df.drop_duplicates()


def clean_dataset(df):
    """
    Complete cleaning pipeline.
    """
    df = clean_missing_values(df)
    df = remove_duplicates(df)
    return df
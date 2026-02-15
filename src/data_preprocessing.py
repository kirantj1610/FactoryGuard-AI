"""
data_preprocessing.py
Reusable data cleaning utilities.

NOTE:
Actual preprocessing was performed in Jupyter notebooks.
This script is provided for modularity and future pipeline use.
"""

import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handles missing values and basic cleaning.
    """
    df = df.copy()
    df.fillna(method="ffill", inplace=True)
    return df


if __name__ == "__main__":
    print("Data preprocessing module loaded.")

"""
feature_engineering.py
Feature engineering utilities.

NOTE:
Lag, rolling, and EMA features were created in notebooks.
This file is kept for production-readiness.
"""

import pandas as pd

def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Placeholder for feature engineering logic.
    """
    df = df.copy()
    return df


if __name__ == "__main__":
    print("Feature engineering module loaded.")

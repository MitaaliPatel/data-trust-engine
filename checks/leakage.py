import pandas as pd
import numpy as np

def detect_leakage(df: pd.DataFrame, target_column: str):
    report = {}

    if target_column not in df.columns:
        report["error"] = "Target column not found"
        return report

    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    numeric_cols = [c for c in numeric_cols if c != target_column]

    correlations = df[numeric_cols + [target_column]].corr()[target_column].drop(target_column)

    suspicious_corr = correlations[abs(correlations) > 0.95]

    # Detect ID-like columns
    id_like_columns = []
    for col in df.columns:
        if df[col].nunique() == len(df):
            id_like_columns.append(col)

    report["highly_correlated_features"] = suspicious_corr.round(3).to_dict()
    report["id_like_columns"] = id_like_columns

    if len(suspicious_corr) > 0 or len(id_like_columns) > 0:
        report["leakage_risk"] = "HIGH"
    else:
        report["leakage_risk"] = "LOW"

    return report

import pandas as pd
import numpy as np

def analyze_outliers(df: pd.DataFrame):
    report = {}

    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    outlier_summary = {}
    severe_outlier_cols = []

    for col in numeric_cols:
        series = df[col].dropna()

        if series.nunique() < 5:
            continue  # skip low-variance columns (like binary target)

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outlier_ratio = ((series < lower_bound) | (series > upper_bound)).mean()

        outlier_summary[col] = round(outlier_ratio, 3)

        if outlier_ratio > 0.05:
            severe_outlier_cols.append(col)

    report["outlier_ratios"] = outlier_summary
    report["severe_outlier_columns"] = severe_outlier_cols

    if len(severe_outlier_cols) > 0:
        report["outlier_risk"] = "HIGH"
    else:
        report["outlier_risk"] = "LOW"

    return report

import pandas as pd

def analyze_missingness(df: pd.DataFrame):
    report = {}

    # 1. Overall missingness
    overall_missing = df.isnull().mean().mean()
    report["overall_missing_rate"] = round(overall_missing, 3)

    # 2. Column-wise missingness
    col_missing = df.isnull().mean()
    high_missing_cols = col_missing[col_missing > 0.4].index.tolist()

    report["high_missing_columns"] = high_missing_cols
    report["column_missing_rates"] = col_missing.round(3).to_dict()

    # 3. Rows with excessive missing values
    row_missing = df.isnull().mean(axis=1)
    suspicious_rows = (row_missing > 0.5).sum()

    report["rows_with_high_missingness"] = int(suspicious_rows)

    # 4. Heuristic risk flag
    if overall_missing > 0.2 or len(high_missing_cols) > 0:
        report["missingness_risk"] = "HIGH"
    else:
        report["missingness_risk"] = "LOW"

    return report

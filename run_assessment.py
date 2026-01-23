import pandas as pd
from checks.missingness import analyze_missingness
from checks.outliers import analyze_outliers
from checks.leakage import detect_leakage

def main():
    df = pd.read_csv("data/sample_data.csv")

    target_column = "loan_approved"

    missing_report = analyze_missingness(df)
    outlier_report = analyze_outliers(df)
    leakage_report = detect_leakage(df, target_column)

    print("\n=== Missingness Report ===")
    for k, v in missing_report.items():
        print(f"{k}: {v}")

    print("\n=== Outlier Report ===")
    for k, v in outlier_report.items():
        print(f"{k}: {v}")

    print("\n=== Leakage Report ===")
    for k, v in leakage_report.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()

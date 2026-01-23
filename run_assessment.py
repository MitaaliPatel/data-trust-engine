import sys
import pandas as pd
from checks.missingness import analyze_missingness
from checks.outliers import analyze_outliers
from checks.leakage import detect_leakage
from scoring.trust_score import calculate_trust_score

def main():
    if len(sys.argv) < 3:
        print("Usage: python run_assessment.py <csv_path> <target_column>")
        sys.exit(1)

    csv_path = sys.argv[1]
    target_column = sys.argv[2]

    df = pd.read_csv(csv_path)

    missing_report = analyze_missingness(df)
    outlier_report = analyze_outliers(df)
    leakage_report = detect_leakage(df, target_column)

    trust_score_report = calculate_trust_score(
        missing_report,
        outlier_report,
        leakage_report
    )

    print("\n=== Missingness Report ===")
    for k, v in missing_report.items():
        print(f"{k}: {v}")

    print("\n=== Outlier Report ===")
    for k, v in outlier_report.items():
        print(f"{k}: {v}")

    print("\n=== Leakage Report ===")
    for k, v in leakage_report.items():
        print(f"{k}: {v}")

    print("\n=== TRUST SCORE ===")
    for k, v in trust_score_report.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()

import pandas as pd
from checks.missingness import analyze_missingness

def main():
    df = pd.read_csv("data/sample_data.csv")
    missing_report = analyze_missingness(df)
    
    print("Missingness Report:")
    for k, v in missing_report.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()

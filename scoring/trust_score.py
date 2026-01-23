def calculate_trust_score(missing_report, outlier_report, leakage_report):
    score = 100
    penalties = {}

    # Missingness penalty
    if missing_report["missingness_risk"] == "HIGH":
        penalty = 20
        score -= penalty
        penalties["missingness"] = penalty
    else:
        penalties["missingness"] = 0

    # Outlier penalty
    if outlier_report["outlier_risk"] == "HIGH":
        penalty = 10
        score -= penalty
        penalties["outliers"] = penalty
    else:
        penalties["outliers"] = 0

    # Leakage penalty
    if leakage_report["leakage_risk"] == "HIGH":
        penalty = 25
        score -= penalty
        penalties["leakage"] = penalty
    else:
        penalties["leakage"] = 0

    score = max(score, 0)

    # Interpretation
    if score >= 80:
        verdict = "HIGH TRUST"
    elif score >= 60:
        verdict = "MODERATE TRUST"
    else:
        verdict = "LOW TRUST"

    return {
        "final_score": score,
        "verdict": verdict,
        "penalties": penalties
    }

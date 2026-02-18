def calculate_risk(findings):
    score = len(findings) * 25

    if score == 0:
        severity = "LOW"
    elif score <= 50:
        severity = "MEDIUM"
    elif score <= 75:
        severity = "HIGH"
    else:
        severity = "CRITICAL"

    return score, severity

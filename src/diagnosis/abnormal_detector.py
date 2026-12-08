# src/diagnosis/abnormal_detector.py

normal_ranges = {
    "Hemoglobin": [12, 16],
    "WBC": [4000, 11000],
    "Platelets": [150000, 450000]
}

def detect_abnormalities(data):
    alerts = {}
    risk_score = 0

    for test, value in data.items():
        if test in normal_ranges:
            low, high = normal_ranges[test]

            if value < low:
                alerts[test] = f"Low ({value})"
                risk_score += 2
            elif value > high:
                alerts[test] = f"High ({value})"
                risk_score += 2

            # Critical conditions
            if test == "Hemoglobin" and value < 8:
                risk_score += 3
            if test == "Platelets" and value < 100000:
                risk_score += 4
            if test == "WBC" and value > 15000:
                risk_score += 3

    priority = calculate_priority(risk_score)

    return alerts, risk_score, priority


def calculate_priority(score):
    if score >= 8:
        return "🔴 HIGH RISK – Immediate Doctor Review Required"
    elif score >= 4:
        return "🟡 MEDIUM RISK – Monitor Patient"
    else:
        return "🟢 LOW RISK – Stable"
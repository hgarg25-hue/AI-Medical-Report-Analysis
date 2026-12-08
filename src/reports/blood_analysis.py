def analyze_blood_report(data):
    alerts, suggestions = [], []
    for test, value in data.items():
        if test == "Hemoglobin" and (value < 12 or value > 16):
            alerts.append(f"{test}: Abnormal ({value})")
            suggestions.append("Possible anemia or dehydration.")
        elif test == "WBC" and (value < 4000 or value > 11000):
            alerts.append(f"{test}: Abnormal ({value})")
            suggestions.append("Possible infection or immune issue.")
        elif test == "Platelets" and (value < 150000 or value > 450000):
            alerts.append(f"{test}: Abnormal ({value})")
            suggestions.append("Possible clotting disorder.")
    return alerts, suggestions
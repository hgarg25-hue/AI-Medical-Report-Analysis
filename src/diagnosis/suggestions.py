def suggest_diagnosis(data, focus=None):
    suggestions = []

    # Hemoglobin logic
    if focus is None or focus == "Hemoglobin":
        if "Hemoglobin" in data and data["Hemoglobin"] < 12:
            suggestions.append("Possible Anemia")

    # WBC logic
    if focus is None or focus == "WBC":
        if "WBC" in data:
            if data["WBC"] > 20000:
                suggestions.append("Severe Infection / Leukemia Risk")
            elif data["WBC"] > 11000:
                suggestions.append("Possible Infection")
            elif data["WBC"] < 4000:
                suggestions.append("Possible Weak Immune System")

    # Platelets logic
    if focus is None or focus == "Platelets":
        if "Platelets" in data and data["Platelets"] < 150000:
            suggestions.append("Possible Dengue or Platelet Disorder")

    return suggestions
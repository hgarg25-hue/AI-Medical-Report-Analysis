import re

def extract_medical_values(text):
    data = {}

    patterns = {
        "Hemoglobin": r"(hb|hemoglobin)[^\d]{0,10}(\d+\.?\d*)",
        "WBC": r"(wbc)[^\d]{0,10}(\d+)",
        "Platelets": r"(platelet)[^\d]{0,10}(\d+)",
        "Glucose": r"(glucose|sugar)[^\d]{0,10}(\d+)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text.lower())
        if match:
            data[key] = float(match.group(2))

    return data
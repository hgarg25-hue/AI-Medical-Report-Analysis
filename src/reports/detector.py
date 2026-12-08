def detect_report_type(text):
    text_lower = text.lower()
    if any(word in text_lower for word in ["hemoglobin", "platelet", "wbc", "rbc", "glucose"]):
        return "blood"
    elif "x-ray" in text_lower or "radiologist" in text_lower or "impression" in text_lower:
        return "xray"
    elif "rx" in text_lower or "tablet" in text_lower or "prescription" in text_lower:
        return "prescription"
    else:
        return "unknown"
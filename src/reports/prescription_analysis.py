def analyze_prescription(text):
    suggestions = []
    if "fever" in text.lower() or "cold" in text.lower():
        suggestions.append("Likely viral infection — rest and hydration advised.")
    if "paracetamol" in text.lower():
        suggestions.append("Paracetamol prescribed — monitor temperature.")
    if "cetrizine" in text.lower():
        suggestions.append("Allergic symptoms — antihistamine in use.")
    return suggestions
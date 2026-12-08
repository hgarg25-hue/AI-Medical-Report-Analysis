def analyze_xray_report(text):
    findings = []
    if "pneumonitis" in text.lower():
        findings.append("Possible lung inflammation (Pneumonitis).")
    if "opacity" in text.lower() or "haziness" in text.lower():
        findings.append("Abnormal opacity — possible infection or fluid accumulation.")
    if "normal" in text.lower():
        findings.append("Mostly normal findings.")
    return findings

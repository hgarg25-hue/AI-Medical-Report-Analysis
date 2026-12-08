from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Image
from reportlab.lib.units import inch

def generate_pdf(patient_name, data, alerts, risk_score, priority, notes):

    doc = SimpleDocTemplate(f"{patient_name}_report.pdf")
    elements = []

    styles = getSampleStyleSheet()

    elements.append(Paragraph(f"<b>Patient:</b> {patient_name}", styles["Normal"]))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(f"<b>Risk Score:</b> {risk_score}/10", styles["Normal"]))
    elements.append(Paragraph(f"<b>Priority:</b> {priority}", styles["Normal"]))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph("<b>Test Results:</b>", styles["Normal"]))

    for k, v in data.items():
        elements.append(Paragraph(f"{k}: {v}", styles["Normal"]))

    elements.append(Spacer(1, 10))
    elements.append(Paragraph(f"<b>Doctor Notes:</b> {notes}", styles["Normal"]))

    doc.build(elements)

def generate_summary(data, alerts, suggestions):
    summary = "🩺 Patient Report Summary\n"
    summary += "-" * 40 + "\n"

    for k, v in data.items():
        status = "Normal"
        if isinstance(alerts, dict) and k in alerts:
            status = alerts[k]
        summary += f"{k}: {v} ({status})\n"

    summary += "\n🔔 Alerts:\n"
    if isinstance(alerts, dict):
        for k, msg in alerts.items():
            summary += f" - {k}: {msg}\n"
    else:
        for msg in alerts:
            summary += f" - {msg}\n"

    summary += "\n💡 Diagnosis Suggestions:\n"
    for s in suggestions:
        summary += f" - {s}\n"

    return summary

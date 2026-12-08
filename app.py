import streamlit as st
from PIL import Image
import numpy as np
import cv2
import pytesseract
import sqlite3
import pandas as pd
import re
import os
import datetime
import uuid

# ---------------- IMPORTS ----------------
from src.ocr.extraction import extract_text_from_pdf
from src.preprocessing.medical_parser import extract_medical_values
from src.reports.detector import detect_report_type
from src.reports.xray_analysis import analyze_xray_report
from src.reports.prescription_analysis import analyze_prescription
from src.diagnosis.abnormal_detector import detect_abnormalities
from src.diagnosis.suggestions import suggest_diagnosis
# from src.ui.admin import connect_db, load_model, admin_dashboard
from src.auth.auth import login, logout, connect_db

# ---------------- SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "username" not in st.session_state:
    st.session_state["username"] = ""
if "role" not in st.session_state:
    st.session_state["role"] = ""

# ---------------- LOGIN ----------------
if not st.session_state["logged_in"]:
    login()
    st.stop()
    
if "page" not in st.session_state:
    st.session_state["page"] = "dashboard"
    
# ---------------- SIDEBAR ----------------
st.sidebar.markdown("### 👤 User")

st.sidebar.success(f"{st.session_state['username']}")
st.sidebar.info(f"Role: {st.session_state['role']}")

st.sidebar.markdown("### ⚙️ Settings")

if st.sidebar.button("🔐 Change Password"):
    st.session_state["page"] = "change_password"

if st.sidebar.button("🚪 Logout"):
    logout()

# ---------------- ADMIN DASHBOARD ----------------
def admin_dashboard():
    st.title("👨‍💼 Admin Dashboard")

    conn = connect_db()
    c = conn.cursor()

    st.subheader("📝 Pending Doctor Requests")

    c.execute("""
        SELECT username, role, approved 
        FROM users 
        WHERE role='Doctor' AND approved=0
    """)
    users = c.fetchall()

    if users:
        for u in users:
            col1, col2, col3 = st.columns([3,1,1])

            col1.write(f"👤 {u[0]} | Role: {u[1]}")

            # ✅ Approve
            if col2.button("✅ Approve", key=f"approve_{u[0]}"):
                c.execute("UPDATE users SET approved=1 WHERE username=?", (u[0],))
                conn.commit()
                st.success(f"{u[0]} approved")
                st.rerun()

            # ✅ Delete
            if col3.button("❌ Delete", key=f"delete_{u[0]}"):
                c.execute("DELETE FROM users WHERE username=?", (u[0],))
                conn.commit()
                st.warning(f"{u[0]} deleted")
                st.rerun()
    else:
        st.info("No pending requests")

    # ---------------- ALL DOCTORS ----------------
    st.subheader("👨‍⚕️ All Doctors")

    c.execute("SELECT username, role, approved FROM users WHERE role='Doctor'")
    all_docs = c.fetchall()

    for u in all_docs:
        status = "✅ Approved" if u[2] == 1 else "⏳ Pending"
        st.write(f"👤 {u[0]} | {status}")

    conn.close()

# ---------------- ROLE ROUTING ----------------
if st.session_state["role"] == "Admin":
    admin_dashboard()
    st.stop()
    
def change_password_page():
    st.title("🔐 Change Password")

    st.markdown("### Update your password")

    # ✅ Username instead of old password
    username_input = st.text_input("Username")
    new_pass = st.text_input("New Password", type="password")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Update Password"):
            if not username_input or not new_pass:
                st.warning("⚠️ All fields are required")

            # ✅ Check username matches logged-in user
            elif username_input != st.session_state["username"]:
                st.error("❌ Username does not match logged-in user")

            else:
                import hashlib
                conn = connect_db()
                c = conn.cursor()

                new_hash = hashlib.sha256(new_pass.encode()).hexdigest()

                c.execute(
                    "UPDATE users SET password=? WHERE username=?",
                    (new_hash, username_input)
                )
                conn.commit()
                conn.close()

                st.success("✅ Password updated successfully")

    with col2:
        if st.button("⬅️ Back"):
            st.session_state["page"] = "dashboard"

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("reports.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient TEXT,
            report_type TEXT,
            data TEXT,
            notes TEXT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_report(patient, report_type, data, notes):
    conn = sqlite3.connect("reports.db")
    c = conn.cursor()

    c.execute("""
        INSERT INTO reports (patient, report_type, data, notes)
        VALUES (?, ?, ?, ?)
    """, (patient, report_type, str(data), notes))

    conn.commit()
    conn.close()

def get_patient_history(patient):
    conn = sqlite3.connect("reports.db")
    c = conn.cursor()

    c.execute("SELECT * FROM reports WHERE patient=?", (patient,))
    data = c.fetchall()

    conn.close()
    return data

init_db()

# ---------------- EXTRACTION ----------------
def extract_prescription_data(text):
    text_lower = text.lower()

    medicines = re.findall(r"(paracetamol|crocin|dolo|ibuprofen|cetrizine)", text_lower)
    dosage = re.findall(r"(\d+\s?(mg|ml|tablet))", text_lower)

    symptoms = []
    if "fever" in text_lower:
        symptoms.append("Fever")
    if "cold" in text_lower:
        symptoms.append("Cold")

    return {
        "Medicines": list(set(medicines)),
        "Dosage": [d[0] for d in dosage],
        "Symptoms": symptoms
    }

def extract_xray_data(text):
    text_lower = text.lower()

    return {
        "Findings": ["Opacity"] if "opacity" in text_lower else [],
        "Organs": ["Lungs"] if "lung" in text_lower else [],
        "Impression": ["Present"] if "impression" in text_lower else []
    }

# ---------------- UI ----------------
st.title("🩺 AI Medical Report Analysis")

# ---------------- PAGE ROUTING ----------------
if st.session_state["page"] == "change_password":
    change_password_page()
    st.stop()

input_type = st.selectbox("Choose input source", ["Select", "Camera", "File Upload"])

report_type = st.selectbox("Select Report Type", ["Select", "Blood", "X-Ray", "Prescription"])

if input_type == "Select" or report_type == "Select":
    st.warning("⚠️ Please select required fields")
    st.stop()

# Doctor input
patient_name = st.text_input("👤 Patient Name")
doctor_notes = st.text_area("📝 Doctor Remarks")

if input_type == "Select":
    st.warning("Select input type")
    st.stop()
    
# ---------------- PRIORITY COMPARISON ----------------
def calculate_priority(report_type, data, alerts, suggestions):

    score = 0

    # BLOOD REPORT
    if report_type == "blood":

        hb = float(data.get("Hemoglobin", 15))
        wbc = float(data.get("WBC", 7000))
        platelets = float(data.get("Platelets", 200000))

        # Hemoglobin
        if hb < 6:
            score += 60
        elif hb < 8:
            score += 40
        elif hb < 11:
            score += 20

        # WBC
        if wbc > 25000:
            score += 50
        elif wbc > 15000:
            score += 30

        # Platelets
        if platelets < 50000:
            score += 60
        elif platelets < 100000:
            score += 40

        # Multiple abnormalities
        abnormal_count = len(alerts)

        if abnormal_count >= 3:
            score += 30

    # XRAY REPORT
    elif report_type == "xray":

        findings_text = " ".join(suggestions).lower()

        if "opacity" in findings_text:
            score += 40

        if "infection" in findings_text:
            score += 30

        if "fracture" in findings_text:
            score += 50

    # PRESCRIPTION
    elif report_type == "prescription":

        suggestion_text = " ".join(suggestions).lower()

        if "emergency" in suggestion_text:
            score += 50

        if "severe" in suggestion_text:
            score += 40

        if "fever" in suggestion_text:
            score += 15

    return score

# ---------------- MAIN FUNCTION ----------------
# Create fresh patient ID for every new report
st.session_state["patient_id"] = str(uuid.uuid4())[:8]
def process_report_text(text, patient_name, doctor_notes, parameter_filter):
     
    st.session_state["alerts"] = {}
    st.session_state["suggestions"] = []
     
    report_type = detect_report_type(text)
    st.info(f"Detected: {report_type.upper()}")
    
    st.subheader("📝 Extracted Text")
    st.text_area("OCR Output", text, height=200)

    data = {}

    # ================= BLOOD =================
    if report_type == "blood":
        data = extract_medical_values(text)

        alerts = detect_abnormalities(data)
        suggestions = suggest_diagnosis(data)
        
        st.session_state["data"] = data
        st.session_state["alerts"] = alerts
        st.session_state["suggestions"] = suggestions

        st.subheader("🧪 Values")
        st.json(data)

        st.subheader("🚨 Alerts")
        st.json(alerts)

        st.subheader("💡 Suggestions")
        if suggestions:
            for s in suggestions:
                st.write(f"- {s}")
        else:
            st.write("No major issues detected")

    # ================= PRESCRIPTION =================
    elif report_type == "prescription":

        data = extract_prescription_data(text)
        suggestions = analyze_prescription(text)
        
        st.session_state["data"] = data
        st.session_state["alerts"] = {}
        st.session_state["suggestions"] = suggestions

        st.subheader("💊 Prescription Summary")
        st.markdown("---")

        st.markdown("### 💊 Medicines")
        for m in data["Medicines"] or ["None"]:
            st.write(f"- {m}")

        st.markdown("### 📏 Dosage")
        for d in data["Dosage"] or ["None"]:
            st.write(f"- {d}")

        st.markdown("### 🤒 Symptoms")
        for s in data["Symptoms"] or ["None"]:
            st.write(f"- {s}")

        st.markdown("### 💡 Suggestions")
        for s in suggestions or ["No suggestions"]:
            st.write(f"- {s}")

    # ================= XRAY =================
    elif report_type == "xray":

        data = extract_xray_data(text)
        findings = analyze_xray_report(text)
        
        st.session_state["data"] = data
        st.session_state["alerts"] = {}
        st.session_state["suggestions"] = findings
        
        st.subheader("🩻 X-ray Summary")
        st.markdown("---")

        st.markdown("### 🔍 Findings")
        for f in data["Findings"] or ["None"]:
            st.write(f"- {f}")

        st.markdown("### 🫁 Organs")
        for o in data["Organs"] or ["None"]:
            st.write(f"- {o}")

        st.markdown("### 🧠 Impression")
        for i in data["Impression"] or ["None"]:
            st.write(f"- {i}")

        st.markdown("### 🚨 Analysis")
        for f in findings or ["No abnormal findings"]:
            st.write(f"- {f}")

    # ---------------- SAVE SESSION DATA ----------------
    st.session_state["data"] = data
    st.session_state["report_type"] = report_type

    # ---------------- CREATE PATIENT ID ----------------
    if "patient_id" not in st.session_state:
        st.session_state["patient_id"] = str(uuid.uuid4())[:8]

    patient_id = st.session_state["patient_id"]

    # ---------------- CALCULATE PRIORITY ----------------
    priority_score = calculate_priority(
        report_type,
        data,
        st.session_state.get("alerts", {}),
        st.session_state.get("suggestions", [])
    )

    # ---------------- STORE PATIENT ----------------
    patient_info = {
        "Patient ID": patient_id,
        "Patient Name": patient_name if patient_name else "Unknown",
        "Report Type": report_type.upper(),
        "Priority Score": priority_score,
        "Time": datetime.datetime.now().strftime("%H:%M:%S")
    }

    # Prevent duplicates
    exists = False

    for p in st.session_state["patient_queue"]:
        if p["Patient ID"] == patient_id:
            exists = True
            break

    if not exists:
        st.session_state["patient_queue"].append(patient_info)

    # ---------------- SHOW PRIORITY ----------------
    st.subheader("🚨 Patient Priority")

    st.metric("Priority Score", priority_score)

    if priority_score >= 70:
        st.error("🔴 ATTEND IMMEDIATELY")

    elif priority_score >= 40:
        st.warning("🟠 HIGH PRIORITY")

    else:
        st.success("🟢 NORMAL")
        
# ---------------- PATIENT PRIORITY QUEUE ----------------
if "patient_queue" not in st.session_state:
    st.session_state["patient_queue"] = []

# ---------------- INPUT HANDLING ----------------
text = ""

if input_type == "Camera":
    img = st.camera_input("Capture")

    if img:
        image = Image.open(img)
        gray = cv2.cvtColor(np.array(image), cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)

elif input_type == "File Upload":
    file = st.file_uploader("Upload", ["pdf", "jpg", "png", "jpeg"])

    if file:
        if file.type == "application/pdf":
            with open("temp.pdf", "wb") as f:
                f.write(file.getbuffer())
            text = extract_text_from_pdf("temp.pdf")
        else:
            image = Image.open(file)
            st.image(image)
            gray = cv2.cvtColor(np.array(image), cv2.COLOR_BGR2GRAY)
            text = pytesseract.image_to_string(gray)

# ---------------- PROCESS ----------------
if text.strip():

    if not patient_name.strip():
        st.warning("⚠️ Enter Patient Name First")
        st.stop()

    process_report_text(
        text,
        patient_name,
        doctor_notes,
        None
    )

def save_report(username, patient_name, data, alerts, suggestions, doctor_notes):
    import os, datetime, uuid

    folder = os.path.join("saved_reports", username)
    os.makedirs(folder, exist_ok=True)

    patient_id = st.session_state["patient_id"]
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

    clean_name = patient_name.replace(" ", "_")
    filename = f"{clean_name}_{patient_id}_{timestamp}.txt"

    file_path = os.path.join(folder, filename)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write("🩺 Medical Report\n")
        f.write("=" * 45 + "\n\n")

        f.write(f"Patient Name: {patient_name}\n")
        f.write(f"Patient ID: {patient_id}\n")
        f.write(f"Doctor: {username}\n")
        f.write(f"Date: {timestamp}\n\n")

        # ✅ Doctor Remarks
        f.write("📝 Doctor Remarks:\n")
        f.write(doctor_notes if doctor_notes else "No remarks provided")
        f.write("\n\n")

        # ✅ Extracted Values
        f.write("🧪 Extracted Values:\n")
        for k, v in data.items():
            f.write(f"{k}: {v}\n")

        # ✅ Alerts
        f.write("\n🚨 Alerts:\n")
        if alerts:
            if isinstance(alerts, dict):
                for k, v in alerts.items():
                    f.write(f"{k}: {v}\n")
            else:
                for a in alerts:
                    f.write(f"- {a}\n")
        else:
            f.write("No abnormalities\n")

        # ✅ Suggestions
        f.write("\n💡 Suggestions:\n")
        if suggestions:
            for s in suggestions:
                f.write(f"- {s}\n")
        else:
            f.write("No suggestions\n")

    return file_path, patient_id

# ---------------- SAVE ----------------
if st.button("💾 Save Report"):
    if patient_name.strip() == "":
        st.warning("⚠️ Enter patient name")

    elif "data" not in st.session_state:
        st.warning("⚠️ No report processed")

    else:
        file_path, patient_id = save_report(
            st.session_state["username"],
            patient_name,
            st.session_state.get("data", {}),
            st.session_state.get("alerts", {}),
            st.session_state.get("suggestions", []),
            doctor_notes   # ✅ ADD THIS
        )

        st.success(
            f"✅ Report saved for patient '{patient_name}' "
            f"(ID: {patient_id})\n {file_path}"
        )

# ---------------- HISTORY ----------------
if st.button("📊 Show History"):
    history = get_patient_history(patient_name)

    if history:
        df = pd.DataFrame(history, columns=["ID","Patient","Type","Data","Notes","Date"])
        st.dataframe(df)
    else:
        st.warning("No history found")
        
# ---------------- PATIENT COMPARISON ----------------
if st.button("🗑 Clear Queue"):
    st.session_state["patient_queue"] = []
    st.rerun()
st.subheader("🏥 Patient Priority Queue")

if st.session_state["patient_queue"]:

    queue_df = pd.DataFrame(st.session_state["patient_queue"])

    queue_df = queue_df.sort_values(
        by="Priority Score",
        ascending=False
    )

    st.dataframe(queue_df)

    top_patient = queue_df.iloc[0]

    st.error(
        f"🚑 Attend First: "
        f"{top_patient['Patient Name']} "
        f"(ID: {top_patient['Patient ID']}) "
        f"| Score: {top_patient['Priority Score']}"
    )
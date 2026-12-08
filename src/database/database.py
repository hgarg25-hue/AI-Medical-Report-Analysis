import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("medical.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        hemoglobin REAL,
        wbc REAL,
        platelets REAL,
        risk_score INTEGER,
        doctor_notes TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_report(patient_name, data, risk_score, notes):
    init_db()
    if not patient_name:
        patient_name = "Unknown"
    conn = sqlite3.connect("medical.db")
    c = conn.cursor()

    c.execute("""
    INSERT INTO reports (patient_name, hemoglobin, wbc, platelets, risk_score, doctor_notes, date)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        patient_name,
        data.get("Hemoglobin"),
        data.get("WBC"),
        data.get("Platelets"),
        risk_score,
        notes,
        datetime.now().strftime("%Y-%m-%d")
    ))

    conn.commit()
    conn.close()


def get_patient_history(patient_name):
    conn = sqlite3.connect("medical.db")
    c = conn.cursor()

    c.execute("SELECT * FROM reports WHERE patient_name=? ORDER BY date ASC", (patient_name,))
    rows = c.fetchall()
    conn.close()
    return rows
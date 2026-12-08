import streamlit as st
import sqlite3

# ML imports
from src.ml.model_evaluation import evaluate_model, predict_with_confidence
import joblib
import os

# ---------------- DB ----------------
def connect_db():
    return sqlite3.connect("users.db", check_same_thread=False)

# ---------------- LOAD MODEL ----------------
def load_model():
    try:
        BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        model_path = os.path.join(BASE_DIR, "models", "disease_model.pkl")
        return joblib.load(model_path)
    except:
        return None

# ---------------- ADMIN DASHBOARD ----------------
def admin_dashboard():
    st.title("👨‍💼 Admin Dashboard")

    conn = connect_db()
    c = conn.cursor()

    # ================= DOCTOR APPROVAL =================
    st.subheader("🧑‍⚕️ Doctor Approval")

    c.execute("SELECT username FROM users WHERE role='Doctor' AND approved=0")
    pending = c.fetchall()

    if pending:
        for user in pending:
            col1, col2 = st.columns([3,1])
            col1.write(user[0])

            if col2.button("Approve", key=user[0]):
                c.execute("UPDATE users SET approved=1 WHERE username=?", (user[0],))
                conn.commit()
                st.success(f"{user[0]} approved")
                st.rerun()
    else:
        st.info("No pending requests")

    # ================= VIEW USERS =================
    st.subheader("👥 All Users")

    c.execute("SELECT username, role FROM users")
    users = c.fetchall()

    for u in users:
        st.write(f"👤 {u[0]} ({u[1]})")

    # ================= ML EVALUATION =================
    st.subheader("📊 Model Evaluation")

    if st.button("Evaluate ML Model"):
        try:
            accuracy, report = evaluate_model()
            st.metric("📈 Accuracy", f"{accuracy * 100:.2f}%")

            with st.expander("📄 Report"):
                st.text(report)

        except Exception as e:
            st.error("❌ Model loading failed")
            st.code(str(e))

    # ================= TEST PREDICTION =================
    st.subheader("🧪 Test Disease Prediction")

    if st.button("Run Test Prediction"):
        model = load_model()

        if model is None:
            st.error("❌ Model not found. Train model first.")
        else:
            prediction, confidence = predict_with_confidence(
                model,
                [10, 15000, 180]  # Hb, WBC, Glucose
            )

            st.success(f"Prediction: {prediction}")
            st.info(f"Confidence: {confidence:.2f}%")

    conn.close()
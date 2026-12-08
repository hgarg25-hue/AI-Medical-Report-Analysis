import streamlit as st
import sqlite3
import hashlib

# ---------------- DB ----------------
def connect_db():
    return sqlite3.connect("users.db", check_same_thread=False)

def init_users():
    conn = connect_db()
    c = conn.cursor()

    # USERS TABLE
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT,
            role TEXT,
            approved INTEGER DEFAULT 0
        )
    """)

    # DEFAULT ADMIN
    admin_pass = hashlib.sha256("admin123".encode()).hexdigest()

    c.execute("""
        INSERT OR IGNORE INTO users VALUES (?, ?, ?, ?)
    """, ("admin", admin_pass, "Admin", 1))

    conn.commit()
    conn.close()

init_users()

# ---------------- LOGIN + REGISTER ----------------
def login():

    if "auth_mode" not in st.session_state:
        st.session_state["auth_mode"] = "login"

    st.markdown("## 🔐 Authentication")

    col1, col2 = st.columns(2)

    if col1.button("🔐 Login"):
        st.session_state["auth_mode"] = "login"

    if col2.button("📝 Register"):
        st.session_state["auth_mode"] = "register"

    st.divider()

    # -------- LOGIN --------
    if st.session_state["auth_mode"] == "login":

        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login Now"):

            conn = connect_db()
            c = conn.cursor()

            hashed = hashlib.sha256(password.encode()).hexdigest()

            c.execute(
                "SELECT role, approved FROM users WHERE username=? AND password=?",
                (username, hashed)
            )
            result = c.fetchone()

            if result:
                role, approved = result

                if role == "Doctor" and approved == 0:
                    st.warning("⏳ Waiting for admin approval")
                    return

                st.session_state["logged_in"] = True
                st.session_state["username"] = username
                st.session_state["role"] = role

                st.success("Login successful")
                st.rerun()
            else:
                st.error("Invalid credentials")

            conn.close()

    # -------- REGISTER --------
    elif st.session_state["auth_mode"] == "register":

        new_user = st.text_input("New Username", key="reg_user")
        new_pass = st.text_input("New Password", type="password", key="reg_pass")

        if st.button("Register Now"):

            conn = connect_db()
            c = conn.cursor()

            hashed = hashlib.sha256(new_pass.encode()).hexdigest()

            try:
                c.execute(
                    "INSERT INTO users VALUES (?, ?, ?, ?)",
                    (new_user, hashed, "Doctor", 0)
                )
                conn.commit()
                st.success("Registered! Wait for admin approval")
            except:
                st.error("Username exists")

            conn.close()

# ---------------- LOGOUT ----------------
def logout():
    st.session_state.clear()
    st.rerun()
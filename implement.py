import streamlit as st
import sqlite3
import pandas as pd
import time
import matplotlib.pyplot as plt

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Hospital Operations Portal",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown("""
    <style>
    .main { background-color: #f4f6f9; }
    h1, h2, h3 { color: #2c3e50; }
    .stButton>button { border-radius: 8px; font-weight: bold; }
    .stMetric { background-color: #ffffff; padding: 15px;
                border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# DATABASE FUNCTIONS
# ==========================================
def init_db():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient TEXT,
        start INTEGER,
        end INTEGER
    )
    """)
    conn.commit()
    conn.close()

def get_data():
    conn = sqlite3.connect("hospital.db")
    df = pd.read_sql_query(
        "SELECT id as ID, patient as 'Patient Name', start as 'Start Time', end as 'End Time' FROM appointments",
        conn
    )
    conn.close()
    return df

def add_appointment_to_db(patient, start, end):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO appointments (patient, start, end) VALUES (?, ?, ?)",
        (patient, start, end)
    )
    conn.commit()
    conn.close()

init_db()

# ==========================================
# LOGIN SESSION STATE
# ==========================================
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# ==========================================
# LOGIN PAGE
# ==========================================
if not st.session_state.authenticated:

    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        st.markdown("<h1 style='text-align:center;color:#3498db;'>🏥 MediCore Portal</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center;color:gray;'>Secure Staff Login</p>", unsafe_allow_html=True)

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Secure Login", use_container_width=True)

            if submit:
                if username == "admin" and password == "1234":
                    st.success("Authentication successful!")
                    time.sleep(1)
                    st.session_state.authenticated = True
                    st.rerun()
                else:
                    st.error("Invalid credentials.")

# ==========================================
# MAIN DASHBOARD
# ==========================================
else:

    with st.sidebar:
        st.title("Admin Menu")
        st.write("Welcome back, **Dr. Admin**")
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.authenticated = False
            st.rerun()

    st.title("🏥 Hospital Appointment Operations")
    df = get_data()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Appointments", len(df))
    col2.metric("Facility Status", "Active")
    col3.metric("System Health", "Optimal")

    st.write("---")

    tab1, tab2, tab3 = st.tabs(["📊 Live Schedule", "➕ Add Patient", "⚡ AI Optimizer"])

    # ==========================================
    # TAB 1 - LIVE DATA
    # ==========================================
    with tab1:
        if df.empty:
            st.info("No appointments scheduled.")
        else:
            st.dataframe(df, use_container_width=True, hide_index=True)

    # ==========================================
    # TAB 2 - ADD APPOINTMENT
    # ==========================================
    with tab2:
        with st.form("add_appt_form", clear_on_submit=True):
            col_a, col_b, col_c = st.columns([2, 1, 1])
            with col_a:
                p_name = st.text_input("Patient Name")
            with col_b:
                s_time = st.number_input("Start Time", 0, 23, 9)
            with col_c:
                e_time = st.number_input("End Time", 1, 24, 10)

            submitted = st.form_submit_button("💾 Save Appointment")

            if submitted:
                if not p_name.strip():
                    st.error("Patient name cannot be empty.")
                elif s_time >= e_time:
                    st.error("Start time must be before End time.")
                else:
                    add_appointment_to_db(p_name, s_time, e_time)
                    st.success("Appointment Added Successfully!")
                    time.sleep(0.5)
                    st.rerun()

    # ==========================================
    # TAB 3 - GREEDY OPTIMIZER
    # ==========================================
    with tab3:

        st.subheader("Greedy Activity Selection Algorithm")

        # Demo Data Button
        if st.button("📥 Insert Demo Data"):
            demo_data = [
                ("Riya Sharma", 9, 11),
                ("Aman Verma", 10, 12),
                ("Priya Singh", 11, 13),
                ("Rahul Mehta", 12, 14),
                ("Sneha Kapoor", 13, 15),
                ("Arjun Nair", 14, 16),
                ("Meera Das", 15, 17),
            ]
            for name, start, end in demo_data:
                add_appointment_to_db(name, start, end)
            st.success("Demo data inserted!")
            st.rerun()

        if st.button("🚀 Run Optimizer"):

            if df.empty:
                st.warning("No data available.")
            else:
                data = list(df.itertuples(index=False, name=None))
                data.sort(key=lambda x: x[3])  # Sort by End Time

                selected = [data[0]]
                last_end = data[0][3]

                for i in range(1, len(data)):
                    if data[i][2] >= last_end:
                        selected.append(data[i])
                        last_end = data[i][3]

                opt_df = pd.DataFrame(
                    selected,
                    columns=["ID", "Patient Name", "Start Time", "End Time"]
                )

                # Metrics
                total_before = len(df)
                total_after = len(opt_df)

                total_hours_after = (opt_df["End Time"] - opt_df["Start Time"]).sum()

                st.success(f"Optimized from {total_before} → {total_after} appointments")

                c1, c2, c3 = st.columns(3)
                c1.metric("Before Optimization", total_before)
                c2.metric("After Optimization", total_after)
                c3.metric("Total Scheduled Hours", total_hours_after)

                st.write("---")

                st.subheader("Optimized Appointment Table")
                st.dataframe(opt_df, use_container_width=True, hide_index=True)

                # Timeline Graph
                st.subheader("📈 Optimized Timeline Visualization")
                fig, ax = plt.subplots(figsize=(10, 5))

                for i, row in opt_df.iterrows():
                    ax.barh(
                        row["Patient Name"],
                        row["End Time"] - row["Start Time"],
                        left=row["Start Time"]
                    )

                ax.set_xlim(0, 24)
                ax.set_xlabel("Time (24 Hour Format)")
                ax.set_ylabel("Patients")
                ax.set_title("Non-Overlapping Optimized Schedule")
                ax.grid(True, linestyle="--", alpha=0.5)

                plt.tight_layout()
                st.pyplot(fig)

                # Comparison Graph
                st.subheader("📊 Before vs After Comparison")
                fig2, ax2 = plt.subplots()
                ax2.bar(["Before", "After"], [total_before, total_after])
                ax2.set_ylabel("Number of Appointments")
                ax2.set_title("Optimization Impact")
                st.pyplot(fig2)
import streamlit as st
import datetime as dt
import requests

st.set_page_config(
    page_title="Frontera Hospital — Receptionist Portal",
    page_icon="🏥",
    layout="centered",
)

st.title("🏥 Frontera Hospital — AI Receptionist Portal")
st.caption("Admin dashboard for managing voice-agent-booked appointments.")

base_url = st.text_input(
    "Backend URL",
    "http://localhost:4444"
).rstrip("/")

# =========================================================
# Schedule Appointment
# =========================================================

st.header("📅 Schedule Appointment")

patient_name = st.text_input("Patient name")
reason = st.text_input("Reason for visit")

start_date = st.date_input(
    "Date",
    value=dt.date.today() + dt.timedelta(days=1)
)

start_time = st.time_input(
    "Time",
    value=dt.time(9, 0)
)

if st.button("Schedule", type="primary"):

    start_dt = dt.datetime.combine(start_date, start_time)

    payload = {
        "patient_name": patient_name.strip(),
        "reason": reason.strip() or None,
        "start_time": start_dt.isoformat()
    }

    try:
        resp = requests.post(
            f"{base_url}/schedule_appointment/",
            json=payload,
            timeout=10
        )
        resp.raise_for_status()
        st.success("Appointment scheduled successfully.")

    except requests.RequestException as exc:
        st.error(f"Schedule failed: {exc}")

# =========================================================
# Cancel Appointment
# =========================================================

st.divider()
st.header("❌ Cancel Appointment")

cancel_name = st.text_input(
    "Patient name to cancel",
    key="cancel_name"
)

cancel_date = st.date_input(
    "Date to cancel",
    key="cancel_date",
    value=dt.date.today()
)

if st.button("Cancel appointments"):

    payload = {
        "patient_name": cancel_name.strip(),
        "date": cancel_date.isoformat()
    }

    try:
        resp = requests.post(
            f"{base_url}/cancel_appointment/",
            json=payload,
            timeout=10
        )
        resp.raise_for_status()
        data = resp.json()
        st.success(f"Canceled {data.get('canceled_count', 0)} appointment(s).")

    except requests.HTTPError:
        st.error(resp.text)

    except requests.RequestException as exc:
        st.error(f"Cancel failed: {exc}")

# =========================================================
# List Appointments
# =========================================================

st.divider()
st.header("🔍 Check Appointments")

appointments_date = st.date_input(
    "Date to check",
    key="check_appointment_date",
    value=dt.date.today()
)

if st.button("Check appointments"):

    payload = {"date": appointments_date.isoformat()}

    try:
        resp = requests.post(
            f"{base_url}/list_appointments/",
            json=payload,
            timeout=10
        )
        resp.raise_for_status()
        appointments = resp.json()

        if appointments:
            st.dataframe(
                appointments,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No appointments found for this date.")

    except requests.HTTPError:
        st.error(resp.text)

    except requests.RequestException as exc:
        st.warning(f"Could not load appointments: {exc}")

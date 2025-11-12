import streamlit as st
import requests

st.set_page_config(page_title="Appointment Scheduling Agent", page_icon="🩺")

st.title("🩺 Appointment Scheduling Agent")

base_url = "http://127.0.0.1:8000/api/calendly"

st.subheader("🔍 Check Doctor Availability")

date = st.date_input("Select date")
appointment_type = st.selectbox(
    "Appointment type", ["consultation", "followup", "physical", "specialist"]
)

if st.button("Check Availability"):
    with st.spinner("Fetching available slots..."):
        res = requests.get(
            f"{base_url}/availability",
            params={"date": date.strftime("%Y-%m-%d"), "appointment_type": appointment_type},
        )
        if res.status_code == 200:
            data = res.json()
            slots = [s for s in data["available_slots"] if s["available"]]
            if slots:
                st.success(f"Available slots for {data['date']}:")
                slot = st.radio(
                    "Select a slot to book",
                    [f"{s['start_time']} - {s['end_time']}" for s in slots],
                )
                st.session_state["slot"] = slot
            else:
                st.warning("No available slots for this date.")
        else:
            st.error("Failed to fetch availability.")

st.divider()
st.subheader("📅 Book Appointment")

if "slot" in st.session_state:
    st.info(f"Selected slot: {st.session_state['slot']}")

name = st.text_input("Patient Name")
email = st.text_input("Email")
phone = st.text_input("Phone")
reason = st.text_area("Reason for Visit")

if st.button("Book Appointment"):
    if not all([name, email, phone, "slot" in st.session_state]):
        st.warning("Please fill all details and select a slot.")
    else:
        slot_time = st.session_state["slot"].split(" - ")[0]
        payload = {
            "appointment_type": appointment_type,
            "date": date.strftime("%Y-%m-%d"),
            "start_time": slot_time,
            "patient": {"name": name, "email": email, "phone": phone},
            "reason": reason,
        }
        with st.spinner("Booking appointment..."):
            res = requests.post(f"{base_url}/book", json=payload)
            if res.status_code == 201:
                data = res.json()
                st.success(f"✅ Booking Confirmed! Confirmation Code: {data['confirmation_code']}")
                st.json(data["details"])
            else:
                st.error(f"❌ Failed to book: {res.json().get('detail')}")

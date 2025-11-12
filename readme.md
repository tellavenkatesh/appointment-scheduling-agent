Appointment Scheduling Agent — Calendly Integration (Core Feature)
Developer

Name: Venkateswarao Tella
Submission Type: Core Feature Implementation – Calendly Integration
Stack: Python, FastAPI, Streamlit, Pydantic, JSON-based Data Store

Overview

This project implements the Calendly Integration module for the Lyzr Appointment Scheduling Agent Assignment.
It provides complete backend and frontend functionality for:

Checking available appointment slots

Booking new appointments

Handling conflicts, buffer time, and timezones

Interactive web UI for end-to-end demo

The implementation is designed so the conversational AI agent can use these APIs to power smart scheduling and booking workflows.

Features Implemented

✅ Core Feature: Calendly Integration (fully functional)
✅ APIs:

/api/calendly/availability – Fetch available slots

/api/calendly/book – Book an appointment
✅ Logic Includes:

Variable appointment durations (15, 30, 45, 60 min)

Buffer times between appointments

No double booking

JSON-based in-memory database
✅ UI: Streamlit interface for checking availability & booking
✅ Tested With: Postman and Streamlit live demo

🏗️ Architecture
User (Streamlit UI / Postman)
        │
        ▼
  ┌──────────────────────────┐
  │      FastAPI Server      │
  │  /api/calendly/          │
  ├────────────┬─────────────┤
  │ availability│book         │
  │             │             │
  ▼             ▼             ▼
availability_tool.py   booking_tool.py
       │                     │
       ▼                     ▼
    doctor_schedule.json (data store)

🚀 Setup & Run Instructions
1️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate       # or venv\Scripts\activate (Windows)

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run FastAPI Backend
uvicorn backend.main:app --reload --port 8000


Server starts at:
👉 http://127.0.0.1:8000

🧠 API Endpoints
🩹 GET /api/calendly/availability

Fetch available slots for a date and appointment type.

Example:

GET http://127.0.0.1:8000/api/calendly/availability?date=2024-01-17&appointment_type=consultation


Response:

{
  "date": "2024-01-17",
  "appointment_type": "consultation",
  "available_slots": [
    {"start_time": "09:00", "end_time": "09:30", "available": true},
    {"start_time": "09:15", "end_time": "09:45", "available": true},
    {"start_time": "15:30", "end_time": "16:00", "available": false}
  ]
}

🗓️ POST /api/calendly/book

Book an appointment slot.

Request:

{
  "appointment_type": "consultation",
  "date": "2024-01-17",
  "start_time": "10:00",
  "patient": {
    "name": "Alice Smith",
    "email": "alice@example.com",
    "phone": "+1-555-0100"
  },
  "reason": "General checkup"
}


Response:

{
  "booking_id": "APPT-3f9a1b6d",
  "status": "confirmed",
  "confirmation_code": "AB12CD",
  "details": {...}
}

🧪 Testing With Postman

GET /api/calendly/availability → Verify available slots.

POST /api/calendly/book → Book an appointment.

POST same slot again → Returns 400 conflict error.

✅ Expected Errors:

{"detail": "Slot already booked"}


Add screenshots (optional):

screenshots/
  availability.png
  booking_success.png
  booking_conflict.png

🎨 Streamlit Frontend (UI)

A lightweight web app for checking and booking appointments.

Run Streamlit UI:
streamlit run ui_app.py

Opens in browser:

👉 http://localhost:8501

🖥️ UI Flow:

Select date & appointment type.

Click “Check Availability”.

Choose a time slot.

Enter patient details.

Click “Book Appointment” → see confirmation & booking code.

Sample Confirmation Message:

✅ Booking Confirmed! Confirmation Code: X2A8LQ

🧾 Data File

All data is stored in a local file:

data/doctor_schedule.json


You can edit:

Doctor info (timezone, buffer time)

Working hours (Mon–Fri)

Existing appointments

🤖 Agent Capabilities (Supported Through This Module)

While this project focuses on Calendly Integration, it enables the following agent behaviors:

Understands booking intent via APIs

Retrieves availability slots dynamically

Creates confirmed appointments with booking ID

Prevents double booking and respects buffer times

Can be connected to a future conversational layer for full automation

💬 Sample Conversation (Future Agent Integration)
👩 User: I’d like to book a consultation with Dr. A tomorrow.
🤖 Agent: Sure! Checking available slots...
🤖 Agent: I found these — 09:00, 09:30, 10:00. Which one do you prefer?
👩 User: 10:00 works.
🤖 Agent: Great! Booking your appointment...
🤖 Agent: Done ✅ — Confirmation code is X2A8LQ.

📦 Project Structure
appointment-scheduling-agent/
├── backend/
│   ├── main.py
│   ├── api/
│   │   └── calendly_integration.py
│   ├── tools/
│   │   ├── availability_tool.py
│   │   └── booking_tool.py
│   └── models/
│       └── schemas.py
├── data/
│   └── doctor_schedule.json
├── ui_app.py
├── requirements.txt
├── README.md




🏁 Conclusion

This implementation delivers a complete Calendly Integration Core Feature that satisfies backend scheduling and booking capabilities for the Appointment Scheduling Agent.
It can be seamlessly extended with FAQ, RAG, and conversational logic to fulfill all agent capabilities.

Would you like me to generate a zip-ready project structure summary (tree + file list) you can copy-paste into a folder before submission? It’ll help ensure you don’t miss any file while zipping.
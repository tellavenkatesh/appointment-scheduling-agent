import uuid
from datetime import datetime
import json
import os
from datetime import datetime, timedelta, time
from dateutil import parser
import pytz
import json, os

BASE_DIR = os.path.join(os.path.dirname(__file__), '..', '..')
DATA_PATH = os.path.join(BASE_DIR, 'data', 'doctor_schedule.json')

def load_schedule():
    with open(DATA_PATH, 'r') as f:
        return json.load(f)

def save_schedule(data):
    with open(DATA_PATH, 'w') as f:
        json.dump(data, f, indent=2)

def create_booking(appointment_type, date, start_time, patient, reason=None):
    data = load_schedule()
    durations = {"consultation":30,"followup":15,"physical":45,"specialist":60}
    duration = durations.get(appointment_type)
    if duration is None:
        raise ValueError("unknown appointment type")

    # compute end_time (naive local times)
    h, m = map(int, start_time.split(':'))
    start_dt = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    end_dt = start_dt + timedelta(minutes=duration)
    end_time = end_dt.strftime('%H:%M')

    # check conflict using the same logic as availability (simple)
    for ap in data.get('existing_appointments', []):
        if ap['date'] != date:
            continue
        # simple overlap
        if not (end_time <= ap['start_time'] or start_time >= ap['end_time']):
            raise Exception("Slot already booked")

    booking_id = f"APPT-{uuid.uuid4().hex[:8]}"
    confirmation_code = uuid.uuid4().hex[:6].upper()

    booking = {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": confirmation_code,
        "date": date,
        "start_time": start_time,
        "end_time": end_time,
        "appointment_type": appointment_type,
        "patient": patient,
        "reason": reason or ""
    }

    data.setdefault('existing_appointments', []).append(booking)
    save_schedule(data)

    return booking

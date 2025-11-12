from datetime import datetime, timedelta, time
from dateutil import parser
import pytz
import json
import os
from datetime import datetime, timedelta, time
from dateutil import parser
import pytz
import json, os

BASE_DIR = os.path.join(os.path.dirname(__file__), '..', '..')
DATA_PATH = os.path.join(BASE_DIR, 'data', 'doctor_schedule.json')

APPT_DURATIONS = {
    "consultation": 30,
    "followup": 15,
    "physical": 45,
    "specialist": 60
}

def load_schedule():
    with open(DATA_PATH, 'r') as f:
        return json.load(f)

def save_schedule(data):
    with open(DATA_PATH, 'w') as f:
        json.dump(data, f, indent=2)

def parse_hhmm(s):
    h, m = map(int, s.split(':'))
    return time(hour=h, minute=m)

def slots_for_date(date_str, appointment_type, clinic_tz_str=None):
    """
    Returns list of dicts: {'start_time': '09:00', 'end_time': '09:30', 'available': True/False}
    """
    data = load_schedule()
    doctor = data['doctor']
    tz_name = clinic_tz_str or doctor.get('timezone', 'UTC')
    tz = pytz.timezone(tz_name)

    # requested date as datetime.date under clinic tz
    requested_date = parser.isoparse(date_str).date() if 'T' in date_str else datetime.strptime(date_str, "%Y-%m-%d").date()

    weekday = requested_date.strftime('%a').lower()[:3]  # e.g., 'mon'
    wh = doctor['working_hours'].get(weekday, [])
    duration = APPT_DURATIONS.get(appointment_type)
    if duration is None:
        raise ValueError("Unknown appointment type")

    buffer_min = doctor.get('buffer_minutes', 0)

    # build list of existing appointment times for that date
    existing = []
    for ap in data.get('existing_appointments', []):
        if ap['date'] == requested_date.isoformat():
            existing.append((ap['start_time'], ap['end_time']))

    slots = []

    for period in wh:
        start_s, end_s = period.split('-')
        start_dt = datetime.combine(requested_date, parse_hhmm(start_s))
        end_dt = datetime.combine(requested_date, parse_hhmm(end_s))

        cur = start_dt
        while (cur + timedelta(minutes=duration)) <= end_dt:
            s = cur
            e = cur + timedelta(minutes=duration)
            # apply buffer before and after
            s_buf = s - timedelta(minutes=buffer_min)
            e_buf = e + timedelta(minutes=buffer_min)

            # check conflicts with existing appointments
            conflict = False
            for ex_start, ex_end in existing:
                ex_s = datetime.combine(requested_date, parse_hhmm(ex_start))
                ex_e = datetime.combine(requested_date, parse_hhmm(ex_end))
                # overlap check
                if not (e_buf <= ex_s or s_buf >= ex_e):
                    conflict = True
                    break

            slots.append({
                'start_time': s.strftime('%H:%M'),
                'end_time': e.strftime('%H:%M'),
                'available': not conflict
            })
            cur += timedelta(minutes=15)  # step granularity 15 minutes; you can make configurable

    # return only unique start times sorted
    unique = { (x['start_time'], x['end_time']): x for x in slots }
    sorted_slots = sorted(unique.values(), key=lambda x: x['start_time'])
    return sorted_slots

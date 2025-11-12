from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional

class AvailabilitySlot(BaseModel):
    start_time: str  # "09:00"
    end_time: str    # "09:30"
    available: bool = True

class AvailabilityResponse(BaseModel):
    date: str  # YYYY-MM-DD
    appointment_type: str
    available_slots: List[AvailabilitySlot]

class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str]

class BookingRequest(BaseModel):
    appointment_type: str
    date: str  # YYYY-MM-DD
    start_time: str  # "10:00"
    patient: Patient
    reason: Optional[str] = None

class BookingResponse(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    details: dict

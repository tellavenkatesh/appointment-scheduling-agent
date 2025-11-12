from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from ..models.schemas import AvailabilityResponse, BookingRequest, BookingResponse
from ..tools.availability_tool import slots_for_date
from ..tools.booking_tool import create_booking
from fastapi import status

router = APIRouter(prefix="/api/calendly")

@router.get("/availability", response_model=AvailabilityResponse)
def get_availability(date: str = Query(..., description="YYYY-MM-DD"),
                     appointment_type: str = Query("consultation")):
    print("getting availability of doctor")
    try:
        slots = slots_for_date(date, appointment_type)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # return only up to 10 slots and filter to include at least 3-5 recommended ones on top
    # for now we return all and frontend can pick top 3-5 available
    return AvailabilityResponse(date=date, appointment_type=appointment_type, available_slots=slots)

@router.post("/book", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def book_appointment(payload: BookingRequest):
    try:
        booking = create_booking(payload.appointment_type, payload.date, payload.start_time, payload.patient.dict(), payload.reason)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    return BookingResponse(
        booking_id=booking['booking_id'],
        status=booking['status'],
        confirmation_code=booking['confirmation_code'],
        details=booking
    )

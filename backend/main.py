from fastapi import FastAPI
from .api import calendly_integration
import uvicorn
import os

app = FastAPI(title="Mock Calendly API - Appointment Scheduling Agent")

app.include_router(calendly_integration.router)

@app.get("/")
def root():
    return {"message": "Mock Calendly API running"}

# if running as script
if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)

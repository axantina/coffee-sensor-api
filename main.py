from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timedelta, timezone

app = FastAPI()

readings = []
JST = timezone(timedelta(hours=9))

class Reading(BaseModel):
    temperature: float
    soil_moisture: float
    air_humidity: float

@app.get("/")
def read_root():
    return{"message": "Coffee Sensor API is running"}

@app.post("/readings")
def create_reading(reading: Reading):
    record = reading.model_dump()
    record["recorded_at"] = datetime.now(JST).isoformat()
    readings.append(record)
    return {"message": "Reading saved", "total": len(readings), "data": record}
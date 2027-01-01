from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timedelta, timezone
import sqlite3

app = FastAPI()

readings = []
JST = timezone(timedelta(hours=9))

#save to database
DB_PATH = "coffee.db"

def init_db():
    conn = sqlite3.connect(DB_PATH) #opening db, or create
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            recorded_at TEXT NOT NULL,
            temperature REAL NOT NULL,
            soil_moisture REAL NOT NULL,
            air_humidity REAL NOT NULL
        )
    """)
    conn.commit() #save or change the data
    conn.close()

init_db() #calling the function
#end of database setting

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
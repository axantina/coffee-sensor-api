from fastapi import FastAPI, Query
from pydantic import BaseModel
from datetime import datetime, timedelta, timezone
import sqlite3

app = FastAPI()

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

#Create
@app.post("/readings")
def create_reading(reading: Reading):
    record = reading.model_dump()
    record["recorded_at"] = datetime.now(JST).isoformat()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.execute(
        """
        INSERT INTO readings (recorded_at, temperature, soil_moisture, air_humidity)
        VALUES (?,?,?,?)
        """,
        (
            record["recorded_at"],
            record["temperature"],
            record["soil_moisture"],
            record["air_humidity"],
        ),
    )
    conn.commit() #withous this the data will be lost when connection closed
    record["id"] = cursor.lastrowid #id for new line
    conn.close()

    return {"message": "Reading saved", "data": record}

#Read
@app.get("/readings")
def list_readings(limit: int = Query(10, ge=1, le=100)):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM readings ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()

    return [dict(row) for row in rows]
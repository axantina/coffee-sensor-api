# Coffee Sensor API

A small IoT backend that monitors a coffee farm using simulated sensor data.

## How it works

`simulator.py` → HTTP POST → FastAPI (`main.py`) → SQLite → pandas / matplotlib (`analyze.py`)

## Tech stack

Python, FastAPI, Pydantic, SQLite (raw SQL), requests, pandas, matplotlib

## Setup (Windows PowerShell)

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```
python -m uvicorn main:app --reload    # terminal 1
python simulator.py                    # terminal 2
python analyze.py                      # after collecting data
```

## API

| Method | Path | Description |
|---|---|---|
| GET | `/` | Check that the API is running |
| POST | `/readings` | Validate and save a reading |
| GET | `/readings?limit=10` | Latest readings (limit 1-100) |

Request body for POST:

```
{"temperature": 24.5, "soil_moisture": 55.0, "air_humidity": 78.0}
```

The server adds `id` and `recorded_at` (JST).

## Result

![Sensor graph](sensor_graph.png)

See [FINDINGS.md](FINDINGS.md).

## Limitations and next steps

- All data is simulated.
- No authentication; intended for local use only.
- Value ranges are not validated yet (only data types).
- A real ESP32 can send the same JSON. The server must then be reachable on the local network (`--host 0.0.0.0`).
import requests
import time

API_URL = "http://127.0.0.1:8000/readings"

payload = {
    "temperature": 24.0,
    "soil_moisture": 60.0,
    "air_humidity": 75.0,
}

while True:
    response = requests.post(API_URL, json=payload, timeout=5)
    print(response.status_code, response.json())
    time.sleep(5)

#this program could be change into esp32 
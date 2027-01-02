import requests
import time
import random

API_URL = "http://127.0.0.1:8000/readings"
temperature = 24.0
soil_moisture = 60.0

payload = {
    "temperature": 24.0,
    "soil_moisture": 60.0,
    "air_humidity": 75.0,
}

while True:
    #temperature
    temperature += random.uniform(-0.3,0.3)
    temperature = max(18.0,min(30.0,temperature))
    payload["temperature"] = round(temperature,1) #add new value to dictionary
    #soil moisture
    soil_moisture -= random.uniform(0.2,0.8)
    if soil_moisture < 30.0:
        soil_moisture = 80.0
    payload["soil_moisture"] = round(soil_moisture,1)
    #air humidity
    air_humidity = 75.0 - (temperature - 24.0)*3+random.uniform(-1,1)
    air_humidity = max(50.0,min(95.0,air_humidity))
    payload["air_humidity"] = round(air_humidity,1)

    response = requests.post(API_URL, json=payload, timeout=5)
    print(response.status_code, response.json())
    time.sleep(5)

#this program could be change into esp32 
import requests
import json

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude": -7.2575,   # Surabaya
        "longitude": 112.7521,
        "current_weather": True,
        "hourly": "temperature_2m,relativehumidity_2m,windspeed_10m"
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        print(json.dumps(data, indent=2))
    else:
        print(f"Error: {response.status_code}")
        print(f"Detail: {response.text}")  # Tambah ini buat debug

get_weather()
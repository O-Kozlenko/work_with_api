import requests
import json
URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = "6c8602607c89ef8e162ebf94ee987ef0"

PARAMS = {
    "lat":50.27,
    "lon":30.31,
    "appid": API_KEY,
    "exclude":"daily",
    "units": "metric",
    "lang": "ua",
}

data = requests.get(URL, params=PARAMS).json()

with open("weather.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

with open("weather.json", "r", encoding="utf-8") as file:
    print("Max temperature at the moment",data["main"]["temp_max"])
    print("Average temperature at the moment",data["main"]["temp"])
    print("Min temperature at the moment",data["main"]["temp_min"])
    print("Wind speed at the moment",data["wind"]["speed"])
    
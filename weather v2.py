import requests
import json
import datetime
import pandas as pd

URL = "https://api.openweathermap.org/data/2.5/forecast"
API_KEY = "6c8602607c89ef8e162ebf94ee987ef0"

PARAMS = {
    "lat": 50.27,
    "lon": 30.31,
    "appid": API_KEY,
    "cnt":14,
    "format":"json",
    "units": "metric",
    "lang": "ua",
}

data = requests.get(URL, params=PARAMS).json()

# with open("weather.json", "w", encoding="utf-8") as file:
#     json.dump(data, file, indent=5, ensure_ascii=False)
#
# for i in data:
#     print(i+":")
#     print(data[i])

TABLE = []
for day in data["list"]:
    ROW = {
        "date": datetime.datetime.fromtimestamp(day["dt"]),
        "main": day["weather"][0]["main"],
        "temperature": day["main"]["temp"],
        "temperature_min": day["main"]["temp_min"],
        "temperature_max": day["main"]["temp_max"],
        "wind": day["wind"]["speed"],
    }
    TABLE.append(ROW)


DF = pd.DataFrame(TABLE)
print(DF[["date","main","temperature"]])
print(DF[["temperature",]])
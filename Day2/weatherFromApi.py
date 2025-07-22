from http.client import responses

import requests

API_KEY = "just_for_test"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params = params)
    if response.status_code == 200:
        data = response.json()
        weather = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        print(f"{city}‘s weather is: {weather}, temperature: {temperature}°C")
    else:
        print("Get the weather failed.")

city = input("Please input your city for weather: ")
get_weather(city)
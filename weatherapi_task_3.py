#weather forcast using api key

import requests

def get_weather(city):
    api_key = "a32a0686f568f54dbc03ab6628b9b762"
    city = city.strip()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    print("DEBUG:", data)  # <-- Helps identify problem

    if response.status_code == 200:
        print("\n🌤 Weather Details")
        print("---------------------------")
        print(f"City: {data['name']}")
        print(f"Temperature: {data['main']['temp']}°C")
        print(f"Humidity: {data['main']['humidity']}%")
        print(f"Condition: {data['weather'][0]['description']}")
    else:
        print("❌ Error:", data.get("message"))

city = input("Enter city name: ")
get_weather(city)

import requests

API_KEY = "apni_api_key_yahan_dalain"  # Replace with your OpenWeatherMap API key

def get_weather(city):

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=15)

        if response.status_code == 200:
            data = response.json()

            print("\n========== WEATHER REPORT ==========")
            print("City:", data["name"])
            print("Country:", data["sys"]["country"])
            print("Temperature:", data["main"]["temp"], "°C")
            print("Feels Like:", data["main"]["feels_like"], "°C")
            print("Humidity:", data["main"]["humidity"], "%")
            print("Weather:", data["weather"][0]["description"].title())
            print("Wind Speed:", data["wind"]["speed"], "m/s")
            print("====================================")

        elif response.status_code == 404:
            print("City not found! Enter a valid city.")

        elif response.status_code == 401:
            print("Invalid API key or API key not activated.")

        else:
            print("Error:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Network error:", error)


print("===== LIVE WEATHER APPLICATION =====")

while True:
    city = input("\nEnter city name (or exit): ").strip()

    if city.lower() == "exit":
        print("Thank you for using Weather App!")
        break

    if city:
        get_weather(city)
    else:
        print("Please enter a city name.")

import requests


def get_weather(city):
    try:
        # Search for city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(geo_url, params=geo_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if "results" not in geo_data:
            print("City not found!")
            return

        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]

        print("\nCity:", location["name"])
        print("Country:", location.get("country", "Unknown"))

        # Fetch weather data
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
            "daily": "temperature_2m_max,temperature_2m_min",
            "timezone": "auto"
        }

        weather_response = requests.get(
            weather_url, params=weather_params, timeout=10
        )
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]
        daily = weather_data["daily"]

        print("\n===== CURRENT WEATHER =====")
        print("Temperature:", current["temperature_2m"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        print("Wind Speed:", current["wind_speed_10m"], "km/h")

        print("\n===== 5-DAY TEMPERATURE FORECAST =====")

        for i in range(5):
            print("\nDate:", daily["time"][i])
            print("Maximum:", daily["temperature_2m_max"][i], "°C")
            print("Minimum:", daily["temperature_2m_min"][i], "°C")

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")

    except (KeyError, IndexError):
        print("Unable to retrieve weather information.")


def main():
    print("===== WEATHER APP =====")
    city = input("Enter city name: ").strip()

    if city:
        get_weather(city)
    else:
        print("City name cannot be empty.")


if __name__ == "__main__":
    main()

import requests


# 1. Find the coordinates of a city
def get_coordinates(city):

    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        response = requests.get(
            geo_url,
            params=geo_params,
            timeout=10
        )

    except requests.exceptions.ConnectionError:
        print("No internet connection!")
        return None

    except requests.exceptions.Timeout:
        print("The request took too long!")
        return None

    except requests.exceptions.RequestException as error:
        print("Something went wrong:", error)
        return None

    if response.status_code != 200:
        print("API error:", response.status_code)
        return None

    data = response.json()

    if "results" in data and data["results"]:
        return data["results"][0]

    return None


# 2. Retrieve weather information
def get_weather(latitude, longitude):

    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        "timezone": "auto"
    }

    try:
        response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )

    except requests.exceptions.ConnectionError:
        print("No internet connection!")
        return None

    except requests.exceptions.Timeout:
        print("The request took too long!")
        return None

    except requests.exceptions.RequestException as error:
        print("Something went wrong:", error)
        return None

    if response.status_code != 200:
        print("API error:", response.status_code)
        return None

    return response.json()


# 3. Translate weather codes into descriptions
def get_weather_description(weather_code):

    weather_descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm"
    }

    return weather_descriptions.get(
        weather_code,
        "Unknown conditions"
    )


# 4. Main program

city = input("Enter a city: ").strip()

if not city:
    print("Please enter a city!")

else:
    location = get_coordinates(city)

    if location is not None:

        weather = get_weather(
            location["latitude"],
            location["longitude"]
        )

        if weather is not None:

            temperature = weather["current"]["temperature_2m"]
            humidity = weather["current"]["relative_humidity_2m"]
            weather_code = weather["current"]["weather_code"]
            wind_speed = weather["current"]["wind_speed_10m"]

            description = get_weather_description(weather_code)

            print("\n--- WEATHER REPORT ---")
            print("City:", location["name"])
            print("Country:", location["country"])
            print("Temperature:", temperature, "°C")
            print("Humidity:", humidity, "%")
            print("Conditions:", description)
            print("Weather code:", weather_code)
            print("Wind speed:", wind_speed, "km/h")
            print("Have a great day!")

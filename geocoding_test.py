import requests

url = "https://geocoding-api.open-meteo.com/v1/search"

params = {
    "name": "Paris",
    "count": 1,
    "language": "en",
    "format": "json"
}

response = requests.get(url, params=params)

print("Status:", response.status_code)

data = response.json()

location = data["results"][0]

latitude = location["latitude"]
longitude = location["longitude"]

print("Latitude:", latitude)
print("Longitude:", longitude)
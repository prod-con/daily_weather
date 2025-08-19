import requests

url = "https://archive-api.open-meteo.com/v1/archive"
payload = {"latitude" : 17.384, "longitude" : 78.4564,
            "start_date" : "2025-08-15",
            "end_date" : "2025-08-17",
            "daily" : ["temperature_2m_max", "temperature_2m_min"],
            "timezone" : "GMT+5:30"
            }

request = requests.Request
response = requests.get(url, params=payload)

print(response.text)
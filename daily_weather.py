from typing import Dict
import requests

capitals_latlong: Dict[str, Dict[str, float]] = {
    # States
    "Amaravati": {"lat": 16.5417, "long": 80.5150},       # Andhra Pradesh
    "Itanagar": {"lat": 27.0844, "long": 93.6053},        # Arunachal Pradesh
    "Dispur": {"lat": 26.1408, "long": 91.7898},          # Assam
    "Patna": {"lat": 25.6100, "long": 85.1414},           # Bihar
    "Raipur": {"lat": 21.2514, "long": 81.6296},          # Chhattisgarh
    "Panaji": {"lat": 15.4909, "long": 73.8278},          # Goa
    "Gandhinagar": {"lat": 23.2156, "long": 72.6369},     # Gujarat
    "Chandigarh": {"lat": 30.7333, "long": 76.7794},      # Haryana / Punjab
    "Shimla": {"lat": 31.1048, "long": 77.1734},          # Himachal Pradesh
    "Ranchi": {"lat": 23.3441, "long": 85.3096},          # Jharkhand
    "Bengaluru": {"lat": 12.9716, "long": 77.5946},       # Karnataka
    "Thiruvananthapuram": {"lat": 8.5241, "long": 76.9366},# Kerala
    "Bhopal": {"lat": 23.2599, "long": 77.4126},          # Madhya Pradesh
    "Mumbai": {"lat": 19.0760, "long": 72.8777},          # Maharashtra
    "Imphal": {"lat": 24.8170, "long": 93.9368},          # Manipur
    "Shillong": {"lat": 25.5788, "long": 91.8933},        # Meghalaya
    "Aizawl": {"lat": 23.7271, "long": 92.7176},          # Mizoram
    "Kohima": {"lat": 25.6747, "long": 94.1100},          # Nagaland
    "Bhubaneswar": {"lat": 20.2961, "long": 85.8245},     # Odisha
    "Jaipur": {"lat": 26.9124, "long": 75.7873},          # Rajasthan
    "Gangtok": {"lat": 27.3314, "long": 88.6138},         # Sikkim
    "Chennai": {"lat": 13.0827, "long": 80.2707},         # Tamil Nadu
    "Hyderabad": {"lat": 17.3850, "long": 78.4867},       # Telangana
    "Agartala": {"lat": 23.8315, "long": 91.2868},        # Tripura
    "Lucknow": {"lat": 26.8467, "long": 80.9462},         # Uttar Pradesh
    "Dehradun": {"lat": 30.3165, "long": 78.0322},        # Uttarakhand
    "Kolkata": {"lat": 22.5726, "long": 88.3639},         # West Bengal

    # Union Territories
    "Delhi": {"lat": 28.6139, "long": 77.2090},           # NCT of Delhi
    "Srinagar": {"lat": 34.0837, "long": 74.7973},        # J&K (summer)
    "Jammu": {"lat": 32.7266, "long": 74.8570},           # J&K (winter)
    "Leh": {"lat": 34.1526, "long": 77.5771},             # Ladakh
    "Kavaratti": {"lat": 10.5667, "long": 72.6420},       # Lakshadweep
    "Puducherry": {"lat": 11.9139, "long": 79.8145},      # Puducherry
    "Chandigarh_UT": {"lat": 30.7333, "long": 76.7794},   # UT of Chandigarh
    "Port Blair": {"lat": 11.6234, "long": 92.7265},      # Andaman & Nicobar
    "Daman": {"lat": 20.3974, "long": 72.8328},           # Dadra & Nagar Haveli and Daman & Diu
}

url = "https://archive-api.open-meteo.com/v1/archive"
daily_weather = []
for key in capitals_latlong.keys():
    payload = {"latitude" : capitals_latlong[key]['lat'], "longitude" : capitals_latlong[key]['long'],
                "start_date" : "2024-08-18",
                "end_date" : "2025-08-17",
                "daily" : ["temperature_2m_max", "temperature_2m_min", ],
                "timezone" : "GMT+5:30"
                }

    response = requests.get(url, params=payload)
    text = response.json()

    count = 0
    for max_temp, min_temp in zip(text.get('daily').get('temperature_2m_max'), text.get('daily').get('temperature_2m_min')):
        if (20 <= max_temp <= 30) and (15 <= min_temp <= 25):
            count += 1
    print(key, count)
    daily_weather.append((key, count))

print(sorted(daily_weather, reverse=True, key=lambda item: item[1]))
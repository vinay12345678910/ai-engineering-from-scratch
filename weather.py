import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=18.52&longitude=73.86&current=temperature_2m"

response = requests.get(url, timeout = 10)

print(response.status_code)

response.raise_for_status()

data = response.json()

temperature = data["current"]["temperature_2m"]
unit = data["current_units"]["temperature_2m"]


print("pune temperature:", temperature, unit)


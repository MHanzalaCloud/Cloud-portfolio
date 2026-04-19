import urllib.request
import json

url = "https://wttr.in/Sargodha?format=j1"

response = urllib.request.urlopen(url)
data = json.loads(response.read())

temp = data['current_condition'][0]['temp_C']
feels_like = data['current_condition'][0]['FeelsLikeC']
weather_desc = data['current_condition'][0]['weatherDesc'][0]['value']

print("==============================")
print(" Sargodha Weather Report")
print("==============================")
print(f"Condition : {weather_desc}")
print(f"Temperature : {temp}°C")
print(f"Feels Like : {feels_like}°C")
print("==============================")

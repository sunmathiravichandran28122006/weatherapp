import requests

API_KEY = "8942ffa15aa8a15f249e5677d8303c7b"  # Replace with your API key

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()
print(data)
if data["cod"] == 200:
    city_name = data["name"]
    country = data["sys"]["country"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\n------ Weather Report ------")
    print(f"City        : {city_name}, {country}")
    print(f"Temperature : {temperature} °C")
    print(f"Humidity    : {humidity}%")
    print(f"Weather     : {weather}")
    print(f"Wind Speed  : {wind_speed} m/s")
else:
    print("City not found!")
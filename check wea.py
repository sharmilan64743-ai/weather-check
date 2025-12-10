import requests

def get_weather(city, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  
    }
    response = requests.get(base_url, params=params)

    if response.status_code == 200:
        data = response.json()
        city_name = data["name"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        print(f"Weather in {city_name}:")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {condition.capitalize()}")
    else:
        print("Error: Unable to fetch weather data. Check city name or API key.")

def main():
    api_key = "5db3a24924f423413cc414ac94392eae"
    city = input("Enter city name or ZIP code: ")
    get_weather(city, api_key)

if __name__ == "__main__":
    main()

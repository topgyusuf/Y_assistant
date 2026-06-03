import requests

def get_weather():
    latitude = 42.874722
    longitude = 74.612222

    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,wind_speed_10m,"
        f"relative_humidity_2m,precipitation,pressure_msl"
    )

    response = requests.get(url)
    data = response.json()

    current = data["current"]

    print("\n🌍 WEATHER ")
    print("=" * 20)
    print(f"🌡️ Temperature: {current['temperature_2m']}°C")
    print(f"💨 Wind: {current['wind_speed_10m']} km/h")
    print(f"💧 Humidity: {current['relative_humidity_2m']}%")
    print(f"☔ Precipitation: {current['precipitation']} mm")
    print(f"📈 Pressure: {current['pressure_msl']} hPa")
    print("=" * 20)


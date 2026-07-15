import tkinter as tk
import requests


def weather():
    weather_tk = tk.Tk()
    weather_tk.title("Weather")
    weather_tk.geometry("350x300")

    label = tk.Label(weather_tk, font=("Arial", 20), justify="left")
    label.pack(pady=20)

    latitude = 42.874722
    longitude = 74.612222

    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,wind_speed_10m,"
        f"relative_humidity_2m,precipitation,pressure_msl"
    )

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        current = data["current"]

        text = f"""
🌍 WEATHER
====================
🌡️ Temperature: {current['temperature_2m']}°C
💨 Wind: {current['wind_speed_10m']} km/h
💧 Humidity: {current['relative_humidity_2m']}%
☔ Precipitation: {current['precipitation']} mm
📈 Pressure: {current['pressure_msl']} hPa
====================
"""

        label.config(text=text)

    except requests.exceptions.RequestException:
        label.config(text="❌ No Internet connection!")

    weather_tk.mainloop()


if __name__ == "__main__":
    weather()


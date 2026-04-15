import tkinter as tk
import requests

# Replace with your OpenWeatherMap API key
API_KEY = "YOUR_API_KEY"

def get_weather():
    city = city_entry.get()
    if not city:
        result_label.config(text="Please enter a city name")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            result_label.config(text="City not found")
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        weather_text = (
            f"City: {city}\n"
            f"Temperature: {temp} °C\n"
            f"Humidity: {humidity}%\n"
            f"Condition: {condition}"
        )

        result_label.config(text=weather_text)

    except Exception as e:
        result_label.config(text="Error fetching data")

# GUI setup
root = tk.Tk()
root.title("Weather App")
root.geometry("350x300")

title_label = tk.Label(root, text="Weather App", font=("Arial", 16))
title_label.pack(pady=10)

city_entry = tk.Entry(root, width=25, font=("Arial", 12))
city_entry.pack(pady=10)

search_button = tk.Button(root, text="Get Weather", command=get_weather)
search_button.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 11), justify="left")
result_label.pack(pady=20)

root.mainloop()

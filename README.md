# 🌦️ Weather App (Tkinter + Python)

A simple desktop weather application built with Python and Tkinter that fetches real-time weather data using the OpenWeatherMap API.

---

## 📌 Features

* Search weather by city name
* Displays:

  * 🌡️ Temperature (°C)
  * 💧 Humidity (%)
  * 🌤️ Weather condition (description)
* Simple and user-friendly GUI
* Error handling for invalid cities or network issues

---

## 🛠️ Technologies Used

* Python 3
* Tkinter (for GUI)
* Requests (for API calls)
* OpenWeatherMap API

---

## 🔑 Getting Started

Install Requirements

Make sure you have Python installed, then install the required package:

```bash
pip install requests
```

 Get API Key

1. Visit https://openweathermap.org/
2. Sign up for a free account
3. Generate your API key

 Configure API Key

Open the Python file and replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your actual API key.

---
 Run the App

```bash
python main.py
```

---
 

## 📂 Project Structure

```
 
├── main.py   # Main application file
├── README.md        # Project documentation
```

---

## ⚠️ Error Handling

* Displays message if:

  * City is not found
  * No internet connection
  * API request fails

---

## 🚀 Future Improvements

* Add weather icons 🌤️
* Show 5-day forecast
* Auto-detect user location
* Improve UI design (themes, colors)
* Add temperature unit toggle (°C / °F)

---
 

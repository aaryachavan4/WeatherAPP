# 🌤️ Live Global Weather App

An interactive, loop-powered Python terminal application that fetches real-time coordinates and current weather data for any city in the world using external APIs.

## 🚀 Features
* **Global City Lookup:** Talks to the **API Ninjas Geocoding API** to translate any city name into exact latitude and longitude coordinates.
* **Live Weather Data:** Feeds those coordinates into the **Open-Meteo Forecast API** to get real-time temperature and weather conditions.
* **Crash-Proof Logic:** Built-in validation to handle typos, multi-word cities (like *New York* or *San Francisco*), and empty database responses without crashing.
* **Interactive Terminal Loop:** Runs continuously until you type `Quit`.

## 🛠️ Tech Stack & Concepts Covered
* **Language:** Python 3.13+
* **Libraries:** `requests` (for handling HTTP API calls)
* **API Status Codes:** Handled `200 OK` success states vs `400/404/500` network errors.
* **Core Concepts:** Variable scoping, data pipelines, JSON parsing, dictionary mappings, and input string cleaning.

## 📦 How To Run
1. Clone this repository to your local machine.
2. Ensure you have the `requests` library installed:
   ```bash
   pip install requests

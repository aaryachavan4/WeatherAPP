import requests

#KEY'S and BASE_API_URL
key= {"X-Api-Key": "cyhCLITWJLvh8v3JUQjiXlB4gpfuoyeTR6NCEn3g"}
base_URL_city = "https://api.api-ninjas.com/v1/geocoding"
base_URL_weather = "https://api.open-meteo.com/v1/forecast"

#function that gives me the response from the weather API
def weather(p):
    response = requests.get(base_URL_weather, params=p)
    if response.status_code == 200:
        return response
    else:
        print(f"{response.status_code} ERROR!")

#function that gives me the response for the geocoding
def coordinates(c):
    city_dictionary={"city":c}
    response= requests.get(base_URL_city, headers= key, params= city_dictionary)
    if response.status_code==200:
        return response
    else:
        print(f"{response.status_code} ERROR!")
        return None

WEATHER_CODES = {
                0: "Clear sky ☀️",
                1: "Mainly clear 🌤️", 2: "Partly cloudy ⛅", 3: "Overcast ☁️",
                45: "Foggy 🌫️", 48: "Depositing rime fog 🌫️",
                51: "Light drizzle 🌧️", 53: "Moderate drizzle 🌧️", 55: "Dense drizzle 🌧️",
                61: "Slight rain 🌧️", 63: "Moderate rain 🌧️", 65: "Heavy rain 🌧️",
                71: "Slight snow 🌨️", 73: "Moderate snow 🌨️", 75: "Heavy snow 🌨️",
                95: "Thunderstorm ⛈️"
            }

while(True):
    #entering the city whose temp is to be known
    city= input("Enter the city: ")
    city= city.strip().title()

    #to quit
    if city == 'Quit':
        print("Goodbye! 👋")
        break

    if len(city)>=3:
        city_data = coordinates(city)

        #checking if there is no error in code
        if city_data!= None:
            city_data = city_data.json()

            #finding and printing the weather
            if len(city_data) >0:
                # final coordinates of the city
                lat = city_data[0]["latitude"]
                long = city_data[0]["longitude"]

                parameters = {"latitude": lat, "longitude": long, "current": "temperature_2m,weather_code"}

                # now working on the weather [the main part]
                weather_data = weather(parameters).json()

                print(f"Temperature: {weather_data["current"]["temperature_2m"]}", end="")
                print(weather_data["current_units"]["temperature_2m"])

                w_code = weather_data["current"]["weather_code"]

                print(f"It's {WEATHER_CODES[w_code]}")
            else:
                print("City not found!")

    else:
        print("❌ Please enter a valid city name (at least 3 characters).")

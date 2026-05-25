import requests

def get_weather(city_name, api_key):
    # Base URL for the OpenWeatherMap API
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    # Parameters to send to the API
    query_parameters = {
        "q": city_name,
        "appid": api_key,
        "units": "metric" 
    }
    
    try:
        # Making the network request
        response = requests.get(base_url, params=query_parameters)
        
        # --- YAHAN PAR PASTE HUA HAI ---
        if response.status_code == 200:
            data = response.json()
            
            city = data["name"]
            country = data["sys"]["country"]
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            description = data["weather"][0]["description"].capitalize()
            
            print(f"\n--- Weather in {city}, {country} ---")
            print(f"Condition:   {description}")
            print(f"Temperature: {temp}°C")
            print(f"Feels Like:  {feels_like}°C")
            print(f"Humidity:    {humidity}%")
            print("-" * 30)
            
        elif response.status_code == 404:
            print("\n❌ City not found. Please check the spelling.")
        else:
            print(f"\n❌ Error: Unable to fetch data (Status Code: {response.status_code})")
            
    except requests.exceptions.RequestException as e:
        print("\n❌ Network error. Please check your internet connection.")

if __name__ == "__main__":
    # Apni API key yahan quotes ke andar hi rakhiyega
    API_KEY = "e8616a67f1815ee704deeca97cef2822" 
    
    print("Welcome to the Python Weather App!")
    user_city = input("Enter the name of a city: ").strip()
    
    if user_city:
        get_weather(user_city, API_KEY)
    else:
        print("City name cannot be empty.")
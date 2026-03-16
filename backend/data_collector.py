import requests
import os
import pandas as pd
from datetime import datetime
from typing import Dict, Optional
from dotenv import load_dotenv

load_dotenv()

WAQI_API_KEY = os.getenv("WAQI_API_KEY", "demo")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "demo")

async def collect_aqi_data(latitude: float, longitude: float) -> Dict:
    """
    Collect AQI data from WAQI API
    
    Args:
        latitude: Location latitude
        longitude: Location longitude
    
    Returns:
        Dictionary with AQI data including PM2.5, PM10
    """
    try:
        # Using reverse geocoding to get city name
        url = f"https://api.waqi.info/feed/geo:{latitude};{longitude}/?token={WAQI_API_KEY}"
        response = requests.get(url)
        data = response.json()
        
        if data.get("status") != "ok":
            # Return default values if API fails
            return {
                "aqi": 100,
                "pm25": 50,
                "pm10": 80,
                "location": f"{latitude},{longitude}"
            }
        
        aqi_data = data.get("data", {})
        return {
            "aqi": aqi_data.get("aqi", 100),
            "pm25": aqi_data.get("iaqi", {}).get("pm25", {}).get("v", 50),
            "pm10": aqi_data.get("iaqi", {}).get("pm10", {}).get("v", 80),
            "location": aqi_data.get("city", {}).get("name", f"{latitude},{longitude}"),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        print(f"Error collecting AQI data: {e}")
        return {
            "aqi": 100,
            "pm25": 50,
            "pm10": 80,
            "error": str(e)
        }

async def collect_weather_data(latitude: float, longitude: float) -> Dict:
    """
    Collect weather data from OpenWeather API
    
    Args:
        latitude: Location latitude
        longitude: Location longitude
    
    Returns:
        Dictionary with weather data
    """
    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "lat": latitude,
            "lon": longitude,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric"
        }
        response = requests.get(url, params=params)
        data = response.json()
        
        if response.status_code != 200:
            return {
                "temperature": 20,
                "humidity": 50,
                "wind_speed": 5
            }
        
        return {
            "temperature": data.get("main", {}).get("temp", 20),
            "humidity": data.get("main", {}).get("humidity", 50),
            "wind_speed": data.get("wind", {}).get("speed", 5),
            "pressure": data.get("main", {}).get("pressure", 1013),
            "weather": data.get("weather", [{}])[0].get("main", "Clear"),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        print(f"Error collecting weather data: {e}")
        return {
            "temperature": 20,
            "humidity": 50,
            "wind_speed": 5,
            "error": str(e)
        }

def save_data_to_csv(data_list: list, filename: str = "../data/aqi_data.csv"):
    """
    Save collected data to CSV file
    
    Args:
        data_list: List of data dictionaries
        filename: Output CSV filename
    """
    try:
        df = pd.DataFrame(data_list)
        df.to_csv(filename, index=False)
        print(f"Data saved to {filename}")
        return filename
    except Exception as e:
        print(f"Error saving data: {e}")
        return None

def load_data_from_csv(filename: str = "../data/aqi_data.csv") -> Optional[pd.DataFrame]:
    """Load data from CSV file"""
    try:
        df = pd.read_csv(filename)
        return df
    except FileNotFoundError:
        print(f"File {filename} not found")
        return None

async def collect_batch_data(locations: list) -> list:
    """
    Collect data for multiple locations
    
    Args:
        locations: List of (latitude, longitude) tuples
    
    Returns:
        List of collected data dictionaries
    """
    collected_data = []
    for lat, lon in locations:
        aqi_data = await collect_aqi_data(lat, lon)
        weather_data = await collect_weather_data(lat, lon)
        
        combined = {**aqi_data, **weather_data}
        collected_data.append(combined)
    
    return collected_data

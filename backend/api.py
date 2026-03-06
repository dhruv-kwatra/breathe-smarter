from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import requests
import os
from model import get_prediction
from data_collector import collect_weather_data, collect_aqi_data

router = APIRouter()

WAQI_API_KEY = os.getenv("WAQI_API_KEY", "demo")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "demo")

class LocationQuery(BaseModel):
    latitude: float
    longitude: float

class HealthAdviceResponse(BaseModel):
    aqi: float
    status: str
    advice: str

class AQIResponse(BaseModel):
    location: str
    aqi: float
    pm25: Optional[float]
    pm10: Optional[float]
    temperature: Optional[float]
    humidity: Optional[float]
    wind_speed: Optional[float]
    status: str

class PredictionResponse(BaseModel):
    location: str
    current_aqi: float
    predicted_aqi_1h: float
    predicted_aqi_2h: float
    predicted_aqi_3h: float
    trend: str

@router.get("/aqi", response_model=AQIResponse)
async def get_aqi(latitude: float, longitude: float, city: Optional[str] = None):
    """Get current AQI for a location"""
    try:
        # Fetch AQI data
        aqi_data = await collect_aqi_data(latitude, longitude)
        # Fetch weather data
        weather_data = await collect_weather_data(latitude, longitude)
        
        aqi_value = aqi_data.get("aqi", 0)
        status = get_aqi_status(aqi_value)
        
        return AQIResponse(
            location=city or f"{latitude},{longitude}",
            aqi=aqi_value,
            pm25=aqi_data.get("pm25"),
            pm10=aqi_data.get("pm10"),
            temperature=weather_data.get("temperature"),
            humidity=weather_data.get("humidity"),
            wind_speed=weather_data.get("wind_speed"),
            status=status
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/predict", response_model=PredictionResponse)
async def predict_aqi(latitude: float, longitude: float, city: Optional[str] = None):
    """Predict AQI for next 1-3 hours"""
    try:
        # Collect current data
        aqi_data = await collect_aqi_data(latitude, longitude)
        weather_data = await collect_weather_data(latitude, longitude)
        
        current_aqi = aqi_data.get("aqi", 0)
        
        # Prepare features for prediction
        features = {
            "temperature": weather_data.get("temperature", 20),
            "humidity": weather_data.get("humidity", 50),
            "wind_speed": weather_data.get("wind_speed", 5),
            "current_aqi": current_aqi
        }
        
        # Get predictions
        pred_1h, pred_2h, pred_3h = get_prediction(features)
        
        # Determine trend
        if pred_3h > current_aqi:
            trend = "worsening"
        elif pred_3h < current_aqi:
            trend = "improving"
        else:
            trend = "stable"
        
        return PredictionResponse(
            location=city or f"{latitude},{longitude}",
            current_aqi=current_aqi,
            predicted_aqi_1h=pred_1h,
            predicted_aqi_2h=pred_2h,
            predicted_aqi_3h=pred_3h,
            trend=trend
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/health-advice", response_model=HealthAdviceResponse)
async def get_health_advice(aqi: float):
    """Get health recommendations based on AQI value"""
    status = get_aqi_status(aqi)
    
    advice_map = {
        "Good": "Air quality is satisfactory. You can enjoy outdoor activities.",
        "Moderate": "Air quality is acceptable. Unusually sensitive people should consider limiting prolonged outdoor exposure.",
        "Unhealthy for Sensitive Groups": "Members of sensitive groups (children, elderly, people with respiratory/heart conditions) should limit outdoor activities.",
        "Unhealthy": "Everyone may begin to experience health effects. Wear an N95 mask if going outside.",
        "Very Unhealthy": "Health alert: The entire population is more likely to be affected. Avoid outdoor activities and wear N95 masks.",
        "Hazardous": "Health warning: Avoid all outdoor exposure."
    }
    
    return HealthAdviceResponse(
        aqi=aqi,
        status=status,
        advice=advice_map.get(status, "Unknown AQI level")
    )

@router.get("/location-aqi")
async def get_location_aqi(city: str):
    """Get AQI for a specific city"""
    try:
        url = f"https://api.waqi.info/city/{city}/geo.json"
        params = {"token": WAQI_API_KEY}
        response = requests.get(url, params=params)
        data = response.json()
        
        if data.get("status") != "ok":
            raise HTTPException(status_code=404, detail="City not found")
        
        aqi = data["data"]["aqi"]
        status = get_aqi_status(aqi)
        
        return {
            "city": city,
            "aqi": aqi,
            "status": status,
            "latitude": data["data"]["geometry"]["coordinates"][1],
            "longitude": data["data"]["geometry"]["coordinates"][0]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

def get_aqi_status(aqi: float) -> str:
    """Convert AQI value to status"""
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"

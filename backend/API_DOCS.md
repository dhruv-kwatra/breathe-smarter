# Breathe Smarter Backend API Documentation

## Overview
FastAPI backend server for Breathe Smarter platform.

## Installation

```bash
cd backend
pip install -r requirements.txt
```

## Running the Server

```bash
python app.py
```

Server runs on `http://localhost:8000`

## API Reference

### 1. Get Current AQI
**Endpoint:** `GET /aqi`

**Query Parameters:**
- `latitude` (float, required): Location latitude
- `longitude` (float, required): Location longitude
- `city` (string, optional): City name for reference

**Response:**
```json
{
  "location": "Delhi",
  "aqi": 185,
  "pm25": 52.3,
  "pm10": 89.1,
  "temperature": 25.5,
  "humidity": 55,
  "wind_speed": 5.2,
  "status": "Unhealthy"
}
```

### 2. Predict AQI
**Endpoint:** `GET /predict`

**Query Parameters:**
- `latitude` (float, required): Location latitude
- `longitude` (float, required): Location longitude
- `city` (string, optional): City name

**Response:**
```json
{
  "location": "Delhi",
  "current_aqi": 185,
  "predicted_aqi_1h": 192,
  "predicted_aqi_2h": 198,
  "predicted_aqi_3h": 203,
  "trend": "worsening"
}
```

### 3. Health Advice
**Endpoint:** `GET /health-advice`

**Query Parameters:**
- `aqi` (float, required): AQI value

**Response:**
```json
{
  "aqi": 185,
  "status": "Unhealthy",
  "advice": "Everyone may begin to experience health effects. Wear an N95 mask if going outside."
}
```

### 4. Location AQI
**Endpoint:** `GET /location-aqi`

**Query Parameters:**
- `city` (string, required): City name

**Response:**
```json
{
  "city": "Delhi",
  "aqi": 185,
  "status": "Unhealthy",
  "latitude": 28.7041,
  "longitude": 77.1025
}
```

### 5. Health Check
**Endpoint:** `GET /health`

**Response:**
```json
{
  "status": "healthy"
}
```

## Data Collector Functions

### collect_aqi_data(latitude, longitude)
Fetches AQI data from WAQI API.

**Returns:**
```python
{
    "aqi": 100,
    "pm25": 50,
    "pm10": 80,
    "location": "location_name",
    "timestamp": "2024-03-16T10:00:00"
}
```

### collect_weather_data(latitude, longitude)
Fetches weather data from OpenWeather API.

**Returns:**
```python
{
    "temperature": 25.5,
    "humidity": 55,
    "wind_speed": 5.2,
    "pressure": 1013,
    "weather": "Clear",
    "timestamp": "2024-03-16T10:00:00"
}
```

## Environment Setup

Create `.env` file with:
```
WAQI_API_KEY=your_key
OPENWEATHER_API_KEY=your_key
```

## Error Handling

All endpoints return appropriate HTTP status codes:
- `200`: Success
- `400`: Bad Request
- `404`: Not Found
- `500`: Server Error

Error responses include a detail message.

"""
Breathe Smarter - Data Collector Unit Tests
"""

import pytest
import asyncio
from data_collector import collect_aqi_data, collect_weather_data

@pytest.mark.asyncio
async def test_collect_aqi_data():
    """Test AQI data collection"""
    data = await collect_aqi_data(28.7041, 77.1025)
    
    assert "aqi" in data
    assert "pm25" in data
    assert "pm10" in data
    assert data["aqi"] >= 0

@pytest.mark.asyncio
async def test_collect_weather_data():
    """Test weather data collection"""
    data = await collect_weather_data(28.7041, 77.1025)
    
    assert "temperature" in data
    assert "humidity" in data
    assert "wind_speed" in data
    assert 0 <= data["humidity"] <= 100

@pytest.mark.asyncio
async def test_collect_batch_data():
    """Test batch data collection"""
    from data_collector import collect_batch_data
    
    locations = [(28.7041, 77.1025), (19.0760, 72.8777)]
    data = await collect_batch_data(locations)
    
    assert len(data) == 2
    for item in data:
        assert "aqi" in item
        assert "temperature" in item

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

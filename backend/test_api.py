"""
Breathe Smarter - Unit Tests for Backend API
"""

import pytest
from fastapi.testclient import TestClient
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from app import app

client = TestClient(app)

def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_location_aqi_with_demo_key():
    """Test location AQI endpoint (may fail with demo key)"""
    response = client.get("/location-aqi?city=Delhi")
    # Should either succeed or give proper error
    assert response.status_code in [200, 400]

def test_health_advice():
    """Test health advice endpoint"""
    response = client.get("/health-advice?aqi=150")
    assert response.status_code == 200
    data = response.json()
    assert "advice" in data
    assert "status" in data
    assert data["aqi"] == 150

def test_health_advice_different_levels():
    """Test health advice for different AQI levels"""
    aqi_levels = {
        25: "Good",
        75: "Moderate",
        125: "Unhealthy for Sensitive Groups",
        175: "Unhealthy",
        250: "Very Unhealthy"
    }
    
    for aqi, expected_status in aqi_levels.items():
        response = client.get(f"/health-advice?aqi={aqi}")
        assert response.status_code == 200
        assert response.json()["status"] == expected_status

@pytest.fixture
def sample_features():
    """Sample features for testing"""
    return {
        "temperature": 25.5,
        "humidity": 55,
        "wind_speed": 5.2,
        "current_aqi": 100
    }

def test_prediction_format(sample_features):
    """Test that prediction returns correct format"""
    # Test local prediction function
    from model import get_prediction
    
    pred_1h, pred_2h, pred_3h = get_prediction(sample_features)
    
    assert isinstance(pred_1h, float)
    assert isinstance(pred_2h, float)
    assert isinstance(pred_3h, float)
    assert pred_1h >= 0
    assert pred_2h >= 0
    assert pred_3h >= 0

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

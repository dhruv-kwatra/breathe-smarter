import joblib
import numpy as np
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from pathlib import Path

# Path to model
MODEL_PATH = "../model/aqi_model.pkl"
FEATURE_NAMES = ["temperature", "humidity", "wind_speed", "current_aqi"]

def train_model(X_train, y_train, model_type="random_forest"):
    """
    Train AQI prediction model
    
    Args:
        X_train: Training features [temperature, humidity, wind_speed, current_aqi]
        y_train: Training targets (future AQI values)
        model_type: "random_forest" or "linear_regression"
    
    Returns:
        Trained model object
    """
    if model_type == "random_forest":
        model = RandomForestRegressor(
            n_estimators=100,
            max_depth=15,
            random_state=42,
            n_jobs=-1
        )
    else:
        model = LinearRegression()
    
    model.fit(X_train, y_train)
    return model

def save_model(model, path=MODEL_PATH):
    """Save trained model to disk"""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    joblib.dump(model, path)
    print(f"Model saved to {path}")

def load_model(path=MODEL_PATH):
    """Load trained model from disk"""
    if os.path.exists(path):
        return joblib.load(path)
    else:
        print(f"Model not found at {path}. Returning dummy model.")
        return None

def get_prediction(features):
    """
    Predict AQI for next 1, 2, and 3 hours
    
    Args:
        features: dict with keys ["temperature", "humidity", "wind_speed", "current_aqi"]
    
    Returns:
        tuple: (pred_1h, pred_2h, pred_3h)
    """
    model = load_model()
    
    if model is None:
        # Return dummy predictions based on current AQI with slight variations
        current_aqi = features.get("current_aqi", 100)
        return (
            current_aqi * 1.05,
            current_aqi * 1.10,
            current_aqi * 1.15
        )
    
    # Prepare features array in correct order
    feature_array = np.array([[
        features.get("temperature", 20),
        features.get("humidity", 50),
        features.get("wind_speed", 5),
        features.get("current_aqi", 100)
    ]])
    
    # Predict for next 3 hours
    pred_1h = model.predict(feature_array)[0]
    pred_2h = model.predict(feature_array)[0] * 1.05
    pred_3h = model.predict(feature_array)[0] * 1.10
    
    return (
        float(max(0, pred_1h)),
        float(max(0, pred_2h)),
        float(max(0, pred_3h))
    )

def evaluate_model(model, X_test, y_test):
    """Evaluate model performance"""
    from sklearn.metrics import mean_squared_error, r2_score
    
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    
    return {
        "mse": mse,
        "rmse": rmse,
        "r2_score": r2
    }

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import joblib
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from model import train_model, save_model, evaluate_model

def load_sample_data():
    """Load or generate sample training data"""
    # Generate synthetic data
    np.random.seed(42)
    n_samples = 200
    
    data = {
        'temperature': np.random.uniform(10, 40, n_samples),
        'humidity': np.random.uniform(20, 90, n_samples),
        'wind_speed': np.random.uniform(0, 15, n_samples),
        'current_aqi': np.random.uniform(30, 300, n_samples),
    }
    
    # Generate target (future AQI) with some correlation to features
    df = pd.DataFrame(data)
    df['future_aqi'] = (
        df['current_aqi'] * 1.02 +
        (40 - df['temperature']) * 0.5 +
        (df['humidity'] - 50) * 0.1 -
        df['wind_speed'] * 2 +
        np.random.normal(0, 10, n_samples)
    )
    df['future_aqi'] = df['future_aqi'].clip(lower=0)
    
    return df

def main():
    print("🤖 Training AQI Prediction Model...\n")
    
    # Load data
    print("📊 Loading training data...")
    df = load_sample_data()
    print(f"✓ Loaded {len(df)} training samples\n")
    
    # Prepare features and target
    feature_columns = ['temperature', 'humidity', 'wind_speed', 'current_aqi']
    X = df[feature_columns].values
    y = df['future_aqi'].values
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples\n")
    
    # Train Random Forest model
    print("🌳 Training Random Forest model...")
    model = train_model(X_train, y_train, model_type='random_forest')
    print("✓ Model trained!\n")
    
    # Evaluate
    print("📈 Evaluating model...")
    metrics = evaluate_model(model, X_test, y_test)
    print(f"RMSE: {metrics['rmse']:.2f}")
    print(f"R² Score: {metrics['r2_score']:.4f}\n")
    
    # Save model
    model_path = os.path.join(os.path.dirname(__file__), 'aqi_model.pkl')
    save_model(model, model_path)
    print(f"✓ Model saved to {model_path}\n")
    
    # Save training data
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'aqi_dataset.csv')
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    df.to_csv(csv_path, index=False)
    print(f"✓ Training data saved to {csv_path}\n")
    
    print("✅ Training complete!")

if __name__ == "__main__":
    main()

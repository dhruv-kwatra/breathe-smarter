# Breathe Smarter - ML Model Training Guide

## Overview
This directory contains the machine learning pipeline for AQI prediction.

## Files

- `train_model.py` - Main training script
- `aqi_model.pkl` - Trained model (generated after training)

## Training Data

Training data is stored in `../data/aqi_dataset.csv` with columns:
- `temperature` - Ambient temperature (°C)
- `humidity` - Relative humidity (%)
- `wind_speed` - Wind speed (m/s)
- `current_aqi` - Current AQI value
- `future_aqi` - Future AQI value (target)

## Running Training

```bash
python train_model.py
```

### What Happens
1. Loads or generates sample data
2. Splits into training/test sets (80/20)
3. Trains Random Forest model
4. Evaluates performance
5. Saves model to `aqi_model.pkl`

## Model Details

### Algorithm
- **Type:** Random Forest Regressor
- **Trees:** 100
- **Max Depth:** 15
- **Optimization:** All CPU cores

### Features
1. Temperature
2. Humidity
3. Wind Speed
4. Current AQI

### Performance Metrics
- **RMSE:** Root Mean Squared Error
- **R² Score:** Coefficient of determination

## Prediction Function

Located in `../backend/model.py`:

```python
from model import get_prediction

features = {
    "temperature": 25,
    "humidity": 55,
    "wind_speed": 5,
    "current_aqi": 100
}

pred_1h, pred_2h, pred_3h = get_prediction(features)
```

## Improving the Model

### 1. Add More Training Data
- Collect real AQI data over time
- Use historical data from WAQI
- Ensure diverse geographic locations

### 2. Feature Engineering
```python
# Add seasonal features
data['month'] = pd.to_datetime(data['timestamp']).dt.month
data['hour'] = pd.to_datetime(data['timestamp']).dt.hour
data['day_of_week'] = pd.to_datetime(data['timestamp']).dt.dayofweek

# Add lag features
data['aqi_lag_1h'] = data['current_aqi'].shift(1)
data['aqi_lag_3h'] = data['current_aqi'].shift(3)
```

### 3. Advanced Models
```python
# Try XGBoost
from xgboost import XGBRegressor

model = XGBRegressor(n_estimators=100, learning_rate=0.1)
model.fit(X_train, y_train)

# Try LSTM (time series)
from tensorflow.keras import Sequential
from tensorflow.keras.layers import LSTM, Dense

model = Sequential([
    LSTM(50, input_shape=(X_train.shape[1], 1)),
    Dense(1)
])
```

### 4. Hyperparameter Tuning
```python
from sklearn.model_selection import GridSearchCV

params = {
    'n_estimators': [50, 100, 200],
    'max_depth': [10, 15, 20],
    'min_samples_split': [2, 5, 10]
}

grid_search = GridSearchCV(RandomForestRegressor(), params, cv=5)
grid_search.fit(X_train, y_train)
best_model = grid_search.best_estimator_
```

## Model Evaluation

### Cross-Validation
```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5, scoring='r2')
print(f"Average R² Score: {scores.mean():.4f}")
print(f"Std Dev: {scores.std():.4f}")
```

### Prediction Analysis
```python
y_pred = model.predict(X_test)
residuals = y_test - y_pred

print(f"Mean Residual: {residuals.mean():.2f}")
print(f"Max Error: {residuals.abs().max():.2f}")
```

## Model Deployment

### Saving the Model
```python
import joblib
joblib.dump(model, 'aqi_model.pkl')
```

### Loading the Model
```python
import joblib
model = joblib.load('aqi_model.pkl')
predictions = model.predict(new_data)
```

### Version Control
Keep track of model versions:
- `aqi_model_v1.pkl` - Initial model
- `aqi_model_v2.pkl` - After tuning
- `aqi_model_latest.pkl` - Current production

## Monitoring

### Track Performance Over Time
```python
# Log predictions and actual values
import logging

logging.basicConfig(filename='predictions.log')
logger = logging.getLogger(__name__)

logger.info(f"Predicted: {pred}, Actual: {actual}, Error: {abs(pred - actual)}")
```

### Automated Retraining
- Schedule weekly retraining with new data
- Compare new model with old model
- Deploy if performance improves
- Keep previous model as fallback

## Advanced Techniques

### Ensemble Methods
Combine multiple models:
```python
from sklearn.ensemble import VotingRegressor

rf = RandomForestRegressor()
xgb = XGBRegressor()
lr = LinearRegression()

ensemble = VotingRegressor([('rf', rf), ('xgb', xgb), ('lr', lr)])
ensemble.fit(X_train, y_train)
```

### Transfer Learning
Use pre-trained models from similar domains:
- Weather prediction models
- Pollution level models
- Time series forecasting models

### Data Augmentation
Generate synthetic data to improve model:
```python
from sklearn.utils import resample

# Upsample minority class
upsampled = resample(X, n_samples=len(X)*2)
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Model not found | Train model first with `python train_model.py` |
| Poor predictions | Add more training data or features |
| Overfitting | Reduce max_depth or add regularization |
| Underfitting | Increase model complexity |
| Slow training | Use fewer trees or reduce max_depth |

---

**Created:** March 2024  
**Version:** 1.0.0

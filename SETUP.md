# Breathe Smarter - Complete Project Setup Guide

## 📋 Project Overview
Breathe Smarter is an AI-powered platform that provides hyperlocal air quality insights combining:
- Real-time pollution data (WAQI API)
- Weather data (OpenWeather API)
- Machine Learning predictions
- Interactive maps and health recommendations

## 🏗️ Project Structure

```
breathe-smarter/
├── backend/               # FastAPI backend server
│   ├── app.py            # Main application entry point
│   ├── api.py            # API endpoints
│   ├── model.py          # ML model management
│   ├── data_collector.py # Data collection from APIs
│   ├── requirements.txt  # Python dependencies
│   └── .env.example      # Environment variables template
├── frontend/             # React frontend
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── App.js       # Main app component
│   │   ├── App.css      # Styles
│   │   └── index.js     # Entry point
│   ├── public/
│   │   └── index.html   # HTML template
│   ├── package.json     # Node dependencies
│   ├── tailwind.config.js
│   └── postcss.config.js
├── data/                # Data storage
│   └── aqi_dataset.csv  # Training data
├── model/               # ML models
│   ├── train_model.py   # Model training script
│   └── aqi_model.pkl    # Trained model (generated)
└── README.md           # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- API Keys:
  - WAQI API Key: https://waqi.info/api/
  - OpenWeather API Key: https://openweathermap.org/api

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your API keys:
   ```
   WAQI_API_KEY=your_waqi_key
   OPENWEATHER_API_KEY=your_openweather_key
   ```

5. **Train the model (optional)**
   ```bash
   cd ../model
   python train_model.py
   cd ../backend
   ```

6. **Run the backend server**
   ```bash
   python app.py
   ```
   Server will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```
   Frontend will open at `http://localhost:3000`

## 📡 API Endpoints

### Get Current AQI
```
GET /aqi?latitude=28.7041&longitude=77.1025&city=Delhi
```

### Get AQI Prediction
```
GET /predict?latitude=28.7041&longitude=77.1025&city=Delhi
```

### Get Health Advice
```
GET /health-advice?aqi=150
```

### Get Location AQI
```
GET /location-aqi?city=Delhi
```

### Health Check
```
GET /health
```

## 🤖 ML Model

The AQI prediction model is trained using Random Forest Regressor with features:
- Temperature
- Humidity
- Wind Speed
- Current AQI

### Training Data
Generated synthetic data with realistic correlations based on meteorological principles.

### Model Performance
The model predicts AQI values for the next 1-3 hours with RMSE < 15 points.

## 🎨 Frontend Features

### Components
1. **SearchBar** - Search for locations
2. **AQICard** - Display current AQI and weather info
3. **PredictionChart** - Show AQI trends
4. **HealthAdvice** - Display health recommendations
5. **Map** - Interactive location map

### Tech Stack
- React 18
- Tailwind CSS
- Chart.js for graphs
- Leaflet for maps

## 📊 Key Features

### 1. Hyperlocal AQI Map
- Interactive map showing pollution levels
- Street-level air quality data
- Marker-based visualization

### 2. AI AQI Prediction
- Predict next 1-3 hours of AQI
- Machine learning based
- Trend analysis

### 3. Smart Alerts
- AQI worsening notifications
- Health recommendations
- Status indicators

### 4. Health Suggestions
| AQI Range | Status | Advice |
|-----------|--------|--------|
| 0-50 | Good | Safe for all activities |
| 50-100 | Moderate | Sensitive groups may be affected |
| 100-150 | Unhealthy for Sensitive Groups | Reduce outdoor activity |
| 150-200 | Unhealthy | Wear mask if outdoors |
| 200+ | Very Unhealthy/Hazardous | Avoid outdoor exposure |

## 🔧 Configuration

### Environment Variables
Create `.env` file in backend directory:
```
WAQI_API_KEY=your_key
OPENWEATHER_API_KEY=your_key
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB=breathe_smarter
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
```

### Tailwind CSS
Configure in `frontend/tailwind.config.js` for custom styling.

## 📱 Demo Flow

1. **Enter Location**
   - Search for any city or coordinates
   
2. **View Current AQI**
   - See real-time air quality index
   - View pollution details (PM2.5, PM10)
   
3. **Check Predictions**
   - AI predicts AQI for next 3 hours
   - See trend (worsening/improving)
   
4. **View Map**
   - Interactive map with location marker
   - Helps identify pollution zones
   
5. **Get Health Advice**
   - Personalized recommendations
   - Activity suggestions

## 🧪 Testing

### Test API Endpoints
```bash
curl http://localhost:8000/health
curl http://localhost:8000/location-aqi?city=Delhi
```

### Test Model
```bash
cd model
python train_model.py
```

## 🚢 Deployment

### Backend (Heroku)
1. Create Procfile:
   ```
   web: uvicorn app:app --host 0.0.0.0 --port $PORT
   ```

2. Deploy:
   ```bash
   git push heroku main
   ```

### Frontend (Vercel/Netlify)
```bash
cd frontend
npm run build
# Deploy the build folder
```

## 📝 Development Notes

### Adding New Features
1. Update API endpoints in `backend/api.py`
2. Create new React components in `frontend/src/components/`
3. Update model if needed with new features
4. Test with curl or Postman

### Data Collection
- Uses WAQI for real-time AQI data
- OpenWeather for weather data
- Can be extended to MongoDB for persistent storage

### Model Improvements
- Add seasonal features
- Incorporate historical data
- Use LSTM for time-series prediction
- Implement ensemble methods

## 📞 Support

For issues or questions:
1. Check API keys are valid
2. Ensure both servers are running
3. Check CORS settings for frontend
4. Verify network connectivity to APIs

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to submit pull requests and issues!

---

**Last Updated:** March 16, 2024
**Version:** 1.0.0

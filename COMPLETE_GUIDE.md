# Breathe Smarter - Complete Project Guide

## 🎯 Project Overview

Breathe Smarter is an **AI-powered platform** that provides hyperlocal air quality insights using real-time data and machine learning.

### Core Features
1. **Hyperlocal AQI Map** - Street-level pollution data visualization
2. **AI Prediction** - Forecast AQI for next 1-3 hours
3. **Smart Alerts** - Notifications for air quality changes
4. **Health Advice** - Personalized recommendations based on AQI

---

## 📂 Complete Project Structure

```
breathe-smarter/
│
├── 📁 backend/                      # FastAPI Backend Server
│   ├── app.py                       # Main application (Entry point)
│   ├── api.py                       # API endpoints and routes
│   ├── model.py                     # ML model loading/prediction
│   ├── data_collector.py            # API data collection
│   ├── test_api.py                  # API unit tests
│   ├── test_data.py                 # Data collector tests
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment variables template
│   ├── Procfile                     # Heroku deployment config
│   ├── API_DOCS.md                  # API documentation
│   ├── setup.sh                     # Linux/Mac setup script
│   └── setup.bat                    # Windows setup script
│
├── 📁 frontend/                     # React Frontend Dashboard
│   ├── 📁 src/
│   │   ├── 📁 components/           # React Components
│   │   │   ├── SearchBar.js         # Location search
│   │   │   ├── AQICard.js           # AQI display card
│   │   │   ├── PredictionChart.js   # 3-hour prediction graph
│   │   │   ├── HealthAdvice.js      # Health recommendations
│   │   │   └── Map.js               # Interactive Leaflet map
│   │   ├── App.js                   # Main app component
│   │   ├── App.css                  # Component styles
│   │   ├── index.js                 # Entry point
│   │   └── index.css                # Global styles
│   ├── 📁 public/
│   │   └── index.html               # HTML template
│   ├── package.json                 # Node.js dependencies
│   ├── tailwind.config.js           # Tailwind CSS config
│   ├── postcss.config.js            # PostCSS config
│   ├── FRONTEND.md                  # Frontend documentation
│   ├── setup.sh                     # Linux/Mac setup
│   └── setup.bat                    # Windows setup
│
├── 📁 data/                         # Data Storage
│   └── aqi_dataset.csv              # Sample training data
│
├── 📁 model/                        # ML Model Pipeline
│   ├── train_model.py               # Model training script
│   ├── aqi_model.pkl                # Trained model (generated)
│   └── MODEL_GUIDE.md               # ML documentation
│
├── 📁 .github/
│   └── 📁 workflows/
│       └── ci-cd.yml                # GitHub Actions CI/CD
│
├── 🗂️ Root Documentation
│   ├── README.md                    # Original project brief
│   ├── SETUP.md                     # Comprehensive setup guide
│   ├── QUICKSTART.md                # Quick reference
│   ├── setup.py                     # Automated setup script
│   ├── .gitignore                   # Git ignore rules
│   └── package.json                 # Root package metadata
```

---

## 🚀 Getting Started (5 Minutes)

### Prerequisites
- Python 3.8+
- Node.js 16+
- API Keys (free):
  - [WAQI API](https://waqi.info/api/)
  - [OpenWeather API](https://openweathermap.org/api)

### Quick Setup on Windows

**Terminal 1 - Backend:**
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your API keys
python app.py
```

**Terminal 2 - Frontend:**
```powershell
cd frontend
npm install
npm start
```

### Quick Setup on macOS/Linux

**Terminal 1 - Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install
npm start
```

### Access the Application
- **Frontend:** http://localhost:3000
- **Backend:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

---

## 📡 API Endpoints Reference

### 1. Health Check
```bash
GET http://localhost:8000/health
```
Response: `{"status": "healthy"}`

### 2. Get Current AQI
```bash
GET http://localhost:8000/aqi?latitude=28.7041&longitude=77.1025&city=Delhi
```

### 3. Predict Future AQI
```bash
GET http://localhost:8000/predict?latitude=28.7041&longitude=77.1025&city=Delhi
```

### 4. Get Health Advice
```bash
GET http://localhost:8000/health-advice?aqi=150
```

### 5. Get City AQI
```bash
GET http://localhost:8000/location-aqi?city=Delhi
```

---

## 🤖 ML Model Training

Train the AQI prediction model:

```bash
cd model
python train_model.py
```

This will:
- Generate or load training data
- Train Random Forest model
- Save model to `aqi_model.pkl`
- Display performance metrics (RMSE, R² Score)

---

## 🧪 Testing

### Run Backend Tests
```bash
cd backend
pip install pytest
pytest test_api.py -v
```

### Run Frontend Tests
```bash
cd frontend
npm test
```

---

## 🔑 Environment Configuration

Create `backend/.env`:
```env
# APIs
WAQI_API_KEY=your_waqi_key_here
OPENWEATHER_API_KEY=your_openweather_key_here

# MongoDB (Optional)
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB=breathe_smarter

# Server
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
```

---

## 🎨 Technology Stack

### Backend
- **Framework:** FastAPI
- **Server:** Uvicorn
- **ML:** scikit-learn, pandas
- **APIs:** WAQI, OpenWeather
- **Database:** MongoDB (optional)

### Frontend
- **Framework:** React 18
- **Styling:** Tailwind CSS
- **Charts:** Chart.js
- **Maps:** Leaflet.js
- **HTTP:** Axios

### DevOps
- **Version Control:** Git
- **CI/CD:** GitHub Actions
- **Deployment:** Heroku, Vercel, Netlify

---

## 📊 Demo Walkthrough

### Step 1: Search for Location
![Step 1]
- Enter city name or coordinates
- Click "Search" button

### Step 2: View Current AQI
![Step 2]
- See real-time AQI value
- View color-coded status
- Check PM2.5, PM10 levels

### Step 3: Check Prediction
![Step 3]
- View 3-hour AQI forecast
- See trend (improving/worsening)
- Interactive chart visualization

### Step 4: Get Health Advice
![Step 4]
- Read personalized recommendations
- Understand health implications
- Plan outdoor activities

### Step 5: Explore Map
![Step 5]
- Interactive map with markers
- Location coordinates displayed
- Easy navigation

---

## 🚢 Deployment Guide

### Deploy Backend to Heroku

```bash
# Create Heroku app
heroku create breathe-smarter-backend

# Add environment variables
heroku config:set WAQI_API_KEY=your_key
heroku config:set OPENWEATHER_API_KEY=your_key

# Deploy
cd backend
git subtree push --prefix backend heroku main
```

### Deploy Frontend to Vercel

```bash
cd frontend
npm install -g vercel
vercel --prod
```

### Deploy Frontend to Netlify

```bash
cd frontend
npm run build
# Connect your git repo to Netlify dashboard
# Netlify automatically deploys on push
```

---

## 📈 Performance Optimization

### Backend
- ✅ Cache API responses (Redis)
- ✅ Use database indexing
- ✅ Implement rate limiting
- ✅ Batch data requests

### Frontend
- ✅ Lazy load components
- ✅ Optimize images
- ✅ Minimize bundle size
- ✅ Use code splitting

### ML Model
- ✅ Use appropriate model complexity
- ✅ Implement cross-validation
- ✅ Regular model retraining
- ✅ A/B test improvements

---

## 🔐 Security Best Practices

- ✅ Never commit `.env` files
- ✅ Use HTTPS in production
- ✅ Validate all user inputs
- ✅ Implement API rate limiting
- ✅ Use secure headers
- ✅ Rotate API keys regularly
- ✅ Keep dependencies updated

---

## 🐛 Troubleshooting

### Issue: "Module not found"
**Solution:** Run `pip install -r requirements.txt`

### Issue: API returns 400 error
**Solution:** Check API keys are valid and configured in `.env`

### Issue: CORS error
**Solution:** Ensure backend CORS is configured for your frontend URL

### Issue: Port already in use
**Solution:** Change port or kill process using the port

### Issue: Frontend won't load
**Solution:** Check backend is running and accessible

---

## 📚 Additional Resources

- **Full Setup Guide:** `SETUP.md`
- **Quick Reference:** `QUICKSTART.md`
- **API Documentation:** `backend/API_DOCS.md`
- **Frontend Guide:** `frontend/FRONTEND.md`
- **ML Model Guide:** `model/MODEL_GUIDE.md`

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📋 Development Checklist

- [ ] Clone repository
- [ ] Set up backend with virtual environment
- [ ] Configure API keys in `.env`
- [ ] Set up frontend with npm
- [ ] Train ML model
- [ ] Run backend server
- [ ] Run frontend development server
- [ ] Test all endpoints
- [ ] Run unit tests
- [ ] Deploy to production

---

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [scikit-learn Guide](https://scikit-learn.org/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Leaflet.js](https://leafletjs.com/)

---

## 📞 Support & Questions

For issues or questions:
1. Check troubleshooting section
2. Review relevant documentation
3. Check existing GitHub issues
4. Create new issue with details

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

- WAQI for air quality data
- OpenWeather for weather data
- Open source community

---

**Project Status:** ✅ Active  
**Version:** 1.0.0  
**Last Updated:** March 2024  
**Created by:** Your Team

---

### 🎉 Ready to Start?

Run the automated setup:
```bash
python setup.py
```

Then follow the prompts to get started!

**Happy coding! 🚀**

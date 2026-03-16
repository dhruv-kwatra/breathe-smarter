# Breathe Smarter - Quick Reference Guide

## 📂 File Structure at a Glance

| Directory | Purpose |
|-----------|---------|
| `backend/` | FastAPI server and ML models |
| `frontend/` | React dashboard and UI |
| `data/` | Training datasets |
| `model/` | ML model training scripts |

## 🚀 Start the Project

**Terminal 1 - Backend:**
```bash
cd backend
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

## 📍 URLs

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs (Swagger UI)

## 🔑 API Keys Needed

1. **WAQI API** - Get from https://waqi.info/api/
2. **OpenWeather API** - Get from https://openweathermap.org/api

Add to `backend/.env`:
```
WAQI_API_KEY=your_key
OPENWEATHER_API_KEY=your_key
```

## 💾 Database Setup (Optional)

For production with MongoDB:
```bash
# Install MongoDB
# Add to backend/.env:
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB=breathe_smarter
```

## 🤖 Train ML Model

```bash
cd model
python train_model.py
```

This generates `aqi_model.pkl` used for predictions.

## 📊 Testing APIs

### Using curl (Windows PowerShell):
```powershell
curl.exe http://localhost:8000/health
curl.exe "http://localhost:8000/location-aqi?city=Delhi"
```

### Using Postman:
1. Import endpoints from `http://localhost:8000/docs`
2. Test each endpoint
3. Verify responses

## 🔍 Common Issues

| Issue | Solution |
|-------|----------|
| CORS error | Ensure backend CORS is configured |
| API key error | Check .env file and valid keys |
| Port already in use | Change port in app.py or kill process |
| Module not found | Run `pip install -r requirements.txt` |
| Map not showing | Check Leaflet CDN is accessible |

## 📦 Key Dependencies

**Backend:**
- FastAPI
- scikit-learn
- pandas
- requests

**Frontend:**
- React
- Tailwind CSS
- Chart.js
- Leaflet

## 🎯 Demo Flow

1. Go to http://localhost:3000
2. Search for a city (e.g., "Delhi")
3. View current AQI
4. Check 3-hour prediction
5. Read health recommendations
6. Explore the interactive map

## 📈 Performance Tips

1. Cache API responses (frontend)
2. Batch data requests
3. Use database indexing (if MongoDB)
4. Implement pagination for large datasets
5. Compress images and assets

## 🔐 Security Checklist

- [ ] Store API keys in .env (never commit)
- [ ] Use HTTPS in production
- [ ] Enable CORS for specific origins only
- [ ] Validate all user inputs
- [ ] Rate limit API endpoints
- [ ] Use environment variables for secrets

## 📚 Documentation

- API: See `backend/API_DOCS.md`
- Frontend: See `frontend/FRONTEND.md`
- Setup: See `SETUP.md`

## 🚀 Deployment Checklist

- [ ] Test all features locally
- [ ] Update API endpoints for production
- [ ] Add environment variables
- [ ] Build frontend: `npm run build`
- [ ] Deploy backend to cloud (Heroku, AWS, etc.)
- [ ] Deploy frontend (Vercel, Netlify, etc.)
- [ ] Configure domain names
- [ ] Set up SSL certificates
- [ ] Monitor logs and errors

## 💡 Future Enhancements

1. Mobile app (React Native)
2. Push notifications
3. Historical data analysis
4. Advanced prediction models (LSTM)
5. Multi-language support
6. Dark mode theme
7. Export data to CSV/PDF
8. Community reporting

---

**Version:** 1.0.0  
**Last Updated:** March 16, 2024

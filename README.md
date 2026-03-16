🌱 Project Overview
Breathe Smarter is a platform that provides hyperlocal air quality insights using AI.
It combines real-time pollution data, weather data, and machine learning to:

Predict AQI for specific locations

Provide health recommendations

Show interactive maps and alerts

Help people make smarter decisions about outdoor activities

Example:
Instead of saying “Delhi AQI = 250”, your system can say
➡️ “AQI near your school = 180 and rising in the next 2 hours.”

👥 Work Division (4 Members)
1️⃣ Data & API Engineer
Responsibilities

Collect air quality and weather data

Build data pipeline

Tasks

Use APIs:

OpenWeather API (weather)

WAQI API (Air Quality Index)

Fetch:

PM2.5

PM10

Temperature

Humidity

Wind speed

Store data in:

CSV / JSON

Or database (MongoDB / Firebase)

Output

Clean dataset

API endpoints for frontend

2️⃣ AI / Machine Learning Engineer
Responsibilities

Build AQI prediction model

Tasks

Data preprocessing

Feature selection

Train ML model

Possible Models

Linear Regression

Random Forest

XGBoost

LSTM (advanced)

Prediction

Input:
Temperature
Humidity
Wind speed
Past AQI

Output:
Predicted AQI next 1–3 hours
Tools

Python

Scikit‑learn

Pandas

TensorFlow (optional)

Output

Trained model

Prediction API

3️⃣ Backend Developer
Responsibilities

Connect data + AI + frontend

Tasks
Build backend using:

Option 1

Flask

Option 2

FastAPI

Endpoints:

/getAQI
/predictAQI
/getHealthAdvice
/getLocationAQI
Example response:

{
 "location": "Sector 21",
 "AQI": 178,
 "prediction": 195,
 "status": "Unhealthy"
}
Output
Working API server.

4️⃣ Frontend & UI Developer
Responsibilities
Build dashboard and user interface

Features

AQI map

Location search

AQI prediction graph

Health recommendations

Tech Stack

React

HTML + CSS

Tailwind

Mapbox / Leaflet

UI Components:

AQI meter

Map with pollution markers

Prediction chart

Health advice card

🧠 AI Logic (Core Feature)
Steps:

1️⃣ Collect past AQI + weather data
2️⃣ Clean the data
3️⃣ Train model

Example:

X = temperature, humidity, wind speed
Y = AQI
4️⃣ Train model
5️⃣ Predict AQI

Example output:

Current AQI: 170
Predicted AQI (2 hrs): 195
🗺 Key Features to Show Judges
1️⃣ Hyperlocal AQI Map
Shows pollution street-by-street

2️⃣ AI AQI Prediction
Predict next 1–3 hours.

3️⃣ Smart Alerts
Example:
⚠️ “Air quality worsening in your area.”

4️⃣ Health Suggestions
AQI	Advice
0–50	Safe
50–100	Moderate
100–150	Sensitive people avoid outdoor activity
150–200	Wear mask
200+	Avoid outdoor exposure
⚙️ Suggested Tech Stack
Frontend

React

Tailwind

Chart.js

Leaflet Map

Backend

FastAPI / Flask

AI

Python

Scikit-learn

Pandas

Database

Firebase / MongoDB

APIs

WAQI API

OpenWeather API

🪜 Step‑by‑Step Development Plan
Step 1
Collect AQI data from API.

Step 2
Store dataset.

Step 3
Train ML model.

Step 4
Create prediction API.

Step 5
Build frontend dashboard.

Step 6
Integrate map visualization.

Step 7
Add health alerts.

Step 8
Final testing.

🎤 Demo Flow for Judges
1️⃣ Enter location
2️⃣ See current AQI
3️⃣ See AI prediction
4️⃣ View pollution map
5️⃣ Get health advice

Example:

Location: Delhi University

Current AQI: 165
Predicted AQI: 190 (2 hours)

Advice:
Avoid outdoor exercise
Wear mask
⭐ Bonus Features (Hackathon Boost)
If time permits:

Mobile notifications

AQI heatmap

School safety alerts

Route planner with lowest pollution

🧾 Example Project Structure
breathe-smarter/
   backend/
       app.py
       model.py
       api.py
   frontend/
       src/
       components/
   data/
       aqi_dataset.csv
   model/
       aqi_model.pkl
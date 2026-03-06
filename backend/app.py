from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from api import router as api_router
from model import get_prediction

load_dotenv()

app = FastAPI(
    title="Breathe Smarter API",
    description="Hyperlocal Air Quality Prediction API",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(api_router)

@app.get("/")
async def root():
    return {
        "message": "Welcome to Breathe Smarter API",
        "endpoints": {
            "get_aqi": "/aqi?location=latitude,longitude",
            "predict_aqi": "/predict?location=latitude,longitude",
            "health_advice": "/health-advice?aqi=value",
            "location_aqi": "/location-aqi?city=city_name"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

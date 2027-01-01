from fastapi import FastAPI
from backend.app.api.health import router as health_router

app = FastAPI(
    title="AI Attendance System",
    description="An intelligent attendance management system using facial recognition and voice biometrics.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Attendance System!",
        "status": "Backend is running successfully",
        "version": "1.0.0"
    }


app.include_router(health_router)
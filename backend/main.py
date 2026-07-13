from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database.database import engine, Base
from backend.api import auth

# Create database tables (in a real app, use Alembic migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="NutriScan AI API", version="1.0.0")

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])

from backend.models import models, schemas
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database.database import get_db

@app.get("/")
def read_root():
    return {"message": "Welcome to NutriScan AI API"}

# --- Profile APIs ---
@app.post("/api/profile", response_model=schemas.HealthProfileResponse)
def create_profile(profile: schemas.HealthProfileCreate, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    db_profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).first()
    if db_profile:
        # Update existing
        for key, value in profile.dict().items():
            setattr(db_profile, key, value)
        db_profile.bmi = profile.weight_kg / ((profile.height_cm / 100) ** 2)
        db_profile.target_calories = 2000 # Mock calculation
        db.commit()
        db.refresh(db_profile)
        return db_profile
    
    bmi = profile.weight_kg / ((profile.height_cm / 100) ** 2)
    target_calories = 2000 # Mock calculation
    new_profile = models.HealthProfile(**profile.dict(), user_id=current_user.id, bmi=bmi, target_calories=target_calories)
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile

@app.get("/api/profile", response_model=schemas.HealthProfileResponse)
def get_profile(db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    profile = db.query(models.HealthProfile).filter(models.HealthProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile

# --- Scans APIs ---
@app.post("/api/scans")
def save_scan(scan_data: dict, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    new_scan = models.FoodScan(
        user_id=current_user.id,
        product_name=scan_data.get("product_name", "Unknown"),
        nutriscore=scan_data.get("nutriscore", "N/A"),
        health_score=scan_data.get("health_score", 50.0),
        ingredients=scan_data.get("ingredients", ""),
        health_impact=scan_data.get("health_impact", ""),
        groq_analysis=scan_data.get("groq_analysis", "")
    )
    db.add(new_scan)
    db.commit()
    return {"message": "Scan saved successfully"}

@app.get("/api/scans")
def get_scans(db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    scans = db.query(models.FoodScan).filter(models.FoodScan.user_id == current_user.id).order_by(models.FoodScan.scan_date.desc()).all()
    return scans

# --- Tracker APIs ---
@app.post("/api/tracker", response_model=schemas.DailyTrackerResponse)
def log_meal(tracker: schemas.DailyTrackerCreate, db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    new_log = models.DailyTracker(**tracker.dict(), user_id=current_user.id)
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return new_log

@app.get("/api/tracker")
def get_tracker(db: Session = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    logs = db.query(models.DailyTracker).filter(models.DailyTracker.user_id == current_user.id).all()
    return logs


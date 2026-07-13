from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime, date

# --- User Schemas ---
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True

# --- Auth Schemas ---
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# --- Health Profile Schemas ---
class HealthProfileCreate(BaseModel):
    age: int
    gender: str
    height_cm: float
    weight_kg: float
    activity_level: str
    medical_conditions: Optional[str] = None
    food_preferences: Optional[str] = None

class HealthProfileResponse(HealthProfileCreate):
    id: int
    bmi: float
    target_calories: float

    class Config:
        from_attributes = True

# --- Nutrition Tracking Schemas ---
class FoodScanResponse(BaseModel):
    id: int
    product_name: str
    nutriscore: str
    health_score: float
    ingredients: str
    health_impact: str
    groq_analysis: str
    scan_date: datetime

    class Config:
        from_attributes = True

class DailyTrackerCreate(BaseModel):
    date: date
    meal_type: str
    food_items: str
    total_calories: float
    protein_g: float
    fat_g: float
    carbs_g: float
    fiber_g: float
    sugar_g: float

class DailyTrackerResponse(DailyTrackerCreate):
    id: int

    class Config:
        from_attributes = True

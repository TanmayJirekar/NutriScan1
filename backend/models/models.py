from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime, Text, Date
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

    profile = relationship("HealthProfile", back_populates="user", uselist=False)
    scans = relationship("FoodScan", back_populates="user")
    activities = relationship("ActivityLog", back_populates="user")
    trackers = relationship("DailyTracker", back_populates="user")

class HealthProfile(Base):
    __tablename__ = "health_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    age = Column(Integer)
    gender = Column(String(20))
    height_cm = Column(Float)
    weight_kg = Column(Float)
    bmi = Column(Float)
    activity_level = Column(String(50))
    medical_conditions = Column(Text)
    food_preferences = Column(Text)
    target_calories = Column(Float)

    user = relationship("User", back_populates="profile")

class FoodScan(Base):
    __tablename__ = "food_scans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    product_name = Column(String(255))
    image_url = Column(String(255), nullable=True)
    scan_date = Column(DateTime, default=datetime.utcnow)
    nutriscore = Column(String(5))
    health_score = Column(Float) # 0-100
    ingredients = Column(Text)
    health_impact = Column(Text)
    groq_analysis = Column(Text)
    
    user = relationship("User", back_populates="scans")
    nutrient_analysis = relationship("NutrientAnalysis", back_populates="scan", uselist=False)

class NutrientAnalysis(Base):
    __tablename__ = "nutrient_analysis"

    id = Column(Integer, primary_key=True, index=True)
    scan_id = Column(Integer, ForeignKey("food_scans.id"))
    calories = Column(Float)
    sugar_g = Column(Float)
    sodium_mg = Column(Float)
    protein_g = Column(Float)
    fiber_g = Column(Float)
    fat_g = Column(Float)
    carbs_g = Column(Float)

    scan = relationship("FoodScan", back_populates="nutrient_analysis")

class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(Date)
    activity_type = Column(String(100)) # Walking, Running, Gym, Yoga, Water Intake, Sleep
    duration_minutes = Column(Integer)
    calories_burned = Column(Float)
    amount_value = Column(Float) # For water intake (L) or sleep (Hrs)

    user = relationship("User", back_populates="activities")

class HealthPrediction(Base):
    __tablename__ = "health_predictions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    prediction_date = Column(DateTime, default=datetime.utcnow)
    disease_type = Column(String(100)) # Diabetes, Obesity, Heart Disease, etc.
    risk_level = Column(String(50)) # Low, Medium, High
    probability = Column(Float)
    factors = Column(Text)

class DailyTracker(Base):
    __tablename__ = "daily_tracker"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(Date)
    meal_type = Column(String(50)) # Breakfast, Lunch, Dinner, Snacks
    food_items = Column(Text)
    total_calories = Column(Float)
    protein_g = Column(Float)
    fat_g = Column(Float)
    carbs_g = Column(Float)
    fiber_g = Column(Float)
    sugar_g = Column(Float)

    user = relationship("User", back_populates="trackers")

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    recommendation_type = Column(String(100)) # Meal Plan, Fitness, General
    content = Column(Text)
    generated_at = Column(DateTime, default=datetime.utcnow)

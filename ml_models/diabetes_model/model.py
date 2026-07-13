import os
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")

def train_mock_model():
    """Trains a mock model for diabetes prediction."""
    # Features: [Age, BMI, GlucoseLevel, BloodPressure]
    # Target: 0 (Low Risk), 1 (Medium Risk), 2 (High Risk)
    
    # Generate some dummy data
    np.random.seed(42)
    X = np.random.rand(100, 4) * [80, 40, 200, 140] # Age 0-80, BMI 0-40, Glucose 0-200, BP 0-140
    y = np.random.randint(0, 3, 100)
    
    model = RandomForestClassifier(n_estimators=10)
    model.fit(X, y)
    
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    
    print("Mock Diabetes Model trained and saved.")

def predict_diabetes_risk(features: list) -> dict:
    """
    features: [age, bmi, glucose, blood_pressure]
    """
    if not os.path.exists(MODEL_PATH):
        train_mock_model()
        
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
        
    prediction = model.predict([features])[0]
    probabilities = model.predict_proba([features])[0]
    
    classes = ["Low", "Medium", "High"]
    risk_level = classes[prediction]
    confidence = float(max(probabilities))
    
    return {
        "risk_level": risk_level,
        "confidence": confidence,
        "probability_distribution": probabilities.tolist()
    }

if __name__ == "__main__":
    train_mock_model()

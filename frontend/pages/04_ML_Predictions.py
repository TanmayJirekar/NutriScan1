import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from ml_models.diabetes_model.model import predict_diabetes_risk

st.set_page_config(page_title="Health Predictions", page_icon="🧬", layout="wide")

st.title("🧬 AI Health Risk Predictions")
st.write("Enter your health metrics to assess risks using our Machine Learning models.")

tab1, tab2, tab3 = st.tabs(["Diabetes Risk", "Obesity Risk", "Heart Disease"])

with tab1:
    st.subheader("Diabetes Risk Predictor")
    
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=1, max_value=120, value=30)
        bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=22.5)
    with col2:
        glucose = st.number_input("Fasting Glucose Level", min_value=50, max_value=300, value=95)
        bp = st.number_input("Blood Pressure (Systolic)", min_value=80, max_value=200, value=120)
        
    if st.button("Predict Diabetes Risk", type="primary"):
        with st.spinner("Analyzing parameters..."):
            features = [age, bmi, glucose, bp]
            result = predict_diabetes_risk(features)
            
            risk = result["risk_level"]
            confidence = result["confidence"] * 100
            
            if risk == "Low":
                st.success(f"Risk Level: {risk} (Confidence: {confidence:.1f}%)")
            elif risk == "Medium":
                st.warning(f"Risk Level: {risk} (Confidence: {confidence:.1f}%)")
            else:
                st.error(f"Risk Level: {risk} (Confidence: {confidence:.1f}%)")
                
            st.write("Factors analyzed: Age, BMI, Glucose, Blood Pressure.")
            st.info("Note: This is an AI prediction and not a medical diagnosis. Please consult a doctor.")

with tab2:
    st.subheader("Obesity Risk Predictor")
    st.write("Module under development. Will use XGBoost model based on diet and physical activity data.")

with tab3:
    st.subheader("Heart Disease Risk Predictor")
    st.write("Module under development. Will use Random Forest classifier.")

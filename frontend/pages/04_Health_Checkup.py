import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

st.set_page_config(page_title="Health Checkup", page_icon="🩺", layout="wide")

st.title("🩺 AI Health Checkup")
st.write("Enter your details below to predict your most likely medical condition using our advanced AI model.")

# --- Define paths to models ---
# The app is run from `d:\NutriScan AI`, so we point to `ml_models/health_risk_model/`
MODEL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'ml_models', 'health_risk_model'))

@st.cache_resource
def load_models():
    try:
        clf = joblib.load(os.path.join(MODEL_DIR, 'model.joblib'))
        scaler = joblib.load(os.path.join(MODEL_DIR, 'scaler.joblib'))
        
        # Load encoders
        encoders = {}
        cat_cols = ['Gender', 'Blood Type', 'Admission Type', 'Medication', 'Test Results', 'Insurance Provider']
        for col in cat_cols:
            encoders[col] = joblib.load(os.path.join(MODEL_DIR, f'le_{col}.joblib'))
            
        target_encoder = joblib.load(os.path.join(MODEL_DIR, 'le_target.joblib'))
        
        return clf, scaler, encoders, target_encoder
    except Exception as e:
        st.error(f"Error loading models: {e}. Please ensure the models are trained first.")
        return None, None, None, None

clf, scaler, encoders, target_encoder = load_models()

# --- Form UI ---
if clf:
    with st.form("health_checkup_form"):
        st.subheader("Patient Details")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            age = st.number_input("Age", min_value=1, max_value=120, value=30)
            gender = st.selectbox("Gender", options=["Male", "Female"])
            blood_type = st.selectbox("Blood Type", options=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"])
            billing_amount = st.number_input("Billing Amount ($)", min_value=0.0, value=1000.0, step=100.0)
            
        with col2:
            room_number = st.number_input("Room Number", min_value=1, max_value=1000, value=101)
            admission_type = st.selectbox("Admission Type", options=["Urgent", "Emergency", "Elective"])
            medication = st.selectbox("Medication", options=["Paracetamol", "Ibuprofen", "Aspirin", "Penicillin", "Lipitor"])
            test_results = st.selectbox("Test Results", options=["Normal", "Inconclusive", "Abnormal"])
            
        with col3:
            insurance_provider = st.selectbox("Insurance Provider", options=["Blue Cross", "Medicare", "Aetna", "UnitedHealthcare", "Cigna"])
            admission_duration = st.number_input("Admission Duration (Days)", min_value=0, max_value=365, value=5)
            
        submit_button = st.form_submit_button("Predict Medical Condition", use_container_width=True)
        
        if submit_button:
            with st.spinner("Analyzing your health parameters..."):
                # 1. Create Dataframe
                input_data = pd.DataFrame([{
                    'Age': age,
                    'Gender': gender,
                    'Blood Type': blood_type,
                    'Billing Amount': billing_amount,
                    'Room Number': room_number,
                    'Admission Type': admission_type,
                    'Medication': medication,
                    'Test Results': test_results,
                    'Insurance Provider': insurance_provider,
                    'Admission_Duration': admission_duration
                }])
                
                # 2. Encode categorical columns
                for col, encoder in encoders.items():
                    # Handle unseen labels just in case, though dropdowns prevent this
                    try:
                        input_data[col] = encoder.transform(input_data[col])
                    except ValueError:
                        # Fallback to 0 if something goes wrong
                        input_data[col] = 0
                        
                # 3. Scale numerical columns
                num_cols = ['Age', 'Billing Amount', 'Room Number', 'Admission_Duration']
                input_data[num_cols] = scaler.transform(input_data[num_cols])
                
                # 4. Predict
                # Make sure columns match the exact training order:
                features_order = ['Age', 'Gender', 'Blood Type', 'Billing Amount', 'Room Number', 
                                  'Admission Type', 'Medication', 'Test Results', 'Insurance Provider', 'Admission_Duration']
                input_data = input_data[features_order]
                
                prediction_encoded = clf.predict(input_data)
                
                # 5. Decode target
                prediction_label = target_encoder.inverse_transform(prediction_encoded)[0]
                
                # Determine color/icon based on result
                if prediction_label in ["Cancer", "Diabetes", "Hypertension", "Asthma"]:
                    st.error(f"### Predicted Condition: **{prediction_label}** ⚠️")
                    st.warning("We recommend consulting a healthcare professional immediately for further diagnostics and specialized care.")
                else:
                    st.warning(f"### Predicted Condition: **{prediction_label}**")
                    st.info("Consider adjusting your lifestyle, diet, or scheduling a routine checkup with your doctor.")
                    
                # Optionally show probabilities
                probs = clf.predict_proba(input_data)[0]
                prob_df = pd.DataFrame({
                    "Condition": target_encoder.classes_,
                    "Probability": [f"{p*100:.1f}%" for p in probs]
                }).sort_values(by="Probability", ascending=False)
                
                st.markdown("#### Confidence Breakdown:")
                st.dataframe(prob_df, use_container_width=True)
else:
    st.info("Please run `train_health_model.py` in the `ml_models` folder to generate the AI model before using this page.")

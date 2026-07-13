import streamlit as st
import time
import requests
import json
import sys
import os

# Add parent directory to path so we can import backend services directly for local MVP testing
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from backend.services.scanner_service import extract_text_from_image, scan_barcode
from backend.services.nutrition_service import calculate_nutriscore
from groq_service.nutrition_ai import analyze_nutrition

st.set_page_config(page_title="Food Scanner", page_icon="📷", layout="wide")

st.title("📷 Food Wrapper & Label Scanner")
st.write("Upload an image of a food label, ingredient list, or barcode to get a detailed nutritional breakdown.")

tab1, tab2 = st.tabs(["OCR Nutrition Scanner", "Barcode Scanner"])

with tab1:
    uploaded_file = st.file_uploader("Upload Nutrition Label or Ingredients Image", type=["jpg", "png", "jpeg"])
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="Uploaded Image", width=400)
        
        if st.button("Scan and Analyze", key="ocr_scan"):
            with st.spinner("Extracting text using OCR and analyzing with Groq AI..."):
                # Simulate loading for UX
                time.sleep(1.5)
                
                # Extract text
                image_bytes = uploaded_file.getvalue()
                extracted_text = extract_text_from_image(image_bytes)
                
                if extracted_text:
                    st.success("Text extracted successfully!")
                    
                    st.markdown("### 🤖 AI Analysis Results")
                    analysis = analyze_nutrition(extracted_text)
                    
                    if "error" in analysis:
                        st.error(f"Analysis failed: {analysis['error']}")
                        st.write("Fallback mock data displayed.")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                        st.subheader("Nutrient Explanation")
                        st.write(analysis.get("nutrient_explanation", "Data unavailable"))
                        
                        st.subheader("Ingredient Analysis")
                        st.write(analysis.get("ingredient_analysis", "Data unavailable"))
                        st.markdown("</div>", unsafe_allow_html=True)
                        
                    with col2:
                        st.markdown("<div class='glass-container'>", unsafe_allow_html=True)
                        st.subheader("Health Impact")
                        impacts = analysis.get("health_impact", {})
                        
                        st.markdown("**Positive:**")
                        for pos in impacts.get("positive", []):
                            st.markdown(f"- ✅ {pos}")
                            
                        st.markdown("**Negative:**")
                        for neg in impacts.get("negative", []):
                            st.markdown(f"- ⚠️ {neg}")
                            
                        st.subheader("Recommendation")
                        st.info(analysis.get("daily_recommendation", "N/A"))
                        st.markdown("</div>", unsafe_allow_html=True)
                        
                    # Mock Nutriscore display based on scan
                    st.markdown("### 🏆 NutriScore")
                    score = calculate_nutriscore(200, 15, 2, 100, 0, 1, 5) # Mock input values
                    score_lower = score.lower()
                    st.markdown(f"<h2>Score: <span class='score-{score_lower}'> {score} </span></h2>", unsafe_allow_html=True)

                else:
                    st.error("Could not extract text from the image. Please try a clearer image.")

with tab2:
    st.write("Scan a barcode to retrieve product information.")
    barcode_img = st.file_uploader("Upload Barcode Image", type=["jpg", "png", "jpeg"], key="barcode_upload")
    
    if barcode_img is not None:
        st.image(barcode_img, width=300)
        if st.button("Decode Barcode"):
            with st.spinner("Decoding..."):
                result = scan_barcode(barcode_img.getvalue())
                if result["status"] == "success":
                    st.success(f"Barcode Found: {result['barcode']} ({result['type']})")
                    st.json(result["mock_product_info"])
                else:
                    st.error(result["message"])

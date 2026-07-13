import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def get_groq_client():
    if not GROQ_API_KEY or GROQ_API_KEY == "mock_groq_key_for_now":
        return None # Return None if not properly configured
    return Groq(api_key=GROQ_API_KEY)

def analyze_nutrition(ocr_text: str) -> dict:
    client = get_groq_client()
    if not client:
        return {
            "nutrient_explanation": "Mock explanation: High sugar detected.",
            "ingredient_analysis": "Mock ingredient analysis: Contains preservatives.",
            "health_impact": {"positive": ["Protein"], "negative": ["Sugar", "Sodium"]},
            "daily_recommendation": "Mock: Consume occasionally."
        }
    
    prompt = f"""
    You are an expert AI Nutritionist. Analyze the following text extracted from a food wrapper/label using OCR.
    Extract key nutritional facts and provide an analysis in valid JSON format.
    
    OCR Text:
    {ocr_text}
    
    Return ONLY a JSON object with the following keys:
    - "nutrient_explanation": A brief explanation of the key nutrients found (e.g., "Sugar: 28g - High sugar intake...")
    - "ingredient_analysis": A brief analysis of ingredients, highlighting any harmful additives or allergens.
    - "health_impact": An object with "positive" (list of strings) and "negative" (list of strings) impacts.
    - "daily_recommendation": A short recommendation on consumption frequency.
    """
    
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        response_content = completion.choices[0].message.content
        return json.loads(response_content)
    except Exception as e:
        print(f"Groq API Error: {e}")
        return {
            "error": "Failed to analyze nutrition data.",
            "details": str(e)
        }

def get_health_coach_response(user_query: str, user_profile: dict = None) -> str:
    client = get_groq_client()
    if not client:
        return "Mock Coach: Eat healthy and stay active! (Groq API not configured)"
    
    profile_context = ""
    if user_profile:
        profile_context = f"User Profile Context: Age {user_profile.get('age')}, BMI {user_profile.get('bmi')}, Conditions: {user_profile.get('medical_conditions')}."
        
    prompt = f"""
    You are a Personalized AI Health Coach, Nutritionist, and Dietician.
    {profile_context}
    
    User Query: {user_query}
    
    Provide a professional, supportive, and scientifically accurate response.
    """
    
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Sorry, I am currently unavailable. ({str(e)})"

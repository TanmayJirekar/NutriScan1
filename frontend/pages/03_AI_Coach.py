import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from groq_service.nutrition_ai import get_health_coach_response

st.set_page_config(page_title="AI Health Coach", page_icon="💬", layout="wide")

st.title("💬 Personalized AI Health Coach")
st.write("Ask our Groq-powered AI any questions about nutrition, diet, fitness, or health conditions.")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_query = st.chat_input("Ask a question (e.g., 'Can diabetics eat white rice?')")

if user_query:
    st.session_state.chat_history.append({"role": "user", "content": user_query})
    
    with st.chat_message("user"):
        st.markdown(user_query)
        
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("🤖 Thinking...")
        
        # Mock user profile
        user_profile = {"age": 30, "bmi": 24.5, "medical_conditions": "None"}
        
        response = get_health_coach_response(user_query, user_profile)
        
        message_placeholder.markdown(response)
        st.session_state.chat_history.append({"role": "assistant", "content": response})

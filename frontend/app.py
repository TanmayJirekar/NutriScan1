import streamlit as st
import os

st.set_page_config(
    page_title="NutriScan AI",
    page_icon="🍏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

try:
    local_css("frontend/assets/style.css")
except FileNotFoundError:
    try:
        local_css("assets/style.css") # if run from frontend dir
    except FileNotFoundError:
        pass

# Initialize session state for user auth
if "token" not in st.session_state:
    st.session_state["token"] = None
if "username" not in st.session_state:
    st.session_state["username"] = None

def main():
    st.title("🍏 NutriScan AI")
    st.markdown("### Intelligent Nutrition Analysis & Health Recommendation Platform")
    
    st.write("Welcome to NutriScan AI! Your personal health, nutrition, and fitness assistant.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class='glass-container'>
            <h3>Features</h3>
            <ul>
                <li>📷 <b>Food Wrapper Scanner:</b> Extract nutrients and ingredients from labels.</li>
                <li>🤖 <b>AI Nutrition Analyzer:</b> Understand what you eat with Groq AI.</li>
                <li>📊 <b>Health Predictions:</b> Assess your risk for diabetes, obesity, etc.</li>
                <li>📅 <b>Daily Tracker:</b> Keep track of your meals and calories.</li>
                <li>💬 <b>AI Health Coach:</b> Ask questions and get personalized advice.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.image("https://images.unsplash.com/photo-1498837167922-41c46b66c061?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80", use_column_width=True, caption="Eat Smart, Live Better")
        
    if st.session_state["token"] is None:
        st.info("👈 Please use the sidebar to navigate to the pages and try out the platform. You may need to log in or create a profile on certain pages.")

if __name__ == "__main__":
    main()

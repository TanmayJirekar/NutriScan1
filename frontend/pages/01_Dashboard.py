import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Analytics", page_icon="📊", layout="wide")

st.title("📊 Personal Health Dashboard")

# Mock Data for Visualization
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
calories = [2100, 2300, 1950, 2500, 2200, 2800, 2400]
water = [2.5, 2.0, 3.0, 2.5, 1.5, 2.0, 3.5]
activity = [45, 30, 60, 0, 45, 90, 30]

df_weekly = pd.DataFrame({
    "Day": days,
    "Calories": calories,
    "Water (L)": water,
    "Activity (min)": activity
})

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("<div class='metric-card'><h3>Daily Calories</h3><p>2,400 kcal</p></div>", unsafe_allow_html=True)
with col2:
    st.markdown("<div class='metric-card'><h3>Water Intake</h3><p>3.5 L</p></div>", unsafe_allow_html=True)
with col3:
    st.markdown("<div class='metric-card'><h3>Activity</h3><p>30 min</p></div>", unsafe_allow_html=True)
with col4:
    st.markdown("<div class='metric-card'><h3>Overall Score</h3><p>78/100</p></div>", unsafe_allow_html=True)

st.markdown("---")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Weekly Calorie Intake")
    fig_cal = px.bar(df_weekly, x="Day", y="Calories", color="Calories", color_continuous_scale="Viridis")
    st.plotly_chart(fig_cal, use_container_width=True)

with col_chart2:
    st.subheader("Nutrient Breakdown (Today)")
    nutrients = pd.DataFrame({
        "Nutrient": ["Carbs", "Protein", "Fat"],
        "Amount (g)": [250, 120, 70]
    })
    fig_pie = px.pie(nutrients, values="Amount (g)", names="Nutrient", hole=0.4, color_discrete_sequence=["#4682B4", "#3CB371", "#FFD700"])
    st.plotly_chart(fig_pie, use_container_width=True)

st.markdown("### Smart Alerts")
st.warning("⚠️ High Sodium Consumption detected from your last scanned item.")
st.success("✅ Great job! You hit your protein target for the day.")

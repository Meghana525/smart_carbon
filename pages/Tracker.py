import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="Carbon Tracker", layout="wide")

# Correct Path Handling
base = os.path.dirname(os.path.dirname(__file__))
try:
    model = joblib.load(os.path.join(base, 'carbon_model.pkl'))
    encoders = joblib.load(os.path.join(base, 'encoders.pkl'))
except:
    st.error("Model files missing! Run 'train_model.py' first.")

st.title(" Smart Carbon Tracker")

col1, col2 = st.columns([1, 1.5], gap="large")

with col1:
    st.subheader("Input Lifestyle Factors")
    energy = st.number_input("Monthly Electricity (kWh)", 0, 1000, 150)
    water = st.number_input("Daily Water (Liters)", 0, 1000, 100)
    food = st.selectbox("Dietary Habit", encoders['Food_Type'].classes_)
    transport = st.selectbox("Primary Transport", encoders['Transportation_Mode'].classes_)
    
    predict_btn = st.button("CALCULATE FOOTPRINT")

with col2:
    if predict_btn:
        # Encode inputs
        f_enc = encoders['Food_Type'].transform([food])[0]
        t_enc = encoders['Transportation_Mode'].transform([transport])[0]
        
        # Predict
        input_df = pd.DataFrame([[energy, f_enc, t_enc, water]], 
                               columns=['Energy_Usage_kWh_per_Month', 'Food_Type', 'Transportation_Mode', 'Water_Usage_Liters_per_Day'])
        
        res = model.predict(input_df)[0]
        
        # UI Result Card
        colors = {"Low": "#28a745", "Medium": "#ffc107", "High": "#dc3545"}
        st.markdown(f"""
            <div style="background-color:{colors[res]}; padding:30px; border-radius:15px; text-align:center;">
                <h1 style="color:white; margin:0;">Level: {res}</h1>
            </div>
            """, unsafe_allow_html=True)
        
        st.subheader("💡 Recommendations")
        if res == "High":
            st.warning("Consider carpooling and reducing meat consumption to lower your impact.")
        elif res == "Medium":
            st.info("Great start! Switching to energy-efficient bulbs could move you to 'Low'.")
        else:
            st.success("You are leading a very sustainable lifestyle. Keep it up!")
    else:
        st.info("Click the button on the left to see your AI-generated results.")
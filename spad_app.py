# # spad_app.py
# import pandas as pd
# import joblib
# import streamlit as st
# import os
# import joblib

# mpdel_path = os.path.join(os.path.dirname(__file__),'model.joblib')
# model = joblib.load(mpdel_path)

# st.title("🚦 AI-Based Train Signal Violation Predictor (SPAD Alert System)")
# st.caption("Using Logistic Regression on simulated data")

# speed = st.slider("Train Speed (km/h)", 30, 130, 70)
# distance = st.slider("Distance to Signal (m)", 100, 800, 400)
# brake = st.slider("Brake Distance (m)", 200, 600, 350)
# alertness = st.slider("Driver Alertness (1–10)", 1, 10, 7)
# weather = st.selectbox("Weather Condition", ["Clear", "Fog"])

# weather_val = 0 if weather == "Clear" else 1

# input_data = pd.DataFrame([[speed, distance, brake, alertness, weather_val]],
#                           columns=['speed_kmph','distance_to_signal_m','brake_distance_m','driver_alertness','weather'])
# prediction = model.predict(input_data)[0]

# if prediction == 1:
#     st.error("⚠ High Risk of Signal Violation! Alert the Crew!")
# else:
#     st.success("Safe Operating Conditions.")


import streamlit as st
import pandas as pd
import joblib
import os

# Load the trained model safely
model_path = os.path.join(os.path.dirname(__file__), 'model.joblib')
model = joblib.load(model_path)

# Streamlit App UI
st.set_page_config(page_title="SPAD Alert System", page_icon="🚦", layout="centered")
st.title("🚆 AI-Based Train Signal Violation Predictor (SPAD Alert System)")
st.caption("Using Logistic Regression on simulated train data")

st.markdown("---")

# Sidebar for inputs
st.sidebar.header("Train Parameters")
speed = st.sidebar.slider("Train Speed (km/h)", 30, 130, 70)
distance = st.sidebar.slider("Distance to Signal (m)", 100, 800, 400)
brake = st.sidebar.slider("Brake Distance (m)", 200, 600, 350)
alertness = st.sidebar.slider("Driver Alertness (1 = low, 10 = high)", 1, 10, 7)
weather = st.sidebar.selectbox("Weather Condition", ["Clear", "Fog"])

weather_val = 0 if weather == "Clear" else 1

# Create input data for model
input_data = pd.DataFrame([{
    'speed_kmph': speed,
    'distance_to_signal_m': distance,
    'brake_distance_m': brake,
    'driver_alertness': alertness,
    'weather': weather_val
}])

# Predict
prediction = model.predict(input_data)[0]
probability = model.predict_proba(input_data)[0][1]

# Show result
# st.markdown("### 🔍 Prediction Result:")
# if prediction == 1:
#     st.error(f"🚨 *High Risk of Signal Violation!*  (Probability: {probability*100:.2f}%)")
#     st.markdown("""
#     <div style='background-color:#ffcccc;padding:10px;border-radius:10px;'>
#         <b>⚠ Recommended Actions:</b><br>
#         • Auto-brake system should engage.<br>
#         • Alert driver and control center.<br>
#         • Monitor speed and signal in real-time.<br>
#     </div>
#     """, unsafe_allow_html=True)
# else:
#     st.success(f"✅ *Safe* — No signal violation risk detected. (Probability: {probability*100:.2f}%)")
#     st.markdown("""
#     <div style='background-color:#ccffcc;padding:10px;border-radius:10px;'>
#         <b>🟢 Recommended Actions:</b><br>
#         • Continue normal operation.<br>
#         • Maintain speed and driver monitoring.<br>
#     </div>
#     """, unsafe_allow_html=True)

# st.markdown("---")
# st.caption("Developed as a demo for CRIS using AI-based railway safety simulation")
# Show result
st.markdown("### 🔍 Prediction Result:")

if prediction == 1:
    st.markdown(
        f"""
        <div style='background-color:#ffcccc;padding:15px;border-radius:12px;border:2px solid #ff4d4d;color:#400000;'>
            <h4>🚨 <b>High Risk of Signal Violation!</b></h4>
            <p><b>Probability:</b> {probability*100:.2f}%</p>
            <hr style='border:1px solid #ff6666'>
            <b>⚠ Recommended Actions:</b><br>
            • Auto-brake system should engage.<br>
            • Alert driver and control center.<br>
            • Monitor speed and signal in real-time.<br>
        </div>
        """,
        unsafe_allow_html=True
    )

else:
    st.markdown(
        f"""
        <div style='background-color:#ccffcc;padding:15px;border-radius:12px;border:2px solid #00b300;color:#003300;'>
            <h4>✅ <b>Safe — No Signal Violation Risk Detected</b></h4>
            <p><b>Probability:</b> {probability*100:.2f}%</p>
            <hr style='border:1px solid #66cc66'>
            <b>🟢 Recommended Actions:</b><br>
            • Continue normal operation.<br>
            • Maintain speed and driver monitoring.<br>
        </div>
        """,
        unsafe_allow_html=True
    )
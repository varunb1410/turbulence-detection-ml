import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("../models/turbulence_model.pkl", "rb"))

st.title("✈️ Turbulence Detection System")

st.write("Predict aircraft turbulence using environmental flight parameters.")

# Input fields
wind_speed = st.number_input("Wind Speed (km/h)", min_value=0.0)
temperature = st.number_input("Temperature (°C)")
altitude = st.number_input("Altitude (feet)", min_value=0.0)

# Prediction button
if st.button("Predict Turbulence"):

    features = np.array([[wind_speed, temperature, altitude]])

    prediction = model.predict(features)[0]

    if prediction == 1:
        st.error("⚠️ Turbulence Expected")
    else:
        st.success("✅ Stable Flight")
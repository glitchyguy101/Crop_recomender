import streamlit as st
import pickle
import random

# Load your model
model = pickle.load(open('crop_recomend1.pkl', 'rb'))
#API_KEY = "your_openweathermap_api_key_here"

st.title("🌾 Smart Agri-Advisor")

# User Inputs
city = st.text_input("Enter your City for Weather Data:")
n = st.number_input("Nitrogen (N) level:")
p = st.number_input("Phosphorus (P) level:")
k = st.number_input("Potassium (K) level:")
temp = st.number_input("Tempture (Temp):")
hum = st.number_input("Humidity (Hum):")
ph = st.slider("Soil pH Level:", 0.0, 14.0, 6.5)
rainfall = st.number_input("Average Rainfall (mm):")

if st.button("Recommend Crop"):
    
    if temp:
        # Arrange features for prediction
        features = [[n, p, k, temp, hum, ph, rainfall]]
        prediction = model.predict(features)
        
        st.header(f"The best crop for you is: **{prediction[0].upper()}**")
        st.info(f"Live Stats used: Temp: {temp}°C | Humidity: {hum}%")
    else:
        st.error("Could not fetch weather data. Please check the city name.")
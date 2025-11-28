import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import requests

'''
# Super Modele TaxiFare de Martial
'''

date = st.date_input("Date", datetime.now().date())
time = st.time_input("Time", datetime.now().time())
pickup_datetime = datetime.combine(date, time)


pickup_longitude = st.number_input("pickup_longitude", value=2.2945)
pickup_latitude = st.number_input("pickup_latitude", value=48.8584)
dropoff_longitude = st.number_input("dropoff_longitude", value=2.3499)
dropoff_latitude = st.number_input("dropoff_latitude", value=48.8530)
passenger_count = st.slider("passenger_count", min_value=1, max_value=8, value=1)

params = {
    "pickup_datetime": pickup_datetime.strftime("%Y-%m-%d %H:%M:%S"),
    "pickup_longitude": pickup_longitude,
    "pickup_latitude": pickup_latitude,
    "dropoff_longitude": dropoff_longitude,
    "dropoff_latitude": dropoff_latitude,
    "passenger_count": passenger_count
}

if st.button("Obtenir le prix estimé"):
    url = "https://taxifare.lewagon.ai/predict"
    response = requests.get(url, params=params)
    if response.status_code == 200:
        prediction = response.json().get("fare", "Non disponible")
        st.success(f"Prix estimé : ${prediction:.2f}")
    else:
        st.error("Erreur lors de la récupération de la prédiction.")



st.map()

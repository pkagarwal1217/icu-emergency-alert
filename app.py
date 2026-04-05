import streamlit as st
import numpy as np
import pandas as pd
import joblib
import time
from sms import send_sms

# load model
model = joblib.load("icu_model.pkl")

st.title("🚑 ICU Emergency Alert System")

# session state
if "last_alert_time" not in st.session_state:
    st.session_state.last_alert_time = 0

if "risk_count" not in st.session_state:
    st.session_state.risk_count = 0

# 🔥 simulate patient data
hr = np.random.randint(60, 140)
spo2 = np.random.randint(80, 100)
rr = np.random.randint(12, 35)
temp = np.random.uniform(36, 40)
bp = np.random.randint(80, 180)

# dataframe
data = pd.DataFrame([{
    "heart_rate": hr,
    "spo2": spo2,
    "resp_rate": rr,
    "temperature": temp,
    "bp": bp
}])

prediction = model.predict(data)[0]

# UI
st.metric("Heart Rate", hr)
st.metric("SpO2", spo2)
st.metric("Resp Rate", rr)
st.metric("Temperature", round(temp, 2))
st.metric("BP", bp)

# prediction logic
if prediction == 1:
    st.error(" ")
    st.session_state.risk_count += 1
else:
    st.success("✅ Normal")

# ⏱️ alert logic
current_time = time.time()

if st.session_state.risk_count >= 3:
    if current_time - st.session_state.last_alert_time > 1800:
        st.warning("📩 Alert Sent to Doctor!")

        send_sms()   # 🔥 real SMS

        st.session_state.last_alert_time = current_time
        st.session_state.risk_count = 0

# auto refresh
time.sleep(5)
st.rerun()
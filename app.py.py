import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("random_forest_intrusion_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page title
st.title("🔐 Network Intrusion anticipation")
st.markdown("Predict if an attack is detected based on session features.")

# Input features
network_packet_size = st.slider("Network Packet Size", 64, 1300, 500)
protocol_type = st.selectbox("Protocol Type", ["TCP", "UDP", "ICMP"])
login_attempts = st.slider("Login Attempts", 1, 15, 4)
session_duration = st.number_input("Session Duration (seconds)", min_value=0.5, max_value=7200.0, value=500.0)
encryption_used = st.selectbox("Encryption Used", ["AES", "DES", "None"])
ip_reputation_score = st.slider("IP Reputation Score", 0.0, 1.0, 0.3)
failed_logins = st.slider("Failed Logins", 0, 5, 1)
browser_type = st.selectbox("Browser Type", ["Chrome", "Firefox", "Edge", "Safari", "Unknown"])
unusual_time_access = st.selectbox("Unusual Time Access", ["No", "Yes"])

# Map categorical inputs to encoded values
protocol_map = {"TCP": 2, "UDP": 1, "ICMP": 0}
encryption_map = {"AES": 0, "DES": 1, "None": 2}
browser_map = {"Chrome": 0, "Edge": 1, "Firefox": 2, "Safari": 3, "Unknown": 4}
time_access_map = {"No": 0, "Yes": 1}

# Create feature vector
features = np.array([[
    network_packet_size,
    protocol_map[protocol_type],
    login_attempts,
    session_duration,
    encryption_map[encryption_used],
    ip_reputation_score,
    failed_logins,
    browser_map[browser_type],
    time_access_map[unusual_time_access]
]])

# Prediction
if st.button("Predict Attack"):
    prediction = model.predict(features)[0]
    if prediction == 1:
        st.error("⚠️ Intrusion Detected!")
    else:
        st.success("✅ No Intrusion Detected.")



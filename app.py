import streamlit as st
import pandas as pd
import numpy as np
import pickle

st.title("🎓 Student Placement Predictor")
st.write("Enter your CGPA and IQ to predict your placement status.")

with open('model.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

with open('scaler.pkl', 'rb') as scaler_file:
    scaler = pickle.load(scaler_file)

cgpa = st.number_input("Enter your CGPA:", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
iq = st.number_input("Enter your IQ Score:", min_value=0, max_value=200, value=100, step=1)

if st.button("Predict Placement Status"):
    user_data = np.array([[cgpa, iq]])
    user_data_scaled = scaler.transform(user_data)
    prediction = model.predict(user_data_scaled)
    
    if prediction == 1:
        st.success("🎉 Congratulations! According to the model, you will be Placed!")
    else:
        st.error("❌ According to the model, more effort is needed (Not Placed).")

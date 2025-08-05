import streamlit as st
import pandas as pd
import requests

st.title("🔍 Predict Remaining Useful Life")

uploaded_file = st.file_uploader("Upload your sensor data (CSV)", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("📊 Data Preview:", df.head())

    if st.button("Predict"):
        response = requests.post("http://localhost:8000/predict", json={"data": df.to_dict(orient="records")})
        predictions = response.json()["rul"]
        st.write("🧠 Predicted RUL values:")
        st.write(predictions)

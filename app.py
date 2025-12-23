import streamlit as st
import requests

st.set_page_config(page_title="Car Price Prediction", layout="wide")
st.title("🚗 Car Price Prediction System")

# User inputs
year = st.slider("Year of Manufacture", 1990, 2025, 2015)
present_price = st.number_input("Present Price (in lakhs)", 0.0, 50.0, 5.0)
kms_driven = st.number_input("KMs Driven", 0, 500000, 10000)
fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])

if st.button("Predict Car Price"):
    payload = {
        "Year": year,
        "Present_Price": present_price,
        "Kms_Driven": kms_driven,
        "Fuel_Type": fuel_type,
        "Seller_Type": seller_type,
        "Transmission": transmission
    }

    response = requests.post("http://127.0.0.1:8000/predict", json=payload)
    
    if response.status_code == 200:
        st.success(f"💰 Predicted Car Price: ₹ {response.json()['predicted_price']:.2f} Lakh")
    else:
        st.error("❌ Error: Could not get prediction")
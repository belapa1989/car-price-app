# 🚗 Car Price Prediction System using Machine Learning

## 📌 Project Overview
This project is a **Car Price Prediction System** developed using **Machine Learning**, with **FastAPI as the backend API** and **Streamlit as the frontend interface**.  
The system predicts the **price of a used car (in lakhs)** based on various features such as manufacturing year, mileage, fuel type, seller type, and transmission.

---

## 🎯 Objective
To build a smart web-based application that:
- Uses a Machine Learning model to predict car prices
- Provides predictions through a FastAPI backend
- Displays results using a user-friendly Streamlit interface

---

## 🧠 Machine Learning Details
- **Problem Type:** Regression  
- **Algorithm Used:** Linear Regression  
- **Target Variable:** Car Price (in Lakhs)  

### Input Features:
- Year of Manufacture
- Present Price (in lakhs)
- Kilometers Driven
- Fuel Type (Petrol / Diesel / CNG)
- Seller Type (Dealer / Individual)
- Transmission (Manual / Automatic)

---

## 🛠️ Technologies Used
- **Python 3.12**
- **Pandas & NumPy** – Data processing
- **Scikit-learn** – Machine Learning
- **FastAPI** – Backend API
- **Uvicorn** – ASGI server
- **Streamlit** – Frontend UI

---

## 📂 Project Structure
car-price-app/
│
├── app.py # Streamlit frontend
├── main.py # FastAPI backend
├── train_model.py # Model training script
├── car_data.csv # Dataset
├── car_model.pkl # Trained ML model
├── encoders.pkl # Label encoders
├── requirements.txt # Dependencies
└── README.md # Documentation


---

## 📊 Dataset Description
The dataset contains car details with the following columns:

| Column Name | Description |
|------------|-------------|
| Year | Manufacturing year |
| Present_Price | Current showroom price (in lakhs) |
| Kms_Driven | Distance driven |
| Fuel_Type | Fuel type |
| Seller_Type | Dealer or Individual |
| Transmission | Manual or Automatic |
| Price | Selling price (in lakhs) |

---

## ⚙️ How to Run the Project

### 🔹 Step 1: Install Dependencies
```bash
pip install -r requirements.txt

### 🔹 Step 2: Train the Machine Learning Model
```bash
py train_model.py


This will generate:

car_model.pkl

encoders.pkl

### 🔹 Step 3: Start FastAPI Backend
```bash
py -m uvicorn main:app --reload


API URL: http://127.0.0.1:8000

API Docs: http://127.0.0.1:8000/docs

### 🔹 Step 4: Run Streamlit Frontend

Open a new terminal and run:
```bash
streamlit run app.py

### 🖥️ Output

Users enter car details via Streamlit UI

Prediction is generated through FastAPI

Result displayed as:

💰 Predicted Car Price: ₹ 2.53 Lakh
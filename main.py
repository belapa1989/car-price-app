from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np
import os

app = FastAPI(title="Car Price Prediction API")

# -------------------- LOAD MODEL SAFELY --------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "car_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "encoders.pkl")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("❌ car_model.pkl not found in project folder")

if not os.path.exists(ENCODER_PATH):
    raise FileNotFoundError("❌ encoders.pkl not found in project folder")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(ENCODER_PATH, "rb") as f:
    encoders = pickle.load(f)

print("✅ Model and encoders loaded successfully")

# -------------------- INPUT SCHEMA --------------------
class CarData(BaseModel):
    Year: int
    Present_Price: float
    Kms_Driven: int
    Fuel_Type: str
    Seller_Type: str
    Transmission: str

# -------------------- PREDICTION API --------------------
@app.post("/predict")
def predict_car_price(data: CarData):
    fuel = encoders["Fuel_Type"].transform([data.Fuel_Type])[0]
    seller = encoders["Seller_Type"].transform([data.Seller_Type])[0]
    trans = encoders["Transmission"].transform([data.Transmission])[0]

    features = np.array([[
        data.Year,
        data.Present_Price,
        data.Kms_Driven,
        fuel,
        seller,
        trans
    ]])

    prediction = model.predict(features)[0]

    return {
        "predicted_price": round(float(prediction), 2)
    }

# -------------------- TEST ROUTE --------------------
@app.get("/")
def home():
    return {"status": "Car Price Prediction API is running"}
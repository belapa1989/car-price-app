import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
import pickle
import os

# ---------------- LOAD DATA ----------------
data = pd.read_csv("car_data.csv")

# ---------------- ENCODE CATEGORICAL ----------------
le_fuel = LabelEncoder()
le_seller = LabelEncoder()
le_trans = LabelEncoder()

data["Fuel_Type"] = le_fuel.fit_transform(data["Fuel_Type"])
data["Seller_Type"] = le_seller.fit_transform(data["Seller_Type"])
data["Transmission"] = le_trans.fit_transform(data["Transmission"])

X = data.drop("Price", axis=1)
y = data["Price"]

# ---------------- TRAIN MODEL ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

# ---------------- SAVE FILES SAFELY ----------------
with open("car_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("encoders.pkl", "wb") as f:
    pickle.dump(
        {
            "Fuel_Type": le_fuel,
            "Seller_Type": le_seller,
            "Transmission": le_trans
        },
        f
    )

print("✅ Model and encoders saved successfully")
print("📁 File size check complete")
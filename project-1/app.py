import streamlit as st
import joblib
import pandas as pd
import numpy as np

# Load trained model
model = joblib.load("insurance.pkl")

st.title("💰 Insurance Charges Prediction App")
st.write("Enter customer details to predict medical insurance charges.")

# ==============================
# USER INPUT
# ==============================

age = st.number_input("Age", min_value=18, max_value=100, value=25)

gender = st.selectbox("Gender", ["Male", "Female"])
bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0)

smoker = st.selectbox("Smoker", ["No", "Yes"])

region = st.selectbox(
    "Region",
    ["northeast", "northwest", "southeast", "southwest"]
)

# ==============================
# FEATURE ENGINEERING
# ==============================

# Binary encoding
is_female = 1 if gender == "Female" else 0
is_smoker = 1 if smoker == "Yes" else 0

# Region encoding (northeast is baseline)
region_northwest = 1 if region == "northwest" else 0
region_southeast = 1 if region == "southeast" else 0
region_southwest = 1 if region == "southwest" else 0

# BMI category function
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

category = bmi_category(bmi)

# BMI category encoding (Underweight is baseline)
bmi_category_Normal = 1 if category == "Normal" else 0
bmi_category_Overweight = 1 if category == "Overweight" else 0
bmi_category_Obese = 1 if category == "Obese" else 0

# ==============================
# CREATE INPUT DATAFRAME
# ==============================

input_df = pd.DataFrame([{
    "age": age,
    "is_female": is_female,
    "bmi": bmi,
    "is_smoker": is_smoker,
    "region_northwest": region_northwest,
    "region_southeast": region_southeast,
    "region_southwest": region_southwest,
    "bmi_category_Normal": bmi_category_Normal,
    "bmi_category_Overweight": bmi_category_Overweight,
    "bmi_category_Obese": bmi_category_Obese
}])

# Ensure correct column order
input_df = input_df[model.feature_names_in_]

# ==============================
# PREDICTION
# ==============================

if st.button("Predict Insurance Charges"):
    input_df=input_df*92
    prediction = model.predict(input_df)[0]
    st.success(f"Estimated Insurance Charges: ₹ {prediction:,.2f}")
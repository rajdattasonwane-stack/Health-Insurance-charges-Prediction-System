# Health-Insurance-charges-Prediction-System
health Insurance charges Prediction ML model predicts the insurances charges based on the trained dataset .the dataset includes features like gender,age,,charges,region,childrens,etc
# Health Insurance Charges Prediction 💊📊

## 📌 Project Overview

This project predicts **medical insurance charges** based on personal and health-related factors such as age, BMI, smoking habits, and region.
The goal is to build a **Machine Learning model** that estimates the expected insurance cost for an individual.

This project demonstrates **data preprocessing, feature engineering, model training, and prediction** using Machine Learning.

---

## 🎯 Problem Statement

Insurance companies need to estimate the **medical charges** of customers based on their personal information and lifestyle habits.
Using Machine Learning, we can predict the **approximate insurance cost** for a new customer.

---

## 📂 Dataset Information

The dataset used in this project contains the following attributes:

| Feature  | Description                                                   |
| -------- | ------------------------------------------------------------- |
| age      | Age of the primary beneficiary                                |
| sex      | Gender of the beneficiary                                     |
| bmi      | Body Mass Index                                               |
| children | Number of dependents covered by insurance                     |
| smoker   | Smoking status (yes/no)                                       |
| region   | Residential area (southeast, southwest, northeast, northwest) |
| charges  | Individual medical costs billed by health insurance           |

Dataset Source: Public insurance dataset used for ML practice.

---

## 🛠 Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib / Seaborn
* Scikit-learn
* Joblib

---

## ⚙️ Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Feature Encoding
4. Exploratory Data Analysis
5. Model Training
6. Model Evaluation
7. Prediction

---

## 🤖 Machine Learning Model

The following algorithm was used:

* Linear Regression

The model learns the relationship between **personal attributes and insurance charges**.

---

## 📊 Model Performance

Evaluation metrics used:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* R² Score

These metrics help measure how accurately the model predicts insurance charges.

---

## 📁 Project Structure

health-insurance-prediction
│
├── dataset
│   └── insurance.csv
│
├── notebook
│   └── insurance_analysis.ipynb
│
├── model
│   └── insurance_model.pkl
│
├── src
│   └── train_model.py
│
├── app
│   └── app.py
│
├── requirements.txt
└── README.md

---

## 🚀 How to Run the Project

1. Clone the repository

git clone https://github.com/rajdattasonwane-stack/health-insurance-prediction.git

2. Navigate to the project folder

cd health-insurance-prediction

3. Install required libraries

pip install -r requirements.txt

4. Run the model

python train_model.py

---

## 📷 Sample Prediction

Example Input:

Age = 35
BMI = 28
Children = 2
Smoker = Yes

Predicted Insurance Charges:

Approx ₹45,000 – ₹60,000

---

## 📌 Future Improvements

* Deploy as a web application
* Add advanced ML models (Random Forest, Gradient Boosting)
* Improve feature engineering
* Create an interactive dashboard

---

## 👨‍💻 Author

Developed by Rajdatta Devdatta Sonwane

Machine Learning Enthusiast
AI & Data Science Student

---

## ⭐ If you like this project

Give this repository a star ⭐ on GitHub.

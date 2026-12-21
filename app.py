

import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open("churn_model.pkl", "rb") as file:
    model = pickle.load(file)

# Page configuration
st.set_page_config(
    page_title="Bank Customer Churn Prediction",
    page_icon="🏦",
    layout="wide"
)

# Title
st.title("🏦 Bank Customer Churn Prediction")
st.write("Predict whether a bank customer is likely to leave the bank.")

st.divider()

# Customer input section
st.header("Enter Customer Details")

col1, col2 = st.columns(2)

with col1:
    credit_score = st.number_input(
        "Credit Score", 300, 900, 650
    )

    age = st.number_input(
        "Age", 18, 100, 35
    )

    tenure = st.slider(
        "Tenure (Years)", 0, 10, 5
    )

    balance = st.number_input(
        "Account Balance", min_value=0.0, value=50000.0
    )

    products = st.selectbox(
        "Number of Products", [1, 2, 3, 4]
    )

with col2:
    credit_card = st.selectbox(
        "Has Credit Card?", ["Yes", "No"]
    )

    active_member = st.selectbox(
        "Is Active Member?", ["Yes", "No"]
    )

    geography = st.selectbox(
        "Geography", ["France", "Germany", "Spain"]
    )

    gender = st.selectbox(
        "Gender", ["Female", "Male"]
    )

    salary = st.number_input(
        "Estimated Salary", min_value=0.0, value=50000.0
    )

st.divider()

# Prediction
if st.button("Predict Customer Churn", type="primary"):

    input_data = pd.DataFrame([{
        "CreditScore": credit_score,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "NumOfProducts": products,
        "HasCrCard": 1 if credit_card == "Yes" else 0,
        "IsActiveMember": 1 if active_member == "Yes" else 0,
        "EstimatedSalary": salary,
        "Geography_Germany": 1 if geography == "Germany" else 0,
        "Geography_Spain": 1 if geography == "Spain" else 0,
        "Gender_Male": 1 if gender == "Male" else 0
    }])

    # Match exact training column order
    input_data = input_data[[
        "CreditScore",
        "Age",
        "Tenure",
        "Balance",
        "NumOfProducts",
        "HasCrCard",
        "IsActiveMember",
        "EstimatedSalary",
        "Geography_Germany",
        "Geography_Spain",
        "Gender_Male"
    ]]

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.header("Prediction Result")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

    with col2:
        st.metric(
            "Prediction",
            "Likely to Leave" if prediction == 1 else "Likely to Stay"
        )

    if prediction == 1:
        st.error("⚠️ This customer is predicted to churn.")
    else:
        st.success("✅ This customer is predicted to stay.")

    st.progress(float(probability))

    if probability >= 0.7:
        st.warning("High churn probability")
    elif probability >= 0.4:
        st.info("Medium churn probability")
    else:
        st.success("Low churn probability")

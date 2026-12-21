# Bank Customer Churn Prediction

## Project Overview
Developed a Machine Learning-based Bank Customer Churn Prediction Web Application to predict whether a customer is likely to leave the bank.

The application uses customer information to estimate churn probability and classify customers into different risk levels.

## Technologies Used
- **Python** – Programming
- **Pandas**, NumPy – Data preprocessing and analysis
- **Scikit**-**learn** – Logistic Regression, Decision Tree, Random Forest, preprocessing and evaluation
- **TensorFlow** / Keras – Artificial Neural Network (ANN)
- **Streamlit** – Web application
- **Pickle** – Model serialization

## Project Workflow
1. Data loading and preprocessing
2. Exploratory Data Analysis (EDA)
3. Feature encoding and model preparation
4. Model training and evaluation
5. Random Forest feature importance analysis
6. Model serialization using Pickle
7. Web application development using Streamlit
8. Deployment using Streamlit Community Cloud

## Machine Learning Models
- Logistic Regression (Scikit-learn)
- Decision Tree (Scikit-learn)
- Random Forest (Scikit-learn)
- Artificial Neural Network – ANN (TensorFlow/Keras)

Random Forest achieved the best overall performance among these three models based on the evaluated metrics.

## Key Insights
- Customer age was the most important feature in the Random Forest model.
- Inactive members showed a higher churn rate.
- Customers from Germany showed a higher churn rate than customers from other regions.

## Live Application
[Try the Bank Customer Churn Prediction App](https://bank-customer-churn-prediction-dbbmmcrfdde3poyrrdz6cd.streamlit.app/)

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

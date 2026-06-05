import streamlit as st
import requests

st.title("Customer Churn Prediction")

st.subheader("Customer Information")

SeniorCitizen = st.selectbox("Senior Citizen", [0, 1])
tenure = st.number_input("Tenure", min_value=0)
MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0)
TotalCharges = st.number_input("Total Charges", min_value=0.0)

gender_Male = st.selectbox("Male", [0, 1])
Partner_Yes = st.selectbox("Partner", [0, 1])
Dependents_Yes = st.selectbox("Dependents", [0, 1])
PhoneService_Yes = st.selectbox("Phone Service", [0, 1])

MultipleLines_Yes = st.selectbox("Multiple Lines", [0, 1])

InternetService_Fiber_optic = st.selectbox("Fiber Optic Internet", [0, 1])
InternetService_No = st.selectbox("No Internet", [0, 1])

OnlineSecurity_Yes = st.selectbox("Online Security", [0, 1])
OnlineBackup_Yes = st.selectbox("Online Backup", [0, 1])
DeviceProtection_Yes = st.selectbox("Device Protection", [0, 1])
TechSupport_Yes = st.selectbox("Tech Support", [0, 1])

StreamingTV_Yes = st.selectbox("Streaming TV", [0, 1])
StreamingMovies_Yes = st.selectbox("Streaming Movies", [0, 1])

Contract_One_year = st.selectbox("One Year Contract", [0, 1])
Contract_Two_year = st.selectbox("Two Year Contract", [0, 1])

PaperlessBilling_Yes = st.selectbox("Paperless Billing", [0, 1])

PaymentMethod_Electronic_check = st.selectbox(
    "Electronic Check Payment",
    [0, 1]
)

if st.button("Predict Churn"):

    payload = {
        "SeniorCitizen": SeniorCitizen,
        "tenure": tenure,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges": TotalCharges,
        "gender_Male": gender_Male,
        "Partner_Yes": Partner_Yes,
        "Dependents_Yes": Dependents_Yes,
        "PhoneService_Yes": PhoneService_Yes,
        "MultipleLines_Yes": MultipleLines_Yes,
        "InternetService_Fiber_optic": InternetService_Fiber_optic,
        "InternetService_No": InternetService_No,
        "OnlineSecurity_Yes": OnlineSecurity_Yes,
        "OnlineBackup_Yes": OnlineBackup_Yes,
        "DeviceProtection_Yes": DeviceProtection_Yes,
        "TechSupport_Yes": TechSupport_Yes,
        "StreamingTV_Yes": StreamingTV_Yes,
        "StreamingMovies_Yes": StreamingMovies_Yes,
        "Contract_One_year": Contract_One_year,
        "Contract_Two_year": Contract_Two_year,
        "PaperlessBilling_Yes": PaperlessBilling_Yes,
        "PaymentMethod_Electronic_check": PaymentMethod_Electronic_check
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=payload
    )

    result = response.json()

    st.success(
        f"Prediction: {result['prediction']}"
    )

    st.info(
        f"Churn Probability: {result['churn_probability']}"
    )
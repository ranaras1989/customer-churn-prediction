from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

# Load artifacts
artifacts = joblib.load("../churn_artifacts.pkl")

model = artifacts["model"]
features = artifacts["features"]


# Input schema
class Customer(BaseModel):
    SeniorCitizen: int
    tenure: int
    MonthlyCharges: float
    TotalCharges: float

    gender_Male: int
    Partner_Yes: int
    Dependents_Yes: int
    PhoneService_Yes: int

    MultipleLines_Yes: int

    InternetService_Fiber_optic: int
    InternetService_No: int

    OnlineSecurity_Yes: int
    OnlineBackup_Yes: int
    DeviceProtection_Yes: int
    TechSupport_Yes: int

    StreamingTV_Yes: int
    StreamingMovies_Yes: int

    Contract_One_year: int
    Contract_Two_year: int

    PaperlessBilling_Yes: int

    PaymentMethod_Electronic_check: int


@app.get("/")
def home():
    return {
        "message": "Customer Churn API",
        "features": len(features)
    }


@app.get("/features")
def get_features():
    return {"features": features}


@app.post("/predict")
def predict(customer: Customer):

    sample_customer = {
        "SeniorCitizen": customer.SeniorCitizen,
        "tenure": customer.tenure,
        "MonthlyCharges": customer.MonthlyCharges,
        "TotalCharges": customer.TotalCharges,

        "gender_Male": customer.gender_Male,
        "Partner_Yes": customer.Partner_Yes,
        "Dependents_Yes": customer.Dependents_Yes,
        "PhoneService_Yes": customer.PhoneService_Yes,

        "MultipleLines_No phone service": 0,
        "MultipleLines_Yes": customer.MultipleLines_Yes,

        "InternetService_Fiber optic": customer.InternetService_Fiber_optic,
        "InternetService_No": customer.InternetService_No,

        "OnlineSecurity_No internet service": 0,
        "OnlineSecurity_Yes": customer.OnlineSecurity_Yes,

        "OnlineBackup_No internet service": 0,
        "OnlineBackup_Yes": customer.OnlineBackup_Yes,

        "DeviceProtection_No internet service": 0,
        "DeviceProtection_Yes": customer.DeviceProtection_Yes,

        "TechSupport_No internet service": 0,
        "TechSupport_Yes": customer.TechSupport_Yes,

        "StreamingTV_No internet service": 0,
        "StreamingTV_Yes": customer.StreamingTV_Yes,

        "StreamingMovies_No internet service": 0,
        "StreamingMovies_Yes": customer.StreamingMovies_Yes,

        "Contract_One year": customer.Contract_One_year,
        "Contract_Two year": customer.Contract_Two_year,

        "PaperlessBilling_Yes": customer.PaperlessBilling_Yes,

        "PaymentMethod_Credit card (automatic)": 0,
        "PaymentMethod_Electronic check": customer.PaymentMethod_Electronic_check,
        "PaymentMethod_Mailed check": 0
    }

    df = pd.DataFrame([sample_customer])

    prediction = int(model.predict(df)[0])
    probability = float(model.predict_proba(df)[0][1])

    return {
        "prediction": prediction,
        "churn_probability": round(probability, 4)
    }
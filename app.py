from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI()

# ✅ CORS — allow all (safe for local dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- LOAD MODEL + TRAINING SCHEMA ----
model = joblib.load("churn_model.pkl")
model_columns = joblib.load("model_columns.pkl")

# ---- INPUT SCHEMA (USER-FRIENDLY) ----
class CustomerData(BaseModel):
    tenure: int
    MonthlyCharges: float
    TotalCharges: float
    Contract_One_year: int
    Contract_Two_year: int
    TechSupport_Yes: int
    InternetService_Fiber_optic: int

# ---- RISK LOGIC ----
def risk_level(prob):
    if prob >= 0.45:
        return "High"
    elif prob >= 0.25:
        return "Medium"
    else:
        return "Low"


# ---- PREDICTION ENDPOINT ----
@app.post("/predict")
def predict(data: CustomerData):

    # Convert input to dict
    input_data = data.dict()

    # Create empty dataframe with training columns
    input_df = pd.DataFrame(
        0,
        index=[0],
        columns=model_columns
    )

    # Fill available inputs
    for col, value in input_data.items():
        if col in input_df.columns:
            input_df.at[0, col] = value

    # Predict probability
    prob = model.predict_proba(input_df)[0][1]

    return {
        "churn_probability": round(float(prob), 2),
        "risk_level": risk_level(prob)
    }

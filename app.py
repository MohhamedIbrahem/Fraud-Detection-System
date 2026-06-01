import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os

app = FastAPI(title="Fraud Detection API")

# Mount static files for the frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

from fastapi.responses import RedirectResponse

@app.get("/")
def read_root():
    return RedirectResponse(url="/static/index.html")

# Load the trained XGBoost model
MODEL_PATH = "fraud_detection_xgboost.pkl"
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    model = None
    print(f"Warning: Model not found at {MODEL_PATH}")

class Transaction(BaseModel):
    transaction_type: str
    amount: float
    oldbalanceOrg: float
    newbalanceOrig: float
    oldbalanceDest: float
    newbalanceDest: float

@app.post("/predict")
def predict(transaction: Transaction):
    if model is None:
        return {"error": "Model not loaded on server."}

    # Engineer Features
    balanceDiffOrig = transaction.oldbalanceOrg - transaction.newbalanceOrig
    balanceDiffDest = transaction.newbalanceDest - transaction.oldbalanceDest

    # One-hot encoding logic for 'type'
    t_type = transaction.transaction_type.upper()
    type_CASH_OUT = True if t_type == "CASH_OUT" else False
    type_DEBIT = True if t_type == "DEBIT" else False
    type_PAYMENT = True if t_type == "PAYMENT" else False
    type_TRANSFER = True if t_type == "TRANSFER" else False

    # Create the DataFrame with the exact features expected by the model
    data = pd.DataFrame([{
        'amount': transaction.amount,
        'oldbalanceOrg': transaction.oldbalanceOrg,
        'newbalanceOrig': transaction.newbalanceOrig,
        'oldbalanceDest': transaction.oldbalanceDest,
        'newbalanceDest': transaction.newbalanceDest,
        'balanceDiffOrig': balanceDiffOrig,
        'balanceDiffDest': balanceDiffDest,
        'type_CASH_OUT': type_CASH_OUT,
        'type_DEBIT': type_DEBIT,
        'type_PAYMENT': type_PAYMENT,
        'type_TRANSFER': type_TRANSFER
    }])

    # Predict using the model
    prediction = int(model.predict(data)[0])
    probability = float(model.predict_proba(data)[0][1])

    return {
        "prediction": prediction,
        "probability": probability,
        "is_fraud": bool(prediction == 1)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

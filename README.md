# Fraud Detection System using XGBoost

A machine learning-powered fraud detection system capable of identifying suspicious financial transactions in real time. The project combines a high-performance XGBoost model with a modern FastAPI web application for interactive fraud risk assessment.

## Overview

This project was developed to detect fraudulent financial transactions from highly imbalanced transaction data containing more than **6.3 million transactions** with a fraud rate of only **0.13%**.

The system uses engineered transaction features and an XGBoost classifier to estimate the probability of fraud and classify transactions as either legitimate or fraudulent.

---

## Model Performance

### Dataset Statistics

* Total Transactions: **6,362,620**
* Legitimate Transactions: **6,354,407**
* Fraudulent Transactions: **8,213**
* Fraud Rate: **0.13%**

### Test Set Performance

| Metric    | Fraud Class |
| --------- | ----------- |
| Precision | 93%         |
| Recall    | 78%         |
| F1-Score  | 85%         |

### Generalization Check

| Metric    | Train | Test |
| --------- | ----- | ---- |
| Precision | 94%   | 93%  |
| Recall    | 80%   | 78%  |
| F1-Score  | 86%   | 85%  |

The model demonstrates strong generalization with no significant signs of overfitting.

---

## Features Used

The model uses the following engineered feature set:

* amount
* oldbalanceOrg
* newbalanceOrig
* oldbalanceDest
* newbalanceDest
* balanceDiffOrig
* balanceDiffDest
* type_CASH_OUT
* type_DEBIT
* type_PAYMENT
* type_TRANSFER

### Engineered Features

```python
balanceDiffOrig = oldbalanceOrg - newbalanceOrig
balanceDiffDest = newbalanceDest - oldbalanceDest
```

---

## Technology Stack

### Machine Learning

* Python
* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* Joblib

### Backend

* FastAPI
* Uvicorn
* Pydantic

### Frontend

* HTML5
* CSS3
* JavaScript

---

## Project Structure

```text
.
├── faud_detection.ipynb
├── fraud_detection_xgboost.pkl
├── app.py
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd fraud-detection-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000/static/index.html
```

---

## API Endpoint

### POST /predict

Request:

```json
{
  "transaction_type": "TRANSFER",
  "amount": 266766.78,
  "oldbalanceOrg": 266766.78,
  "newbalanceOrig": 0,
  "oldbalanceDest": 0,
  "newbalanceDest": 0
}
```

Response:

```json
{
  "prediction": 1,
  "probability": 0.9999,
  "is_fraud": true
}
```

---

## Example Fraud Scenario

Transaction:

* Type: TRANSFER
* Amount: 266,766.78
* Sender Balance Before: 266,766.78
* Sender Balance After: 0
* Receiver Balance Before: 0
* Receiver Balance After: 0

Model Output:

```text
Fraud Probability: 99.93%
Result: Fraudulent Transaction
```

---

## Future Improvements

* Docker Deployment
* Cloud Deployment (Render, Railway, Azure)
* Feature Importance Dashboard
* Transaction Monitoring Dashboard
* Real-Time Streaming Fraud Detection
* Model Explainability using SHAP

---

## Author

Mohamed Ibrahim

Machine Learning Engineer | Data Science Enthusiast

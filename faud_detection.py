import streamlit as st
import pandas as pd
import joblib 

model = joblib.load("fraud_detection_xgboost.pkl")

st.title("Fraud Detection Pediction App")
st.markdown("Please Enter the transactions detailes and use the predict button")
st.divider()

transaction_type = st.selectbox("Transaction Type",["Payment"])
























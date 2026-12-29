import os

import requests
import streamlit as st

API = os.getenv("API_URL", "http://127.0.0.1:8000")
st.title("Telco customer churn")
with st.form("predict"):
    tenure = st.number_input("Tenure (months)", min_value=0, value=2)
    monthly = st.number_input("Monthly charges", min_value=0.0, value=70.5)
    total = st.number_input("Total charges", min_value=0.0, value=141.0)
    missing_total = st.checkbox("Total charges unavailable")
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    submitted = st.form_submit_button("Predict")

if submitted:
    st.session_state.pop("prediction", None)
    try:
        with st.spinner("Predicting…"):
            response = requests.post(API + "/predict", json={
                "tenure": tenure,
                "MonthlyCharges": monthly,
                "TotalCharges": None if missing_total else total,
                "Contract": contract,
            }, timeout=15)
            response.raise_for_status()
            st.session_state["prediction"] = response.json()
    except requests.RequestException:
        st.error("Prediction unavailable. Check the input and API connection.")

if "prediction" in st.session_state:
    result = st.session_state["prediction"]
    st.metric("Estimated churn probability", f"{result['churn_probability']:.1%}")
    st.write("Predicted churn:", result["prediction"])
    st.caption("Classroom model. Use actual outcomes to evaluate predictions.")
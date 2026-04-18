import streamlit as st
from auth import login_page, signup_page

# Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "login"

import pandas as pd
import numpy as np
import joblib
from db import create_record, save_record, get_history
import base64
from datetime import date
from css import set_main_bg


# -------------------------
# MAIN APP (AFTER LOGIN)
# -------------------------
def main_app():
    set_main_bg()

    st.markdown('<div class="main-container">', unsafe_allow_html=True)

    st.title("💳 Credit Card Fraud Detection System")

    # your app content here

    st.markdown('</div>', unsafe_allow_html=True)

     # Image
    st.image("card.jpg", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Load Model
    model = joblib.load("fraud_pipeline.pkl")

    # UI Inputs
    st.subheader("Enter Transaction Details")

    transaction_date = st.date_input(
        "Transaction Date",
        value=date.today(),
        max_value=date.today()
    )

    amount = st.number_input("Transaction Amount")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["purchase", "refund"]
    )

    location = st.text_input("Location")

    # Prediction
    if st.button("Predict Fraud"):
        try:
            day_of_week = pd.to_datetime(transaction_date).weekday()
            amount_log = np.log1p(amount)

            input_df = pd.DataFrame([{
                "Amount_Log": amount_log,
                "DayOfWeek": day_of_week,
                "TransactionType": transaction_type,
                "Location": location
            }])

            fraud_prob = model.predict_proba(input_df)[0][1]
            threshold = 0.5

            st.write("Fraud Risk Score:", round(fraud_prob, 3))
            fraud_prob = float(fraud_prob)
            prediction = "Fraud" if fraud_prob > threshold else "Legit"
            #  Correct logic
            if fraud_prob > threshold:
                st.error("⚠ Fraudulent Transaction Detected")
            else:
                st.success("✅ Transaction Approved")

            # Save to DB
            save_record(
                   st.session_state["username"],  
                   amount,
                   transaction_type,
                   location,
                  day_of_week,
                   fraud_prob,
                prediction
                )

        except Exception as e:
            st.error(f"Error: {e}")


# -------------------------
# LOGIN FLOW CONTROL
# -------------------------
if not st.session_state.logged_in:
    if st.session_state.page == "login":
        login_page()
    else:
        signup_page()
else:
    main_app()
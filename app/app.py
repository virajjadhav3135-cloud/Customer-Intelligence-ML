
import streamlit as st
import pandas as pd
import joblib
import os

# Load Model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "xgboost_churn_model.pkl")
model = joblib.load(MODEL_PATH)

# Page Setup
st.set_page_config(
    page_title="Customer Intelligence System",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Intelligence & Prediction System")
st.write("Predict whether a customer is likely to leave the company.")

st.divider()

st.subheader("Enter Customer Details")

# Customer Information
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])
    senior = st.selectbox("Senior Citizen", [0, 1])
    partner = st.selectbox("Partner", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["Yes", "No"])
    tenure = st.slider("Tenure (Months)", 0, 72, 12)
    phone = st.selectbox("Phone Service", ["Yes", "No"])
    multiple = st.selectbox(
        "Multiple Lines",
        ["No phone service", "No", "Yes"]
    )
    internet = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )
    online_security = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"]
    )
    online_backup = st.selectbox(
        "Online Backup",
        ["Yes", "No", "No internet service"]
    )
    device = st.selectbox(
        "Device Protection",
        ["Yes", "No", "No internet service"]
    )
    tech = st.selectbox(
        "Tech Support",
        ["Yes", "No", "No internet service"]
    )

with col2:
    tv = st.selectbox(
        "Streaming TV",
        ["Yes", "No", "No internet service"]
    )
    movies = st.selectbox(
        "Streaming Movies",
        ["Yes", "No", "No internet service"]
    )
    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )
    paperless = st.selectbox("Paperless Billing", ["Yes", "No"])
    payment = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )
    monthly = st.number_input(
        "Monthly Charges", min_value=0.0, value=70.0
    )
    total = st.number_input(
        "Total Charges", min_value=0.0, value=840.0
    )

st.info("Customer details form तयार आहे. पुढील टप्प्यात prediction जोडू.")


# Load feature columns
FEATURE_PATH = os.path.join(
    BASE_DIR, "..", "models", "feature_columns.pkl"
)
feature_columns = joblib.load(FEATURE_PATH)

st.divider()


# Prediction History

# Load Previous Prediction History
HISTORY_PATH = os.path.join(
    BASE_DIR, "..", "prediction_history.csv"
)

if "prediction_history" not in st.session_state:
    if os.path.exists(HISTORY_PATH):
        old_history = pd.read_csv(HISTORY_PATH)
        st.session_state.prediction_history = old_history.to_dict("records")
    else:
        st.session_state.prediction_history = []

st.divider()

if st.button("Predict Customer Churn", type="primary"):

    customer = {
        "SeniorCitizen": senior,
        "tenure": tenure,
        "MonthlyCharges": monthly,
        "TotalCharges": total,
        "gender_Male": int(gender == "Male"),
        "Partner_Yes": int(partner == "Yes"),
        "Dependents_Yes": int(dependents == "Yes"),
        "PhoneService_Yes": int(phone == "Yes"),
        "MultipleLines_No phone service": int(multiple == "No phone service"),
        "MultipleLines_Yes": int(multiple == "Yes"),
        "InternetService_Fiber optic": int(internet == "Fiber optic"),
        "InternetService_No": int(internet == "No"),
        "OnlineSecurity_No internet service": int(online_security == "No internet service"),
        "OnlineSecurity_Yes": int(online_security == "Yes"),
        "OnlineBackup_No internet service": int(online_backup == "No internet service"),
        "OnlineBackup_Yes": int(online_backup == "Yes"),
        "DeviceProtection_No internet service": int(device == "No internet service"),
        "DeviceProtection_Yes": int(device == "Yes"),
        "TechSupport_No internet service": int(tech == "No internet service"),
        "TechSupport_Yes": int(tech == "Yes"),
        "StreamingTV_No internet service": int(tv == "No internet service"),
        "StreamingTV_Yes": int(tv == "Yes"),
        "StreamingMovies_No internet service": int(movies == "No internet service"),
        "StreamingMovies_Yes": int(movies == "Yes"),
        "Contract_One year": int(contract == "One year"),
        "Contract_Two year": int(contract == "Two year"),
        "PaperlessBilling_Yes": int(paperless == "Yes"),
        "PaymentMethod_Credit card (automatic)": int(payment == "Credit card (automatic)"),
        "PaymentMethod_Electronic check": int(payment == "Electronic check"),
        "PaymentMethod_Mailed check": int(payment == "Mailed check")
    }

    input_df = pd.DataFrame([customer])
    input_df = input_df.reindex(columns=feature_columns, fill_value=0)

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    # Risk Level
    if probability < 0.30:
        risk = "Low Risk"
    elif probability < 0.60:
        risk = "Medium Risk"
    else:
        risk = "High Risk"

    result = "Churn" if prediction == 1 else "Stay"

    # Save History
        
    new_record = {
        "Prediction": result,
        "Probability": round(probability * 100, 2),
        "Risk Level": risk,
        "Tenure": tenure,
        "Contract": contract
    }

    st.session_state.prediction_history.append(new_record)

    # Save prediction history to CSV
    HISTORY_PATH = os.path.join(
        BASE_DIR, "..", "prediction_history.csv"
    )

    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )

    history_df.to_csv(HISTORY_PATH, index=False)

    # Display Prediction Result
    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠️ Customer is likely to Churn!")
    else:
        st.success("✅ Customer is likely to Stay!")

    st.metric(
        "Churn Probability",
        f"{probability * 100:.2f}%"
    )

    # Display Risk Level
    if risk == "High Risk":
        st.error("🔴 High Risk Customer")
    elif risk == "Medium Risk":
        st.warning("🟡 Medium Risk Customer")
    else:
        st.success("🟢 Low Risk Customer")

# Display Prediction History
st.divider()
st.subheader("📋 Prediction History")

if st.session_state.prediction_history:
    history_df = pd.DataFrame(
        st.session_state.prediction_history
    )
    st.dataframe(history_df, use_container_width=True)
    st.metric(
        "Total Predictions",
        len(st.session_state.prediction_history)
    )

# ==============================
# ANALYTICS DASHBOARD
# ==============================

st.divider()
st.title("📊 Customer Analytics Dashboard")

if st.session_state.prediction_history:

    analytics = pd.DataFrame(
        st.session_state.prediction_history
    )

    total = len(analytics)
    churn_count = (analytics["Prediction"] == "Churn").sum()
    stay_count = (analytics["Prediction"] == "Stay").sum()
    high_risk = (analytics["Risk Level"] == "High Risk").sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Predictions", total)
    col2.metric("Churn Customers", churn_count)
    col3.metric("Stay Customers", stay_count)
    col4.metric("High Risk Customers", high_risk)

    st.subheader("Customer Prediction Distribution")
    st.bar_chart(analytics["Prediction"].value_counts())

    st.subheader("Risk Level Distribution")
    st.bar_chart(analytics["Risk Level"].value_counts())

else:
    st.info("Make predictions to view analytics.")




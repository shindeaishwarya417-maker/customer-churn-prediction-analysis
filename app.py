import streamlit as st
import pandas as pd
import joblib

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CARE - Customer Analytics",
    page_icon="💙",
    layout="wide"
)

# ==========================================
# 2. PROFESSIONAL DASHBOARD DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

h1, h2, h3 {
    color: #163A5F;
    font-family: Arial, sans-serif;
    font-weight: 700;
}

p {
    color: #40546A;
    font-size: 16px;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #DCE5EF;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.stFormSubmitButton > button {
    background-color: #1769AA;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 22px;
    font-weight: bold;
}

.stFormSubmitButton > button:hover {
    background-color: #104B7A;
    color: white;
}

hr {
    border-color: #D5E0EC;
}

[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD MACHINE LEARNING MODEL
# ==========================================

@st.cache_resource
def load_care_model():
    return joblib.load("models/care_churn_model.pkl")


care_model = load_care_model()

# ==========================================
# 4. CARE HOME PAGE
# ==========================================

st.title("💙 CARE")

st.subheader("Customer Analytics and Retention Engine")

st.markdown("""
### AI-Powered Customer Churn Prediction
and Intelligent Retention Recommendation System
""")

st.divider()

st.success("CARE Machine Learning Model Loaded Successfully!")

st.write("""
CARE helps businesses understand customer behavior,
predict customer churn, classify customer risk levels,
and generate intelligent retention recommendations.
""")

# ==========================================
# 5. CUSTOMER INPUT FORM
# ==========================================

st.header("🔍 Customer Churn Prediction")

st.write("Enter customer details to predict churn probability.")

with st.form("customer_prediction_form"):

    st.subheader("1. Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox("Gender", ["Female", "Male"])
        senior = st.selectbox("Senior Citizen", [0, 1])
        partner = st.selectbox("Partner", ["Yes", "No"])
        dependents = st.selectbox("Dependents", ["Yes", "No"])

    with col2:
        tenure = st.slider("Tenure (Months)", 0, 72, 12)
        phone = st.selectbox("Phone Service", ["Yes", "No"])
        paperless = st.selectbox("Paperless Billing", ["Yes", "No"])

    st.subheader("2. Internet and Support Services")

    col3, col4 = st.columns(2)

    with col3:
        internet = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        multiple = st.selectbox(
            "Multiple Lines",
            ["No", "Yes", "No phone service"]
        )

        security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )

        backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

    with col4:
        protection = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

        support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )

    st.subheader("3. Contract and Billing Information")

    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    payment = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        value=70.0
    )

    total_charges = st.number_input(
        "Total Charges",
        min_value=0.0,
        value=840.0
    )

    predict_button = st.form_submit_button("Predict Churn")

# ==========================================
# 6. CHURN PREDICTION
# ==========================================

if predict_button:

    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": protection,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])

    probability = care_model.predict_proba(customer)[
        0, list(care_model.classes_).index("Yes")
    ]

    # ======================================
    # 7. CUSTOMER RISK CLASSIFICATION
    # ======================================

    if probability < 0.30:

        risk = "Low Risk"

        recommendations = [
            "Continue regular customer engagement.",
            "Monitor customer satisfaction."
        ]

    elif probability < 0.60:

        risk = "Medium Risk"

        recommendations = [
            "Send personalized engagement messages."
        ]

        if contract == "Month-to-month":
            recommendations.append(
                "Explain the benefits of long-term contracts."
            )

        if support == "No":
            recommendations.append(
                "Share available technical support options."
            )

    else:

        risk = "High Risk"

        recommendations = [
            "Priority retention follow-up."
        ]

        if contract == "Month-to-month":
            recommendations.append(
                "Offer a suitable long-term contract incentive."
            )

        if security == "No":
            recommendations.append(
                "Offer an Online Security consultation."
            )

        if support == "No":
            recommendations.append(
                "Offer technical support assistance."
            )

    # ======================================
    # 8. DISPLAY PREDICTION RESULTS
    # ======================================

    st.divider()

    st.header("📊 Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

    with col2:
        st.metric(
            "Customer Risk Category",
            risk
        )

    st.subheader("💡 Intelligent Retention Recommendations")

    for item in recommendations:
        st.success(item)

    st.caption(
        "Recommendations are rule-based suggestions and do not "
        "guarantee customer retention."
    )

# ==========================================
# 9. EXPLAINABLE AI (XAI)
# ==========================================

st.divider()

st.header("🔎 Explainable AI - Churn Influencing Factors")

st.write("""
This section explains which customer features
the CARE machine learning model relies on most
when predicting customer churn.
""")

xai_data = pd.DataFrame({
    "Feature": [
        "Tenure",
        "Internet Service",
        "Contract",
        "Online Security",
        "Tech Support",
        "Monthly Charges",
        "Streaming Movies",
        "Online Backup",
        "Device Protection",
        "Payment Method"
    ],
    "Importance": [
        0.2366,
        0.1410,
        0.1195,
        0.0364,
        0.0349,
        0.0271,
        0.0245,
        0.0240,
        0.0209,
        0.0201
    ]
})

xai_data = xai_data.set_index("Feature")

st.subheader("Top 10 Churn Influencing Factors")

st.bar_chart(xai_data)

st.subheader("Feature Importance Values")

st.dataframe(xai_data, use_container_width=True)

st.info("""
Higher importance indicates that the model relies more
on that feature for its predictive performance.
These values do not establish cause and effect.
""")

# ==========================================
# 10. APPLICATION FOOTER
# ==========================================

st.divider()

st.caption(
    "CARE | Customer Analytics and Retention Engine | AI-Powered Analytics"
)
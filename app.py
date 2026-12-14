import streamlit as st
import pandas as pd
import pickle


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Delivery Time Predictor",
    page_icon="🚚",
    layout="centered"
)


# =========================================================
# LOAD MODEL
# =========================================================

with open("delivery_time_model.pkl", "rb") as file:
    model = pickle.load(file)

with open("feature_columns.pkl", "rb") as file:
    feature_columns = pickle.load(file)


# =========================================================
# CSS
# =========================================================

st.markdown("""
<style>

/* ---------- Main Background ---------- */

.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
}


/* ---------- Hide Streamlit Header ---------- */

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}


/* ---------- Main Container ---------- */

.block-container {
    max-width: 900px;
    padding-top: 40px;
    padding-bottom: 40px;
}


/* ---------- Title ---------- */

.title {
    text-align: center;
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 17px;
    margin-bottom: 35px;
}


/* ---------- Main Card ---------- */

.input-card {
    background: #1e293b;
    padding: 32px;
    border-radius: 24px;
    border: 1px solid #334155;
    box-shadow: 0 15px 40px rgba(0,0,0,0.35);
}


/* ---------- Section Heading ---------- */

.card-description-text {
    text-align: center;
    color: #cbd5e1;
    font-size: 16px;
    font-weight: 500;
    line-height: 1.5;
}

.section-title {
    color: white;
    font-size: 22px;
    font-weight: 700;
    margin-bottom: 20px;
}


/* ---------- Labels ---------- */

label {
    color: #cbd5e1 !important;
}


/* ---------- Input boxes ---------- */

div[data-baseweb="input"] {
    background-color: #0f172a;
    border-radius: 10px;
}

div[data-baseweb="select"] {
    background-color: #0f172a;
    border-radius: 10px;
}


/* ---------- Button ---------- */

.stButton > button {
    width: 100%;
    height: 55px;
    border-radius: 14px;
    border: none;
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    font-size: 18px;
    font-weight: 700;
    margin-top: 20px;
    transition: 0.3s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(99,102,241,0.4);
}


/* ---------- Prediction Result ---------- */

.result-card {
    margin-top: 30px;
    background: linear-gradient(135deg, #312e81, #4c1d95);
    border-radius: 24px;
    padding: 40px 20px;
    text-align: center;
    border: 1px solid #6366f1;
    box-shadow: 0 15px 40px rgba(99,102,241,0.25);
}

.result-number {
    font-size: 64px;
    font-weight: 900;
    color: white;
    line-height: 1;
}

.result-unit {
    color: #c4b5fd;
    font-size: 22px;
    font-weight: 600;
    margin-top: 10px;
}


/* ---------- Info ---------- */

.info {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 25px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# TITLE
# =========================================================

st.markdown(
    '<div class="title">🚚 Delivery Time Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-powered food delivery time estimation</div>',
    unsafe_allow_html=True
)


# =========================================================
# INPUT CARD START
# =========================================================

st.markdown(
    '''
    <div class="input-card">
        <div class="card-description-text">
            Enter your order details and let the ML model estimate your delivery time.
        </div>
    </div>
    ''',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-title">📦 Enter Delivery Details</div>',
    unsafe_allow_html=True
)


# =========================================================
# INPUTS
# =========================================================

col1, col2 = st.columns(2)


with col1:

    order_id = st.number_input(
        "Order ID",
        min_value=1,
        value=1001,
        step=1
    )

    distance = st.number_input(
        "Distance (km)",
        min_value=0.1,
        value=5.0,
        step=0.1
    )

    preparation_time = st.number_input(
        "Preparation Time (min)",
        min_value=1,
        value=20,
        step=1
    )

    courier_experience = st.number_input(
        "Courier Experience (years)",
        min_value=0.0,
        value=2.0,
        step=0.5
    )


with col2:

    weather = st.selectbox(
        "Weather",
        ["Clear", "Foggy", "Rainy", "Snowy", "Windy"]
    )

    traffic = st.selectbox(
        "Traffic Level",
        ["High", "Low", "Medium"]
    )

    time_of_day = st.selectbox(
        "Time of Day",
        ["Afternoon", "Evening", "Morning", "Night"]
    )

    vehicle = st.selectbox(
        "Vehicle Type",
        ["Bike", "Car", "Scooter"]
    )


# =========================================================
# PREDICT BUTTON
# =========================================================

predict = st.button("🚀 Predict Delivery Time")


# =========================================================
# INPUT CARD END
# =========================================================


# =========================================================
# PREDICTION
# =========================================================

if predict:

    # Create dataframe with EXACT model columns
    input_data = pd.DataFrame(
        0,
        index=[0],
        columns=feature_columns
    )

    # Numerical features
    input_data["Order_ID"] = order_id
    input_data["Distance_km"] = distance
    input_data["Preparation_Time_min"] = preparation_time
    input_data["Courier_Experience_yrs"] = courier_experience


    # One-Hot Encoding

    input_data["Weather_" + weather] = 1

    input_data["Traffic_Level_" + traffic] = 1

    input_data["Time_of_Day_" + time_of_day] = 1

    input_data["Vehicle_Type_" + vehicle] = 1


    # Prediction
    prediction = model.predict(input_data)[0]

    prediction = max(0, prediction)


    # =====================================================
    # RESULT
    # =====================================================

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-number">{prediction:.2f}</div>
            <div class="result-unit">minutes</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    '<div class="info">Linear Regression • Food Delivery Prediction</div>',
    unsafe_allow_html=True
)
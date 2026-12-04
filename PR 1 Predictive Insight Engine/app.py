
import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Predictive Insight Engine",
    page_icon="🏡",
    layout="wide"
)

st.title("🏡 Predictive Insight Engine")
st.subheader("House Price Prediction using Machine Learning")

# Load model and features
BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

with open(BASE_DIR / "model_features.pkl", "rb") as file:
    features = pickle.load(file)

st.divider()
st.header("🏠 Enter Property Details")

col1, col2 = st.columns(2)

with col1:
    area_sqft = st.number_input(
        "Area (sqft)", min_value=100, value=1500
    )
    bedrooms = st.number_input(
        "Bedrooms", min_value=1, value=3
    )
    bathrooms = st.number_input(
        "Bathrooms", min_value=1, value=2
    )
    location_score = st.number_input(
        "Location Score", value=8.0
    )
    age_years = st.number_input(
        "Property Age", min_value=0, value=5
    )

with col2:
    distance_city_km = st.number_input(
        "Distance from City (km)", min_value=0.0, value=5.0
    )
    lot_size_sqft = st.number_input(
        "Lot Size (sqft)", min_value=0, value=2000
    )
    has_garage = st.selectbox("Garage", ["Yes", "No"])
    has_pool = st.selectbox("Swimming Pool", ["Yes", "No"])
    renovation_years_ago = st.number_input(
        "Years Since Renovation", min_value=0, value=2
    )

input_data = {
    "area_sqft": area_sqft,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "location_score": location_score,
    "age_years": age_years,
    "distance_city_km": distance_city_km,
    "lot_size_sqft": lot_size_sqft,
    "has_garage": int(has_garage == "Yes"),
    "has_pool": int(has_pool == "Yes"),
    "renovation_years_ago": renovation_years_ago
}

st.divider()

if st.button("Predict House Price", type="primary"):
    input_df = pd.DataFrame([input_data], columns=features)
    prediction = model.predict(input_df)[0]

    st.success("Prediction Completed Successfully!")
    st.metric("Estimated House Price", f"₹{prediction:,.2f}")
    st.metric("Price in Crores", f"₹{prediction / 10000000:.2f} Cr")

st.divider()
st.caption("Predictive Insight Engine | Machine Learning Project")

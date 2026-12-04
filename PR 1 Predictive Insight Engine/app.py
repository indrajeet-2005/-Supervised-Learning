
import streamlit as st
import pandas as pd
import pickle

# Page configuration
st.set_page_config(
    page_title="Predictive Insight Engine",
    page_icon="🏡",
    layout="wide"
)

# Load trained model and features
with open("house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

with open("model_features.pkl", "rb") as file:
    features = pickle.load(file)

# App heading
st.title("🏡 Predictive Insight Engine")
st.subheader("House Price Prediction using Machine Learning")

st.write(
    "Enter property details below to predict the estimated house price."
)

# Input fields
defaults = {
    "area_sqft": 1500,
    "bedrooms": 3,
    "bathrooms": 2,
    "location_score": 8.0,
    "age_years": 5,
    "distance_city_km": 4.0,
    "lot_size_sqft": 2000,
    "has_garage": 1,
    "has_pool": 0,
    "renovation_years_ago": 2
}

labels = {
    "area_sqft": "Area (sq. ft.)",
    "bedrooms": "Bedrooms",
    "bathrooms": "Bathrooms",
    "location_score": "Location Score",
    "age_years": "Property Age (years)",
    "distance_city_km": "Distance from City (km)",
    "lot_size_sqft": "Lot Size (sq. ft.)",
    "has_garage": "Has Garage?",
    "has_pool": "Has Swimming Pool?",
    "renovation_years_ago": "Years Since Renovation"
}

st.markdown("### 🏠 Property Details")

input_data = {}

with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    for i, feature in enumerate(features):
        container = col1 if i % 2 == 0 else col2

        with container:
            label = labels.get(feature, feature.replace("_", " ").title())
            default = defaults.get(feature, 0)

            if feature in ["has_garage", "has_pool"]:
                input_data[feature] = st.selectbox(
                    label, [0, 1],
                    index=int(default)
                )
            else:
                input_data[feature] = st.number_input(
                    label,
                    min_value=0.0,
                    value=float(default),
                    step=1.0
                )

    submitted = st.form_submit_button(
        "🔮 Predict House Price",
        use_container_width=True
    )

if submitted:
    input_df = pd.DataFrame([input_data], columns=features)

    prediction = model.predict(input_df)[0]

    st.success("Prediction Generated Successfully!")

    st.metric(
        "🏡 Estimated House Price",
        f"₹{prediction:,.2f}"
    )

    st.caption(
        "This is a machine-learning estimate, not an official property valuation."
    )

st.divider()
st.markdown(
    "### 💡 Predictive Insight Engine | Built with Python & Streamlit"
)
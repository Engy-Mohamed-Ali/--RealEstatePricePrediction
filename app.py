import streamlit as st
import pandas as pd
import joblib
import os

# Page Configuration
st.set_page_config(
    page_title="Real Estate Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load trained model
MODEL_PATH = os.path.join("models", "best_model.pkl")

model = joblib.load(MODEL_PATH)

# Load dataset for input options
DATA_PATH = os.path.join("data", "house_prices.csv")

df = pd.read_csv(DATA_PATH)

# Prepare categorical options
df["MSSubClass"] = df["MSSubClass"].astype(str)

neighborhood_options = sorted(df["Neighborhood"].unique())
house_style_options = sorted(df["HouseStyle"].unique())
subclass_options = sorted(df["MSSubClass"].unique())

# Application Title
st.title("🏠 Real Estate Price Prediction System")

st.write(
    "Enter the property details below to estimate its sale price."
)

# Property Information Form

st.subheader("Property Details")

col1, col2 = st.columns(2)

with col1:
    living_area = st.number_input(
        "Living Area (sq ft)",
        min_value=334,
        max_value=5642,
        value=1500,
        step=50
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=0,
        max_value=8,
        value=3
    )

    bathrooms = st.number_input(
        "Full Bathrooms",
        min_value=0,
        max_value=3,
        value=2
    )

    overall_quality = st.slider(
        "Overall Quality",
        min_value=1,
        max_value=10,
        value=6
    )

with col2:
    garage_cars = st.number_input(
        "Garage Capacity (Cars)",
        min_value=0,
        max_value=4,
        value=2
    )

    house_age = st.number_input(
        "House Age (Years)",
        min_value=0,
        max_value=136,
        value=20
    )

    neighborhood = st.selectbox(
        "Neighborhood",
        neighborhood_options
    )

    house_style = st.selectbox(
        "House Style",
        house_style_options
    )

    subclass = st.selectbox(
        "Building Class",
        subclass_options
    )

# Predict House Price

st.divider()

if st.button("Predict House Price", type="primary", use_container_width=True):

    # Collect user inputs
    input_data = pd.DataFrame([{
        "GrLivArea": living_area,
        "BedroomAbvGr": bedrooms,
        "FullBath": bathrooms,
        "OverallQual": overall_quality,
        "Neighborhood": neighborhood,
        "HouseStyle": house_style,
        "MSSubClass": subclass,
        "GarageCars": garage_cars,
        "HouseAge": house_age
    }])

    # Generate prediction
    predicted_price = model.predict(input_data)[0]

    # Display prediction
    st.success("Prediction completed successfully!")

    st.metric(
        label="Estimated House Price",
        value=f"${predicted_price:,.2f}"
    )

    st.caption(
        "This is an estimated price based on historical Ames Housing data."
    )
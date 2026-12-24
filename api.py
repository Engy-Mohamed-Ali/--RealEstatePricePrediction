from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
import joblib
import os
import csv
import json
import time
from datetime import datetime

# Initialize API
app = FastAPI(
    title="Real Estate Price Prediction API",
    description="API for predicting residential property prices.",
    version="1.0"
)

# Load trained model
model = joblib.load("models/best_model.pkl")


# Monitoring Configuration
LOG_DIR = "outputs/monitoring"
LOG_FILE = os.path.join(LOG_DIR, "prediction_logs.csv")

os.makedirs(LOG_DIR, exist_ok=True)


# Log Prediction Data
def log_prediction(input_data, predicted_price, latency):
    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Input Data",
                "Predicted Price",
                "Latency (ms)"
            ])

        writer.writerow([
            datetime.now().isoformat(),
            json.dumps(input_data, ensure_ascii=False),
            round(predicted_price, 2),
            round(latency, 2)
        ])


# Define input data structure
class HouseFeatures(BaseModel):
    GrLivArea: int = Field(gt=0)
    BedroomAbvGr: int = Field(ge=0)
    FullBath: int = Field(ge=0)
    OverallQual: int = Field(ge=1, le=10)
    Neighborhood: str
    HouseStyle: str
    MSSubClass: str
    GarageCars: int = Field(ge=0)
    HouseAge: int = Field(ge=0)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Real Estate Price Prediction API is running!"
    }


# Prediction endpoint
@app.post("/predict")
def predict_price(house: HouseFeatures):

    # Start measuring response time
    start_time = time.perf_counter()

    # Prepare input data
    input_data = pd.DataFrame([house.model_dump()])

    # Generate prediction
    predicted_price = float(model.predict(input_data)[0])

    # Calculate latency
    latency = (time.perf_counter() - start_time) * 1000

    # Log prediction for monitoring
    log_prediction(
        house.model_dump(),
        predicted_price,
        latency
    )

    # Return prediction result
    return {
        "predicted_price": round(predicted_price, 2),
        "currency": "USD"
    }
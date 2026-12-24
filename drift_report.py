import pandas as pd
import json
import os

from evidently import Report
from evidently.presets import DataDriftPreset


# Feature Columns
feature_columns = [
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "OverallQual",
    "Neighborhood",
    "HouseStyle",
    "MSSubClass",
    "GarageCars",
    "HouseAge"
]


# Load Reference Data
reference_data = pd.read_csv("data/house_prices.csv")

# Feature Engineering
reference_data["HouseAge"] = (
    reference_data["YrSold"] - reference_data["YearBuilt"]
)

reference_data["MSSubClass"] = (
    reference_data["MSSubClass"].astype(str)
)

reference_data = reference_data[feature_columns].copy()


# Load Current Data
LOG_FILE = "outputs/monitoring/prediction_logs.csv"

current_logs = pd.read_csv(LOG_FILE)

# Extract Input Features from JSON
current_data = pd.json_normalize(
    current_logs["Input Data"].apply(json.loads)
)

current_data["MSSubClass"] = (
    current_data["MSSubClass"].astype(str)
)

current_data = current_data[feature_columns].copy()


# Generate Data Drift Report
report = Report([
    DataDriftPreset()
])

snapshot = report.run(
    current_data=current_data,
    reference_data=reference_data
)


# Save HTML Report
REPORT_DIR = "outputs/drift_reports"

os.makedirs(REPORT_DIR, exist_ok=True)

report_path = os.path.join(
    REPORT_DIR,
    "data_drift_report.html"
)

snapshot.save_html(report_path)

json_path = os.path.join(
    REPORT_DIR,
    "data_drift_report.json"
)

with open(json_path, "w", encoding="utf-8") as file:
    file.write(snapshot.json())

print("JSON report saved at:", json_path)

print("Data Drift Report generated successfully!")
print("Report saved at:", report_path)
print("Reference records:", len(reference_data))
print("Current records:", len(current_data))
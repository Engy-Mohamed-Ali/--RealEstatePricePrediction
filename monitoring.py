
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import json
import sys
import subprocess

# Page Configuration
st.set_page_config(
    page_title="Model Monitoring Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard Title
st.title("📊 Model Monitoring Dashboard")
st.write("Monitor prediction activity, response time, and data drift.")

# Load Monitoring Data
LOG_FILE = os.path.join(
    "outputs",
    "monitoring",
    "prediction_logs.csv"
)

if not os.path.exists(LOG_FILE):
    st.warning("No monitoring data available yet.")
    st.stop()

df = pd.read_csv(LOG_FILE)

if df.empty:
    st.warning("No prediction records found.")
    st.stop()

# Prepare Data
df["Timestamp"] = pd.to_datetime(df["Timestamp"])
df["Predicted Price"] = pd.to_numeric(df["Predicted Price"])
df["Latency (ms)"] = pd.to_numeric(df["Latency (ms)"])

# Missing Values Monitoring
st.subheader("Missing Values Monitoring")

input_data = pd.json_normalize(
    df["Input Data"].apply(json.loads)
)

missing_rates = (
    input_data.isnull().mean() * 100
).round(2)

missing_df = pd.DataFrame({
    "Feature": missing_rates.index,
    "Missing Rate (%)": missing_rates.values
})

st.dataframe(
    missing_df,
    use_container_width=True
)

# Input Feature Distributions
st.divider()
st.subheader("Input Feature Distributions")

numerical_features = [
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "OverallQual",
    "GarageCars",
    "HouseAge"
]

categorical_features = [
    "Neighborhood",
    "HouseStyle",
    "MSSubClass"
]

st.write("Numerical Features")

for i in range(0, len(numerical_features), 2):
    cols = st.columns(2)

    for j, feature in enumerate(numerical_features[i:i+2]):
        with cols[j]:
            fig, ax = plt.subplots()
            ax.hist(input_data[feature], bins=min(10, len(input_data)))
            ax.set_title(feature)
            ax.set_xlabel(feature)
            ax.set_ylabel("Frequency")
            st.pyplot(fig)
            plt.close(fig)

st.write("Categorical Features")

for feature in categorical_features:
    fig, ax = plt.subplots()
    input_data[feature].value_counts().plot(
        kind="bar",
        ax=ax
    )
    ax.set_title(feature)
    ax.set_xlabel(feature)
    ax.set_ylabel("Frequency")
    plt.xticks(rotation=45)
    st.pyplot(fig)
    plt.close(fig)

# Key Metrics
st.subheader("Monitoring Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Predictions",
    len(df)
)

col2.metric(
    "Average Predicted Price",
    f"${df['Predicted Price'].mean():,.2f}"
)

col3.metric(
    "Average Latency",
    f"{df['Latency (ms)'].mean():.2f} ms"
)

col4.metric(
    "Maximum Latency",
    f"{df['Latency (ms)'].max():.2f} ms"
)

st.divider()

# Prediction Distribution
st.subheader("Predicted Price Distribution")

fig, ax = plt.subplots()
ax.hist(
    df["Predicted Price"],
    bins=min(10, len(df))
)
ax.set_xlabel("Predicted Price (USD)")
ax.set_ylabel("Number of Predictions")
ax.set_title("Distribution of Predicted Prices")

st.pyplot(fig)
plt.close(fig)

# Latency Analysis
st.subheader("API Response Time")

fig, ax = plt.subplots()
ax.plot(
    range(1, len(df) + 1),
    df["Latency (ms)"],
    marker="o"
)
ax.set_xlabel("Prediction Number")
ax.set_ylabel("Latency (ms)")
ax.set_title("Prediction Latency")

st.pyplot(fig)
plt.close(fig)

# Data Drift Monitoring
st.divider()
st.subheader("Data Drift Monitoring")

DRIFT_REPORT = os.path.join(
    "outputs",
    "drift_reports",
    "data_drift_report.html"
)

DRIFT_JSON = os.path.join(
    "outputs",
    "drift_reports",
    "data_drift_report.json"
)

# Automatically update drift reports when new predictions are logged
if (
    not os.path.exists(DRIFT_REPORT)
    or not os.path.exists(DRIFT_JSON)
    or os.path.getmtime(LOG_FILE) > os.path.getmtime(DRIFT_REPORT)
    or os.path.getmtime(LOG_FILE) > os.path.getmtime(DRIFT_JSON)
):
    try:
        os.makedirs(os.path.dirname(DRIFT_REPORT), exist_ok=True)

        result = subprocess.run(
            [sys.executable, "drift_report.py"],
            check=True,
            capture_output=True,
            text=True
        )

        st.success("Drift report updated automatically.")

    except subprocess.CalledProcessError as e:
        st.error("Failed to update the drift report.")
        st.code(e.stderr)

if os.path.exists(DRIFT_REPORT) and os.path.exists(DRIFT_JSON):

    with open(DRIFT_JSON, "r", encoding="utf-8") as file:
        drift_data = json.load(file)

    drift_metric = next(
        (
            metric for metric in drift_data["metrics"]
            if metric["metric_name"].startswith("DriftedColumnsCount")
        ),
        None
    )

    if drift_metric is not None:

        drifted_count = int(drift_metric["value"]["count"])
        drift_share = float(drift_metric["value"]["share"])

        total_features = len(numerical_features) + len(categorical_features)

        col1, col2 = st.columns(2)

        col1.metric(
            "Drifted Features",
            f"{drifted_count} / {total_features}"
        )

        col2.metric(
            "Drift Share",
            f"{drift_share:.0%}"
        )

        if drifted_count > 0:
            st.warning("Dataset Drift Detected")
        else:
            st.success("No Dataset Drift Detected")

        current_records = len(df)

        st.caption(
            f"The current dataset contains {current_records} prediction records. "
            f"This result is preliminary because the number of records is limited."
        )

    else:
        st.warning("Drift metrics could not be found in the report.")

    with open(DRIFT_REPORT, "rb") as file:
        report_data = file.read()

    st.download_button(
        label="Download Detailed Drift Report",
        data=report_data,
        file_name="data_drift_report.html",
        mime="text/html"
    )

else:
    st.info("Data Drift Report is not available yet.")

# Prediction History
st.divider()
st.subheader("Prediction History")

st.dataframe(
    df,
    use_container_width=True
)

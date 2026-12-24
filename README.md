# Real Estate Price Prediction System

## Project Overview

This project is a Machine Learning-based system that predicts residential property prices using historical housing data.

The system provides price predictions through a Streamlit web application and a FastAPI REST API. It also includes model evaluation, experiment tracking, and monitoring capabilities.

**Important:** Predictions are estimates based on historical data. They are not formal property valuations or current market prices.

## Dataset

- **Dataset:** Ames Housing
- **Location:** Ames, Iowa, USA
- **Records:** 1,460
- **Target Variable:** SalePrice
- **Currency:** USD
- **Area Unit:** Square Feet (sq ft)
- **Source:** [OpenML Dataset 42165](https://www.openml.org/d/42165)

The dataset contains historical residential property records. It does not represent the current Egyptian real estate market.

## Features

The model uses the following input features:

| Feature | Description |
|---|---|
| GrLivArea | Above-ground living area (sq ft) |
| BedroomAbvGr | Number of bedrooms above ground |
| FullBath | Number of full bathrooms |
| OverallQual | Overall material and finish quality |
| Neighborhood | Physical location within Ames |
| HouseStyle | Type of dwelling |
| MSSubClass | Building class |
| GarageCars | Garage capacity in cars |
| HouseAge | Property age at the time of sale |

## Machine Learning Models

The following regression models were evaluated:

- Dummy Regressor (Baseline)
- Linear Regression
- Ridge Regression
- Lasso Regression
- Random Forest Regressor
- Gradient Boosting Regressor

The models were compared using Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE), with cross-validation.

## Final Model

Gradient Boosting was selected as the final model.

Hyperparameter tuning was performed using GridSearchCV with 5-fold cross-validation.

**Best Parameters:**

- `n_estimators`: 200
- `learning_rate`: 0.1
- `max_depth`: 3

**Final Test Results:**

- MAE: $18,478.99
- RMSE: $27,339.25
- Cross-Validation RMSE: $31,218.41

## Project Structure

```text
RealEstatePricePrediction/
│
├── data/
│   ├── dataset_42165.arff
│   └── house_prices.csv
│
├── notebooks/
│   └── RealEstate_Price_Prediction.ipynb
│
├── models/
│   ├── best_model.pkl
│   └── model_registry.json
│
├── outputs/
│   ├── eda/
│   ├── evaluation/
│   │   └── tuning_report.json
│   ├── monitoring/
│   ├── drift_reports/
│   └── experiment_results.json
│
├── app.py
├── api.py
├── monitoring.py
├── drift_report.py
├── experiment_tracking.py
├── download_data.py
├── requirements.txt
├── DATA_DICTIONARY.md
├── FINAL_REPORT.md
├── RETRAINING_POLICY.md
└── README.md
```

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Seaborn
- Streamlit
- FastAPI
- Pydantic
- Evidently
- Joblib

## Installation

Clone the repository:

```bash
git clone https://github.com/Engy-Mohamed-Ali/--RealEstatePricePrediction.git
cd --RealEstatePricePrediction
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

### Streamlit Prediction Application

```bash
streamlit run app.py
```

### FastAPI

```bash
uvicorn api:app --reload
```

Open the API documentation:

`http://127.0.0.1:8000/docs`

### Monitoring Dashboard

```bash
streamlit run monitoring.py
```

### Data Drift Report

```bash
python drift_report.py
```

The generated HTML report is saved in:

`outputs/drift_reports/data_drift_report.html`

### Experiment Tracking and Model Registry

```bash
python experiment_tracking.py
```

## API Usage Example

The FastAPI prediction endpoint is:

`POST /predict`

Example request:

```json
{
  "GrLivArea": 1710,
  "BedroomAbvGr": 3,
  "FullBath": 2,
  "OverallQual": 7,
  "Neighborhood": "CollgCr",
  "HouseStyle": "2Story",
  "MSSubClass": "60",
  "GarageCars": 2,
  "HouseAge": 5
}
```

Example response:

```json
{
  "predicted_price": 203176.29,
  "currency": "USD"
}
```

The API validates input fields before generating a prediction. Missing or invalid required values are rejected with an HTTP 422 response.

## Monitoring

The project monitors:

- Prediction activity.
- Predicted price distribution.
- Input feature distributions.
- Missing values in accepted prediction records.
- Model inference processing time.
- Data drift.

The API records prediction inputs, predicted prices, timestamps, and inference processing times.

**Latest Monitoring Test Results:**

- Total prediction records: 12
- Average predicted price: $250,815.84
- Average inference processing time: 44.20 ms
- Maximum inference processing time: 119.39 ms
- Drifted features: 9 out of 9
- Drift share: 100%

The drift report is automatically updated when new prediction records are added.

These results are based on a small set of test predictions and are preliminary. Data drift indicates differences between input feature distributions and the reference dataset. It does not necessarily mean that model accuracy has decreased.

Actual sale prices are not currently collected through the API, so continuous evaluation using new real-world sales is not yet available.

## Retraining Policy

The project includes a documented retraining policy in `RETRAINING_POLICY.md`.

Retraining is considered when significant data drift is detected, new labeled property records become available, or prediction errors increase when actual sale prices are available.

Data drift alone does not automatically trigger retraining. New models must be evaluated and approved before replacing the existing model, with the previous stable model preserved for rollback.

## Limitations

- The dataset represents historical properties in Ames, Iowa.
- Predictions may not reflect current market conditions.
- The dataset does not represent the Egyptian real estate market.
- Some neighborhoods and property styles have limited observations.
- Monitoring results are preliminary because the current prediction sample is small.
- Actual sale prices are not currently collected through the API.
- The OpenML license metadata is not clearly specified in the project source.

## Future Work

- Use updated real estate datasets.
- Include more detailed location information.
- Collect actual sale prices for continuous model evaluation.
- Improve prediction reliability with uncertainty estimation.
- Apply model explainability techniques.

## License and Data Usage

The dataset is referenced through OpenML Dataset 42165. Its license metadata is not clearly specified in the project source. Users should verify the original dataset's terms before redistributing it.

## Disclaimer

This project is developed for educational and academic purposes. Its predictions are machine learning estimates and should not be used as official property valuations or financial decisions.

# Real Estate Price Prediction System
## Final Technical Report

## Project Overview

The Real Estate Price Prediction System is a Machine Learning-based application designed to estimate residential property prices using historical housing data.

The project follows a complete Machine Learning workflow, including data exploration, preprocessing, model development, evaluation, deployment, experiment tracking, and monitoring.

The final system provides predictions through a Streamlit web application and a FastAPI REST API.

**Important:** Predictions are estimates based on historical data. They are not formal property valuations or current market prices.

---

## Dataset Description

The project uses the Ames Housing dataset.

| Item | Description |
|---|---|
| Dataset | Ames Housing |
| Source | OpenML Dataset 42165 |
| Location | Ames, Iowa, USA |
| Number of Records | 1,460 |
| Target Variable | SalePrice |
| Currency | USD |
| Area Unit | Square Feet (sq ft) |

The dataset contains historical residential property records and is used for supervised regression.

The dataset does not represent the current Egyptian real estate market.

### Selected Features

The model uses nine input features:

- GrLivArea
- BedroomAbvGr
- FullBath
- OverallQual
- Neighborhood
- HouseStyle
- MSSubClass
- GarageCars
- HouseAge

The target variable is `SalePrice`.

### Feature Engineering

The `HouseAge` feature was created using:

`HouseAge = YrSold - YearBuilt`

The original `YearBuilt` and `YrSold` columns were removed after creating the new feature.

The target variable `SalePrice` was excluded from the input features to prevent target leakage.

---

## Data Exploration and Preparation

The dataset was inspected to understand its structure, quality, and distributions.

### Data Quality Checks

- Missing values were checked.
- Duplicate records were checked.
- Potential outliers were identified using the IQR method.
- Extreme property records were inspected.
- Invalid values were checked.

No missing values or duplicate records were found in the selected dataset.

Potential outliers were inspected, and plausible property records were retained rather than removed automatically.

### Target Variable Analysis

The SalePrice distribution showed:

| Statistic | Value |
|---|---:|
| Mean | $180,921.20 |
| Median | $163,000 |
| Minimum | $34,900 |
| Maximum | $755,000 |

### Feature Preprocessing

A preprocessing pipeline was created using ColumnTransformer.

**Numerical features:**
- Median imputation.
- StandardScaler.

**Categorical features:**
- Most frequent imputation.
- OneHotEncoder with `handle_unknown="ignore"`.

All preprocessing steps were included inside the Machine Learning Pipeline.

This ensures that preprocessing is fitted on training data rather than the complete dataset.

### Data Splitting

The dataset was divided into:

| Dataset | Records | Percentage |
|---|---:|---:|
| Training | 1,168 | 80% |
| Testing | 292 | 20% |

The split used `random_state=42`.

---

## Model Development

Six regression approaches were evaluated:

- Dummy Regressor (Baseline)
- Linear Regression
- Ridge Regression
- Lasso Regression
- Random Forest Regressor
- Gradient Boosting Regressor

Five-fold cross-validation was used to compare model performance on the training data.

### Model Comparison

| Model | CV MAE (USD) | CV RMSE (USD) |
|---|---:|---:|
| Gradient Boosting | 20,232.22 | 31,254.17 |
| Random Forest | 20,924.98 | 33,183.43 |
| Lasso | 21,435.02 | 33,928.22 |
| Ridge | 21,520.81 | 34,001.30 |
| Linear Regression | 21,637.45 | 34,167.38 |
| Dummy Regressor | 56,340.48 | 77,051.14 |

Gradient Boosting achieved the lowest cross-validation RMSE and was selected for further tuning.

---

## Hyperparameter Tuning

GridSearchCV was used to optimize the Gradient Boosting model.

The search evaluated 27 parameter combinations using five-fold cross-validation, resulting in 135 model fits.

### Search Parameters

| Parameter | Tested Values |
|---|---|
| n_estimators | 100, 200, 300 |
| learning_rate | 0.03, 0.05, 0.1 |
| max_depth | 2, 3, 4 |

### Best Parameters

| Parameter | Selected Value |
|---|---:|
| n_estimators | 200 |
| learning_rate | 0.1 |
| max_depth | 3 |

The best cross-validation RMSE after tuning was **$31,218.41**.

---

## Final Model Evaluation

The tuned Gradient Boosting model was evaluated on the test dataset.

| Metric | Before Tuning | After Tuning |
|---|---:|---:|
| MAE | $18,951.97 | $18,478.99 |
| RMSE | $27,991.01 | $27,339.25 |

The tuned model improved both evaluation metrics.

- MAE measures the average absolute difference between actual and predicted prices.
- RMSE gives greater weight to larger prediction errors.

The final model achieved:

- **Test MAE:** $18,478.99
- **Test RMSE:** $27,339.25
- **Cross-Validation RMSE:** $31,218.41

The tuned pipeline was saved as:

`models/best_model.pkl`

---

## Residual Analysis

Residuals were calculated as:

`Residual = Actual Price - Predicted Price`

A positive residual indicates underprediction, while a negative residual indicates overprediction.

The analysis included:

- Actual versus predicted prices.
- Residual distribution.
- Prediction errors across price ranges.
- Prediction errors across neighborhoods.
- Prediction errors across house styles.

The model showed higher prediction errors for expensive properties and some neighborhoods and property styles.

The highest price range had a larger MAE than the lower price ranges, indicating that prediction errors vary across property groups.

Some neighborhoods and house styles had very few test records, so their individual error estimates should be interpreted cautiously.

---

## Application Deployment

The final model was integrated into two interfaces.

### Streamlit Web Application

File: `app.py`

The application allows users to enter property information, including:

- Living area.
- Bedrooms.
- Bathrooms.
- Overall quality.
- Garage capacity.
- Property age.
- Neighborhood.
- House style.
- Building class.

The application returns an estimated property price in USD.

### FastAPI REST API

File: `api.py`

The API provides:

- A home endpoint to check API availability.
- A prediction endpoint at `/predict`.
- Input validation using Pydantic.
- Prediction using the saved model.
- Prediction logging.

The interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

### API Testing

The prediction endpoint was tested successfully using different property inputs.

A sample request returned:

`{"predicted_price": 203176.29, "currency": "USD"}`

Additional test cases included small, medium-sized, large modern, and older properties. All four additional prediction requests returned HTTP 200 responses.

Input validation tests were also performed:

| Test | Expected Result | Actual Result |
|---|---|---|
| Valid input | Successful prediction | Passed |
| Missing required field | HTTP 422 | Passed |
| Negative living area | HTTP 422 | Passed |
| OverallQual greater than 10 | HTTP 422 | Passed |

---

## Model Monitoring

The project includes a monitoring dashboard implemented in:

`monitoring.py`

The API stores prediction logs in:

`outputs/monitoring/prediction_logs.csv`

Each record contains:

- Timestamp.
- Input data.
- Predicted price.
- Inference processing time.

### Monitoring Metrics

Twelve prediction records were collected during testing.

| Metric | Value |
|---|---:|
| Total Predictions | 12 |
| Average Predicted Price | $250,815.84 |
| Average Inference Time | 44.20 ms |
| Maximum Inference Time | 119.39 ms |
| Minimum Inference Time | 11.85 ms |

The dashboard also includes:

- Missing values monitoring for accepted prediction records.
- Numerical input feature distributions.
- Categorical input feature distributions.
- Predicted price distribution.
- Inference time visualization.
- Prediction history.
- Data drift monitoring.

The API records prediction inputs, predicted prices, timestamps, and inference processing times.

The inference processing time measures the prediction processing operation and does not represent the complete network response time.

The current sample represents testing activity rather than production traffic.

---

## Data Drift Analysis

Evidently was used to generate a data drift report.

The reference dataset contained 1,460 records, while the current monitoring dataset contained 12 prediction records.

### Drift Results

| Metric | Result |
|---|---:|
| Drifted Features | 9 out of 9 |
| Drift Share | 100% |
| Current Records | 12 |
| Reference Records | 1,460 |

The report detected differences between the current input feature distributions and the reference dataset.

The drift report was automatically updated after new prediction records were added.

The feature-level drift measurements changed as different property inputs were submitted. However, the overall result remained 9 out of 9 drifted features in the latest report.

The current monitoring sample is very small compared with the reference dataset. Therefore, these results are preliminary and cannot establish reliable population-level drift or indicate that model accuracy has decreased.

Data drift measures changes in input data distributions. Actual sale prices are required to evaluate prediction errors on newly observed properties.

The generated report is saved at:

`outputs/drift_reports/data_drift_report.html`

---

## Experiment Tracking and Model Registry

Experiment results are stored in:

`outputs/experiment_results.json`

The project also maintains a simple JSON-based model registry:

`models/model_registry.json`

The registry records:

- Model name.
- Model file.
- Test MAE.
- Test RMSE.
- Best hyperparameters.
- Cross-validation RMSE.
- Registration timestamp.
- Model status.

The final tuned Gradient Boosting model was successfully registered.

This is a lightweight experiment tracking and registry implementation using JSON files.

---

## Retraining Policy

The project includes a retraining policy documented in:

`RETRAINING_POLICY.md`

Retraining should be considered when:

- Significant input data drift is detected.
- New labeled property records become available.
- Prediction errors increase when actual sale prices become available.

A new model must be evaluated using MAE and RMSE and compared with the currently registered model before approval.

The previous stable model should be preserved to support rollback if a new model performs worse.

Data drift alone does not automatically trigger retraining.

---

## Limitations

The project has several limitations:

- The dataset represents historical properties in Ames, Iowa.
- Predictions may not reflect current real estate market conditions.
- The dataset does not represent the Egyptian real estate market.
- Some neighborhoods and house styles have limited observations.
- The current monitoring dataset contains only 12 prediction records.
- Actual sale prices are not currently collected through the API, so continuous evaluation using new sales is not available.
- Data drift results are preliminary due to the small monitoring sample.
- The OpenML license field is not specified in the retrieved dataset metadata.

---

## Future Work

Possible improvements include:

- Using updated and more geographically diverse housing datasets.
- Adding more detailed location features.
- Collecting actual sale prices for continuous model evaluation.
- Introducing prediction uncertainty estimates.
- Applying model explainability techniques.
- Expanding monitoring using a larger number of incoming records.

---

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
├── RETRAINING_POLICY.md
├── README.md
├── DATA_DICTIONARY.md
└── FINAL_REPORT.md
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- FastAPI
- Pydantic
- Evidently
- Joblib

---

## References

- [OpenML - Ames Housing Dataset 42165](https://www.openml.org/d/42165)
- [De Cock (2011) - Ames, Iowa: Alternative to the Boston Housing Data](https://doi.org/10.1080/10691898.2011.11889627)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Evidently Documentation](https://docs.evidentlyai.com/)

---

## Conclusion

The project successfully developed an end-to-end residential price prediction system using historical housing data.

It includes data preparation, regression model comparison, hyperparameter tuning, model evaluation, deployment through Streamlit and FastAPI, and basic model monitoring and experiment tracking.

The tuned Gradient Boosting model achieved a test MAE of $18,478.99 and a test RMSE of $27,339.25.

The monitoring dashboard successfully recorded 12 test predictions and generated updated data drift reports.

The system demonstrates a complete academic Machine Learning workflow while documenting the limitations of its dataset and current monitoring setup.
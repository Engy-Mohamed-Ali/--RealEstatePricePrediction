# Model Retraining Policy

## Purpose

This policy defines when the Real Estate Price Prediction model should be reviewed and retrained to maintain reliable predictions.

## Retraining Triggers

Model retraining should be considered when:

- Significant data drift is detected in incoming property features.
- New labeled property records become available.
- Model prediction errors increase based on actual sale prices.

Data drift alone does not automatically trigger retraining. It should be investigated alongside additional data and model performance measurements.

## Model Evaluation

The new model must be evaluated using:

- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).

The new model should be compared with the currently deployed model using the same evaluation dataset.

## Model Acceptance

A new model can be accepted when:

- It achieves lower MAE and RMSE than the current model.
- Its predictions are evaluated on unseen data.
- Its performance is reviewed before deployment.

## Rollback Strategy

The previous model version should be preserved.

If the new model performs worse after deployment, the previous stable model should be restored.

## Current Project Limitations

- The current monitoring dataset contains 12 prediction records collected during API testing, not production traffic.
- Actual sale prices are not currently collected through the API.
- Therefore, model performance cannot yet be continuously evaluated using new real-world sales.
- Drift was detected in all 9 monitored input features, but these results are preliminary because the monitoring sample is small.
- Data drift does not necessarily indicate a decrease in model accuracy.

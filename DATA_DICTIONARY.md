# Data Dictionary

## Dataset Information

| Item | Description |
|---|---|
| Dataset Name | Ames Housing |
| Source | OpenML Dataset 42165 |
| Location | Ames, Iowa, USA |
| Number of Records | 1,460 |
| Target Variable | SalePrice |
| Target Unit | US Dollars (USD) |
| Area Unit | Square Feet (sq ft) |

## Input Features

| Feature | Data Type | Description | Unit / Values |
|---|---|---|---|
| GrLivArea | Numerical | Above-ground living area | Square Feet |
| BedroomAbvGr | Numerical | Number of bedrooms above ground | Count |
| FullBath | Numerical | Number of full bathrooms | Count |
| OverallQual | Numerical | Overall material and finish quality | Scale from 1 to 10 |
| Neighborhood | Categorical | Physical location within Ames | Neighborhood category |
| HouseStyle | Categorical | Type of dwelling | House style category |
| MSSubClass | Categorical | Building class | Building class code |
| GarageCars | Numerical | Garage capacity | Number of cars |
| HouseAge | Numerical | Age of the property at the time of sale | Years |

## Target Variable

| Feature | Data Type | Description | Unit |
|---|---|---|---|
| SalePrice | Numerical | Historical sale price of the property | USD |

## Feature Engineering

The `HouseAge` feature was derived from:

`HouseAge = YrSold - YearBuilt`

The original `YearBuilt` and `YrSold` columns were removed after creating `HouseAge`.

## Data Preprocessing

- Numerical missing values are handled using median imputation.
- Categorical missing values are handled using most frequent imputation.
- Numerical features are scaled using StandardScaler.
- Categorical features are encoded using OneHotEncoder.
- Preprocessing is included inside the Machine Learning Pipeline to prevent data leakage.

## Dataset Source and License

**Dataset Source:** OpenML - House Prices (Dataset ID: 42165).

**Original Research Reference:**

De Cock, D. (2011). *Ames, Iowa: Alternative to the Boston Housing Data as an End of Semester Regression Project*. Journal of Statistics Education, 19(3).

**License Information:**

The license field for OpenML Dataset 42165 is listed as NA (not specified). The GPL-2 license associated with the separate AmesHousing R package should not be assumed to apply to this OpenML copy.

The dataset is used for academic and educational purposes. Its original usage and redistribution terms should be verified before redistribution.

**Source Links:**
- https://www.openml.org/d/42165
- https://doi.org/10.1080/10691898.2011.11889627

## Notes

- The dataset represents historical properties in Ames, Iowa.
- `SalePrice` is the prediction target and is not used as an input feature.
- The model estimates historical-data-based prices and does not provide official property valuations.
- The dataset does not represent the current Egyptian real estate market.
import pandas as pd
import arff

# Load original dataset
with open("data/dataset_42165.arff", "r") as file:
    dataset = arff.load(file)

columns = [attribute[0] for attribute in dataset["attributes"]]

df = pd.DataFrame(dataset["data"], columns=columns)

# Select features required for the project
features = [
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "YearBuilt",
    "YrSold",
    "OverallQual",
    "Neighborhood",
    "HouseStyle",
    "MSSubClass",
    "GarageCars"
]

df = df[features + ["SalePrice"]].copy()

# Save dataset
df.to_csv("data/house_prices.csv", index=False)

print("Dataset saved successfully!")
print("Shape:", df.shape)
print(df.head())
print(df.columns.tolist())
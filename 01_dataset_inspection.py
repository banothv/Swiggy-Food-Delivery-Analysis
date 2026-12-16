
import pandas as pd
import os

# Step 1: Load the Excel dataset
file_path = os.path.join(
    "Dataset",
    "Swiggy_Raw_Data.xlsx"
)

df = pd.read_excel(file_path)

# Step 2: Display dataset shape
print("\n--- DATASET SHAPE ---")
print(df.shape)

# Step 3: Display column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Step 4: Display first five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# Step 5: Check data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# Step 6: Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Step 7: Check duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

# Step 8: Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# Step 9: Check date range
print("\n--- DATE RANGE ---")
print("Start:", df["Order Date"].min())
print("End:", df["Order Date"].max())

print("\nDataset inspection completed!")

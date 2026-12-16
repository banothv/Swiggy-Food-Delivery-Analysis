
import pandas as pd
import os

# Step 1: Load original dataset
file_path = os.path.join(
    "Dataset",
    "Swiggy_Raw_Data.xlsx"
)

df = pd.read_excel(file_path)

print("Original dataset shape:", df.shape)

# Step 2: Check duplicate rows
duplicates = df.duplicated().sum()

print("Duplicate rows found:", duplicates)

# Step 3: Remove duplicate rows
df = df.drop_duplicates()

print("After removing duplicates:", df.shape)

# Step 4: Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Step 5: Check data types
print("\nData types:")
print(df.dtypes)

# Step 6: Validate price
print("\nPrice summary:")
print(df["Price (INR)"].describe())

# Step 7: Validate ratings
print("\nRating summary:")
print(df["Rating"].describe())

# Step 8: Check invalid values
print("\nInvalid prices:", (df["Price (INR)"] <= 0).sum())

print(
    "Invalid ratings:",
    ((df["Rating"] < 1) | (df["Rating"] > 5)).sum()
)

print(
    "Invalid rating counts:",
    (df["Rating Count"] < 0).sum()
)

# Step 9: Save cleaned dataset
output_path = os.path.join(
    "Dataset",
    "Swiggy_Cleaned_Data.xlsx"
)

df.to_excel(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Final dataset shape:", df.shape)


import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load cleaned dataset
df = pd.read_excel(
    "Dataset/Swiggy_Cleaned_Data.xlsx"
)

# Step 2: Basic information
print("\n--- DATASET INFORMATION ---")
print("Total records:", len(df))
print("Total restaurants:", df["Restaurant Name"].nunique())
print("Total cities:", df["City"].nunique())
print("Total states:", df["State"].nunique())

# Step 3: Average price and rating
print("\n--- PRICE AND RATING ANALYSIS ---")
print("Average Price:", df["Price (INR)"].mean())
print("Average Rating:", df["Rating"].mean())

# Step 4: Top 10 restaurants by record count
print("\n--- TOP 10 RESTAURANTS ---")
top_restaurants = (
    df["Restaurant Name"]
    .value_counts()
    .head(10)
)
print(top_restaurants)

# Step 5: Food category analysis
print("\n--- FOOD CATEGORY ANALYSIS ---")
category_count = df["Category"].value_counts()
print(category_count)

# Step 6: State-wise records
print("\n--- STATE-WISE ANALYSIS ---")
state_count = df["State"].value_counts().head(10)
print(state_count)

# Step 7: Monthly analysis
df["Month"] = df["Order Date"].dt.month_name()

monthly_records = (
    df.groupby("Month")
    .size()
)

print("\n--- MONTHLY RECORDS ---")
print(monthly_records)

# Step 8: Monthly average listed price
monthly_price = (
    df.groupby(df["Order Date"].dt.month)["Price (INR)"]
    .mean()
)

print("\n--- MONTHLY AVERAGE PRICE ---")
print(monthly_price)

# Step 9: Top 10 restaurants chart
top_restaurants.plot(
    kind="bar",
    figsize=(10, 5),
    title="Top 10 Restaurants by Record Count"
)

plt.xlabel("Restaurant Name")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Step 10: Food category chart
category_count.plot(
    kind="bar",
    figsize=(10, 5),
    title="Food Category Analysis"
)

plt.xlabel("Food Category")
plt.ylabel("Number of Records")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Step 11: Monthly trend chart
monthly_records.plot(
    kind="line",
    marker="o",
    figsize=(10, 5),
    title="Monthly Dataset Record Trend"
)

plt.xlabel("Month")
plt.ylabel("Number of Records")
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nEDA completed successfully!")

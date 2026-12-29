import pandas as pd

df = pd.read_excel(
    "DatasetRawindian_job_market_dataset-2025.csv.xlsx"
)

print("Total Rows and Columns:", df.shape)

print("\nTop 10 Job Titles:")
print(df["title"].value_counts().head(10))

print("\nTop 10 Locations:")
print(df["location"].value_counts().head(10))

print("\nTop 10 Companies:")
print(df["companyName"].value_counts().head(10))
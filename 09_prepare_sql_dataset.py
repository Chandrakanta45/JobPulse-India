
import pandas as pd

# Load original dataset
df = pd.read_excel(
    "DatasetRawindian_job_market_dataset-2025.csv.xlsx"
)

# Remove exact duplicate rows
df = df.drop_duplicates()

# Remove duplicate Job IDs, keeping the first record
df = df.drop_duplicates(subset=["jobId"], keep="first")

# Replace missing text values
text_columns = [
    "title", "companyName", "location",
    "tagsAndSkills", "experience", "salary"
]

for col in text_columns:
    df[col] = df[col].fillna("Unknown")

# Replace missing numeric values with NULL
numeric_columns = [
    "minimumSalary", "maximumSalary",
    "minimumExperience", "maximumExperience",
    "ReviewsCount", "AggregateRating"
]

for col in numeric_columns:
    df[col] = df[col].where(df[col].notna(), None)

# Save cleaned dataset
df.to_csv(
    "JobPulse_Cleaned.csv",
    index=False,
    encoding="utf-8"
)

print("Cleaned dataset created successfully!")
print("Final rows:", len(df))
print("Final columns:", len(df.columns))


import pandas as pd

# Step 1: Load the dataset
df = pd.read_excel(
    "DatasetRawindian_job_market_dataset-2025.csv.xlsx"
)

# Step 2: Filter Data Analyst-related jobs
analyst_jobs = df[
    df["title"].str.contains(
        "analyst",
        case=False,
        na=False
    )
].copy()

# Step 3: Total Data Analyst-related jobs
print("\nTOTAL ANALYST JOBS:")
print(len(analyst_jobs))

# Step 4: Top job titles
print("\nTOP 10 ANALYST JOB TITLES:")
print(analyst_jobs["title"].value_counts().head(10))

# Step 5: Top locations
print("\nTOP 10 ANALYST LOCATIONS:")
print(analyst_jobs["location"].value_counts().head(10))

# Step 6: Top companies
print("\nTOP 10 ANALYST COMPANIES:")
print(analyst_jobs["companyName"].value_counts().head(10))

# Step 7: Required skills
print("\nANALYST SKILLS:")
print(
    analyst_jobs["tagsAndSkills"]
    .head(10)
    .to_string(index=False)
)
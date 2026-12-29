
import pandas as pd

df = pd.read_excel("DatasetRawindian_job_market_dataset-2025.csv.xlsx")

# Select Data Analyst jobs
jobs = df[
    df["title"].str.contains("data analyst", case=False, na=False)
].copy()

print("TOTAL DATA ANALYST JOBS:", len(jobs))

print("\nMINIMUM EXPERIENCE DISTRIBUTION:")
print(jobs["minimumExperience"].value_counts(dropna=False).sort_index())

print("\nMAXIMUM EXPERIENCE DISTRIBUTION:")
print(jobs["maximumExperience"].value_counts(dropna=False).sort_index())

print("\nEXPERIENCE RANGE EXAMPLES:")
print(
    jobs[["title", "experience", "minimumExperience", "maximumExperience"]]
    .head(20)
    .to_string(index=False)
)

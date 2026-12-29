
import pandas as pd

df = pd.read_excel("DatasetRawindian_job_market_dataset-2025.csv.xlsx")

# Filter Data Analyst jobs
jobs = df[
    df["title"].str.contains("data analyst", case=False, na=False)
].copy()

# Remove rows with missing experience values
jobs = jobs.dropna(
    subset=["minimumExperience", "maximumExperience"]
)

# Fresher jobs: 0-1 years
fresher = jobs[
    (jobs["minimumExperience"] == 0) &
    (jobs["maximumExperience"] <= 1)
].copy()

# Entry-level jobs: experience range within 0-2 years
entry_level = jobs[
    (jobs["minimumExperience"] <= 2) &
    (jobs["maximumExperience"] <= 2)
].copy()

print("TOTAL DATA ANALYST JOBS:", len(jobs))

print("\nFRESHER JOBS (0-1 YEARS):", len(fresher))
print("\nENTRY-LEVEL JOBS (0-2 YEARS):", len(entry_level))

print("\nFRESHER JOB TITLES:")
print(fresher["title"].value_counts().head(10))

print("\nFRESHER JOB LOCATIONS:")
print(fresher["location"].value_counts().head(10))

# Salary analysis for entry-level jobs
salary_jobs = entry_level[
    (entry_level["currency"] == "INR") &
    (entry_level["minimumSalary"] > 0) &
    (entry_level["maximumSalary"] > 0)
].copy()

salary_jobs["averageSalary"] = (
    salary_jobs["minimumSalary"] +
    salary_jobs["maximumSalary"]
) / 2

print("\nENTRY-LEVEL JOBS WITH VALID SALARY:", len(salary_jobs))

if len(salary_jobs) > 0:
    print("\nAVERAGE ENTRY-LEVEL MIDPOINT SALARY:")
    print(round(salary_jobs["averageSalary"].mean(), 2))

    print("\nMEDIAN ENTRY-LEVEL MIDPOINT SALARY:")
    print(round(salary_jobs["averageSalary"].median(), 2))

    print("\nENTRY-LEVEL SALARY DETAILS:")
    print(salary_jobs[
        ["title", "companyName", "location",
         "salary", "minimumSalary", "maximumSalary"]
    ].to_string(index=False))

print("\nENTRY-LEVEL JOB COUNT:")
print(len(entry_level))

print("\nTOP ENTRY-LEVEL LOCATIONS:")
print(entry_level["location"].value_counts().head(10))

print("\nENTRY-LEVEL JOBS WITH SALARY:")
print(len(salary_jobs))

print("\nENTRY-LEVEL SALARY RANGES:")
print(salary_jobs[
    ["title", "location", "salary",
     "minimumSalary", "maximumSalary"]
].to_string(index=False))
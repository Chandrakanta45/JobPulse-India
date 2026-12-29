
import pandas as pd

# Load dataset
df = pd.read_excel(
    "DatasetRawindian_job_market_dataset-2025.csv.xlsx"
)

# Filter Data Analyst jobs
data_analyst_jobs = df[
    df["title"].str.contains(
        "data analyst",
        case=False,
        na=False
    )
].copy()

# Convert salary columns to numeric
data_analyst_jobs["minimumSalary"] = pd.to_numeric(
    data_analyst_jobs["minimumSalary"],
    errors="coerce"
)

data_analyst_jobs["maximumSalary"] = pd.to_numeric(
    data_analyst_jobs["maximumSalary"],
    errors="coerce"
)

# Keep jobs with disclosed salary values
salary_data = data_analyst_jobs.dropna(
    subset=["minimumSalary", "maximumSalary"]
).copy()

print("\nTOTAL DATA ANALYST JOBS:")
print(len(data_analyst_jobs))

print("\nJOBS WITH DISCLOSED SALARIES:")
print(len(salary_data))

print("\nAVERAGE MINIMUM SALARY:")
print(salary_data["minimumSalary"].mean())

print("\nAVERAGE MAXIMUM SALARY:")
print(salary_data["maximumSalary"].mean())

print("\nLOWEST MINIMUM SALARY:")
print(salary_data["minimumSalary"].min())

print("\nHIGHEST MAXIMUM SALARY:")
print(salary_data["maximumSalary"].max())

print("\nSALARY DATA SAMPLE:")
print(
    salary_data[
        ["title", "companyName", "location",
         "minimumSalary", "maximumSalary"]
    ].head(10).to_string(index=False)
)

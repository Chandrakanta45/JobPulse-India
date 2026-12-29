
import pandas as pd

df = pd.read_excel(
    "DatasetRawindian_job_market_dataset-2025.csv.xlsx"
)

# Filter Data Analyst jobs
jobs = df[
    df["title"].str.contains(
        "data analyst",
        case=False,
        na=False
    )
].copy()

# Keep only INR and disclosed salaries
salary_clean = jobs[
    (jobs["currency"] == "INR") &
    (jobs["minimumSalary"] > 0) &
    (jobs["maximumSalary"] > 0)
].copy()

# Calculate average salary range
salary_clean["averageSalary"] = (
    salary_clean["minimumSalary"] +
    salary_clean["maximumSalary"]
) / 2

print("\nCLEAN SALARY RECORDS:")
print(len(salary_clean))

print("\nAVERAGE MINIMUM SALARY:")
print(round(salary_clean["minimumSalary"].mean(), 2))

print("\nAVERAGE MAXIMUM SALARY:")
print(round(salary_clean["maximumSalary"].mean(), 2))

print("\nAVERAGE MIDPOINT SALARY:")
print(round(salary_clean["averageSalary"].mean(), 2))

print("\nSALARY SUMMARY:")
print(salary_clean["averageSalary"].describe())

print("\nTOP 10 HIGHEST SALARY JOBS:")
print(
    salary_clean.sort_values(
        "maximumSalary",
        ascending=False
    )[
        ["title", "companyName", "location",
         "salary", "minimumSalary", "maximumSalary"]
    ].head(10).to_string(index=False)
)


import pandas as pd

df = pd.read_excel(
    "DatasetRawindian_job_market_dataset-2025.csv.xlsx"
)

data_analyst_jobs = df[
    df["title"].str.contains(
        "data analyst",
        case=False,
        na=False
    )
].copy()

print("\nCURRENCY DISTRIBUTION:")
print(data_analyst_jobs["currency"].value_counts(dropna=False))

print("\nORIGINAL SALARY EXAMPLES:")
print(
    data_analyst_jobs[
        ["title", "salary", "currency",
         "minimumSalary", "maximumSalary"]
    ].head(20).to_string(index=False)
)

print("\nRECORDS WITH ZERO MINIMUM SALARY:")
print(
    data_analyst_jobs[
        data_analyst_jobs["minimumSalary"] == 0
    ][["title", "companyName", "salary",
       "minimumSalary", "maximumSalary"]].to_string(index=False)
)

print("\nRECORDS WITH MAXIMUM SALARY ABOVE 20 LAKH:")
print(
    data_analyst_jobs[
        data_analyst_jobs["maximumSalary"] > 2000000
    ][["title", "companyName", "salary",
       "minimumSalary", "maximumSalary"]].to_string(index=False)
)

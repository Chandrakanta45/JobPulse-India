
import pandas as pd
from collections import Counter
from html import unescape

# Load dataset
df = pd.read_excel(
    "DatasetRawindian_job_market_dataset-2025.csv.xlsx"
)

# Filter Data Analyst jobs specifically
data_analyst_jobs = df[
    df["title"].str.contains(
        "data analyst",
        case=False,
        na=False
    )
].copy()

# Extract and clean skills
skill_counter = Counter()

for skills in data_analyst_jobs["tagsAndSkills"].dropna():

    skills = unescape(str(skills))

    skill_list = skills.split(",")

    # Avoid counting the same skill twice in one posting
    unique_skills = {
        skill.strip().lower()
        for skill in skill_list
        if skill.strip()
    }

    skill_counter.update(unique_skills)

# Display results
print("\nTOTAL DATA ANALYST JOBS:")
print(len(data_analyst_jobs))

print("\nTOP 25 DATA ANALYST SKILLS:")

for skill, count in skill_counter.most_common(25):
    print(f"{skill}: {count}")

print("\nTOP DATA ANALYST LOCATIONS:")
print(data_analyst_jobs["location"].value_counts().head(10))

print("\nTOP DATA ANALYST COMPANIES:")
print(data_analyst_jobs["companyName"].value_counts().head(10))

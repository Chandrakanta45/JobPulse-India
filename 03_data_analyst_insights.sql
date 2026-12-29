USE jobpulse_india;

-- 1. Total Data Analyst Jobs
SELECT COUNT(*) AS data_analyst_jobs
FROM jobpulse_cleaned_full
WHERE LOWER(title) LIKE '%data analyst%';

-- 2. Top Data Analyst Skills
SELECT
    SUM(LOWER(tagsAndSkills) LIKE '%sql%') AS SQL_Jobs,
    SUM(LOWER(tagsAndSkills) LIKE '%python%') AS Python_Jobs,
    SUM(LOWER(tagsAndSkills) LIKE '%power bi%') AS PowerBI_Jobs,
    SUM(LOWER(tagsAndSkills) LIKE '%tableau%') AS Tableau_Jobs,
    SUM(LOWER(tagsAndSkills) LIKE '%excel%') AS Excel_Jobs
FROM jobpulse_cleaned_full
WHERE LOWER(title) LIKE '%data analyst%';

-- 3. Data Analyst Salary Summary (LPA)
SELECT
    ROUND(AVG(minimumSalary) / 100000, 2) AS avg_min_salary_lpa,
    ROUND(AVG(maximumSalary) / 100000, 2) AS avg_max_salary_lpa,
    COUNT(*) AS salary_records
FROM jobpulse_cleaned_full
WHERE LOWER(title) LIKE '%data analyst%'
AND currency = 'INR'
AND minimumSalary > 0
AND maximumSalary > 0;

-- 4. Fresher Data Analyst Jobs
SELECT COUNT(*) AS fresher_jobs
FROM jobpulse_cleaned_full
WHERE LOWER(title) LIKE '%data analyst%'
AND minimumExperience = 0
AND maximumExperience <= 1;
USE jobpulse_india;

-- 1. Total Job Postings
SELECT COUNT(*) AS total_jobs
FROM jobpulse_cleaned_full;

-- 2. Top 10 Job Locations
SELECT
    location,
    COUNT(*) AS total_jobs
FROM jobpulse_cleaned_full
WHERE location IS NOT NULL
GROUP BY location
ORDER BY total_jobs DESC
LIMIT 10;

-- 3. Top 10 Hiring Companies
SELECT
    companyName,
    COUNT(*) AS total_jobs
FROM jobpulse_cleaned_full
WHERE companyName IS NOT NULL
GROUP BY companyName
ORDER BY total_jobs DESC
LIMIT 10;

-- 4. Top 10 Job Titles
SELECT
    title,
    COUNT(*) AS total_jobs
FROM jobpulse_cleaned_full
WHERE title IS NOT NULL
GROUP BY title
ORDER BY total_jobs DESC
LIMIT 10;
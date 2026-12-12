
-- CREATE DATABASE banking_risk_analytics;
-- USE banking_risk_analytics;
-- show databases

-- CREATE TABLE credit_risk (
--     person_age INT,
--     person_income DECIMAL(15,2),
--     person_home_ownership VARCHAR(30),
--     person_emp_length DECIMAL(5,2),
--     loan_intent VARCHAR(50),
--     loan_grade VARCHAR(5),
--     loan_amnt DECIMAL(15,2),
--     loan_int_rate DECIMAL(6,2),
--     loan_status TINYINT,
--     loan_percent_income DECIMAL(6,3),
--     cb_person_default_on_file VARCHAR(5),
--     cb_person_cred_hist_length INT
-- );
-- USE banking_risk_analytics;

-- SELECT COUNT(*) AS total_records
-- FROM credit_risk;

-- SELECT *
-- FROM credit_risk
-- LIMIT 10;

-- SHOW GLOBAL VARIABLES LIKE 'local_infile';
-- SET GLOBAL local_infile = 1;
-- USE banking_risk_analytics;

-- TRUNCATE TABLE credit_risk;
-- USE banking_risk_analytics;

-- Total records
-- SELECT COUNT(*) AS total_records
-- FROM credit_risk;

-- Preview records
-- SELECT *
-- FROM credit_risk
-- LIMIT 10;

-- Check loan status distribution
-- SELECT
--     loan_status,
--     COUNT(*) AS total_loans
-- FROM credit_risk
-- GROUP BY loan_status;


-- How many loan applications do we have, how many are defaults, and what is the overall default rate?
-- select count(*),
-- sum(loan_status=0) as non_defaults,
-- sum(loan_status=1) as defaults,
-- round(avg(loan_status)*100,2) as defauly_rate
--  from credit_risk

-- Which loan grade has the highest default rate?
-- select loan_grade,count(*) as total,round(avg(loan_status)*100,2) as default_rate
--  from credit_risk
--  group by loan_grade
--  order by default_rate desc

-- Which loan purpose has the highest default rate?
-- select loan_intent,count(*) as total,
-- SUM(loan_status = 1) AS defaults,
-- round(avg(loan_status)*100,2) as default_rate
-- from credit_risk
-- group by loan_intent
-- order by default_rate desc

-- Default rate by income group
-- SELECT
--     CASE
--         WHEN person_income < 25000 THEN 'Below 25K'
--         WHEN person_income < 50000 THEN '25K-50K'
--         WHEN person_income < 75000 THEN '50K-75K'
--         WHEN person_income < 100000 THEN '75K-100K'
--         ELSE 'Above 100K'
--     END AS income_group,

--     COUNT(*) AS total_loans,
--     SUM(loan_status = 1) AS defaults,
--     ROUND(AVG(loan_status) * 100, 2) AS default_rate

-- FROM credit_risk

-- GROUP BY income_group
-- ORDER BY default_rate DESC;
-- Default rate by home ownership
-- SELECT
--     person_home_ownership,
--     COUNT(*) AS total_loans,
--     SUM(loan_status = 1) AS defaults,
--     ROUND(AVG(loan_status) * 100, 2) AS default_rate
-- FROM credit_risk
-- GROUP BY person_home_ownership
-- ORDER BY default_rate DESC;

-- Find loan grades with an above-average default rate
-- SELECT
--     loan_grade,
--     COUNT(*) AS total_loans,
--     SUM(loan_status = 1) AS defaults,
--     ROUND(AVG(loan_status) * 100, 2) AS default_rate
-- FROM credit_risk
-- GROUP BY loan_grade
-- HAVING AVG(loan_status) > (
--     SELECT AVG(loan_status)
--     FROM credit_risk
-- )
-- ORDER BY default_rate DESC;

-- Find high-risk loan applications
-- SELECT
--     COUNT(*) AS high_risk_defaults,
--     ROUND(AVG(loan_percent_income), 3) AS avg_loan_income_ratio
-- FROM credit_risk
-- WHERE loan_percent_income > 0.30
-- AND loan_status = 1;

-- Rank loan grades by default rate using a CTE
-- WITH grade_analysis AS (
--     SELECT
--         loan_grade,
--         COUNT(*) AS total_loans,
--         SUM(loan_status = 1) AS defaults,
--         AVG(loan_status) * 100 AS default_rate
--     FROM credit_risk
--     GROUP BY loan_grade
-- )

-- SELECT
--     loan_grade,
--     total_loans,
--     defaults,
--     ROUND(default_rate, 2) AS default_rate,
--     RANK() OVER (
--         ORDER BY default_rate DESC
--     ) AS risk_rank
-- FROM grade_analysis;


-- Compare default rates by home ownership using a CTE
-- WITH home_analysis AS (
--     SELECT
--         person_home_ownership,
--         COUNT(*) AS total_loans,
--         SUM(loan_status = 1) AS defaults,
--         AVG(loan_status) * 100 AS default_rate
--     FROM credit_risk
--     GROUP BY person_home_ownership
-- )

-- SELECT
--     person_home_ownership,
--     total_loans,
--     defaults,
--     ROUND(default_rate, 2) AS default_rate,
--     ROUND(
--         default_rate - (SELECT AVG(loan_status) * 100
--                         FROM credit_risk),
--         2
--     ) AS difference_from_overall
-- FROM home_analysis
-- ORDER BY default_rate DESC;

-- CREATE TABLE loan_grade_reference (
--     loan_grade VARCHAR(5),
--     risk_category VARCHAR(30)
-- );

-- INSERT INTO loan_grade_reference VALUES
-- ('A', 'Low Risk'),
-- ('B', 'Low Risk'),
-- ('C', 'Moderate Risk'),
-- ('D', 'High Risk'),
-- ('E', 'High Risk'),
-- ('F', 'Very High Risk'),
-- ('G', 'Very High Risk');

-- SELECT
--     r.risk_category,
--     COUNT(*) AS total_loans,
--     SUM(c.loan_status = 1) AS defaults,
--     ROUND(AVG(c.loan_status) * 100, 2) AS default_rate
-- FROM credit_risk c
-- INNER JOIN loan_grade_reference r
--     ON c.loan_grade = r.loan_grade
-- GROUP BY r.risk_category
-- ORDER BY default_rate DESC;

SELECT
    c.loan_grade,
    COUNT(*) AS total_loans
FROM credit_risk c
LEFT JOIN loan_grade_reference r
    ON c.loan_grade = r.loan_grade
WHERE r.loan_grade IS NULL
GROUP BY c.loan_grade;
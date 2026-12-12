# 🏦 Banking & Financial Risk Analytics

## 📌 Project Overview

This project focuses on analyzing loan application data to understand credit risk and identify patterns associated with loan defaults.

The objective is to analyze customer and loan characteristics, identify higher-risk segments, and generate meaningful business insights that can support better credit risk monitoring and portfolio analysis.

This is an end-to-end Data Analytics project developed using **Python, MySQL, Microsoft Excel, and Power BI**.

## 🎯 Project Objectives

- Analyze loan application and default patterns.
- Identify loan grades associated with higher default rates.
- Understand the relationship between customer income and loan defaults.
- Analyze default rates across loan purposes and home ownership categories.
- Examine loan-to-income ratios and credit history characteristics.
- Build interactive dashboards to communicate findings.
- Generate actionable insights for credit risk monitoring.

## 🛠️ Technologies & Tools Used

| Technology | Purpose |
|---|---|
| Python | Data cleaning and exploratory data analysis |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| MySQL | SQL queries and business analysis |
| Microsoft Excel | PivotTables, PivotCharts, KPIs and slicers |
| Power BI | Interactive dashboards and visualizations |
| DAX | Measures and calculated columns |
| VS Code | Python development |
| Git & GitHub | Version control and project presentation |

## 📂 Dataset Information

**Dataset:** Credit Risk Dataset

**Source:** Kaggle – Lao Tse  
https://www.kaggle.com/datasets/laotse/credit-risk-dataset

**License:** CC0 – Public Domain

**Original Dataset Size:**
- Total Records: 32,581
- Total Columns: 12

### Dataset Features

| Column | Description |
|---|---|
| person_age | Age of the applicant |
| person_income | Annual income of the applicant |
| person_home_ownership | Home ownership status |
| person_emp_length | Employment length in years |
| loan_intent | Purpose of the loan |
| loan_grade | Assigned loan grade |
| loan_amnt | Requested loan amount |
| loan_int_rate | Loan interest rate |
| loan_status | Loan default status (1 = Default, 0 = Non-Default) |
| loan_percent_income | Loan amount as a proportion of income |
| cb_person_default_on_file | Previous default history |
| cb_person_cred_hist_length | Length of credit history |

## 🔄 Project Workflow

### 1. Data Cleaning Using Python

Performed data cleaning and preprocessing using Pandas.

Tasks completed:
- Identified and removed duplicate records.
- Handled missing values in employment length.
- Imputed missing interest rates using loan-grade-based median values, with an overall median fallback.
- Removed invalid age records.
- Removed records with impossible employment lengths.
- Validated the cleaned dataset.
- Exported the cleaned data into CSV format.

**Final Dataset Validation:**
- Original Records: 32,581
- Final Records: 32,409
- Missing Values: 0
- Duplicate Records: 0
- Invalid Age Records: 0
- Invalid Employment Length Records: 0

### 2. Exploratory Data Analysis Using Python

Performed exploratory data analysis to understand loan default patterns.

Analysis performed:
1. Overall Loan Status Distribution
2. Default Rate by Loan Grade
3. Default Rate by Loan Purpose
4. Default Rate by Income Group
5. Default Rate by Loan Amount
6. Default Rate by Loan-to-Income Ratio
7. Default Rate by Home Ownership
8. Default Rate by Interest Rate
9. Default Rate by Previous Default History
10. Default Rate by Credit History Length
11. Default Rate by Age Group

### 3. SQL Analysis Using MySQL

Imported the cleaned dataset into MySQL and performed business-oriented SQL analysis.

SQL concepts used:
- SELECT, WHERE and ORDER BY
- GROUP BY and aggregate functions
- CASE statements
- Subqueries
- Common Table Expressions (CTEs)
- INNER JOIN and LEFT JOIN
- Window functions
- RANK()
- Default rate calculations

Business analysis included:
- Overall loan portfolio summary.
- Default rate by loan grade.
- Default rate by loan purpose.
- Default rate by income group.
- Default rate by home ownership.
- Identification of loan grades with above-average default rates.
- Risk category analysis using a reference table.

### 4. Excel Dashboard

Created an interactive Excel dashboard using the cleaned dataset.

Features:
- Total Applications KPI
- Total Defaults KPI
- Default Rate KPI
- PivotTables
- PivotCharts
- Loan Status Distribution
- Default Rate by Loan Grade
- Default Rate by Loan Purpose
- Default Rate by Loan-to-Income Ratio
- Default Rate by Home Ownership
- Interactive slicers for filtering the data

### 5. Power BI Dashboard

Developed a two-page interactive Power BI dashboard using DAX measures and calculated columns.

**Page 1: Portfolio Overview**

Key KPIs:
- Total Applications
- Total Defaults
- Non-Defaults
- Default Rate

Visualizations:
- Loan Status Distribution
- Default Rate by Loan Grade
- Default Rate by Loan Purpose
- Default Rate by Home Ownership

**Page 2: Customer Risk Analysis**

Visualizations:
- Default Rate by Income Group
- Default Rate by Age Group
- Default Rate by Previous Default History
- Default Rate by Credit History Group

Interactive Features:
- Loan Grade slicer
- Loan Purpose slicer
- Home Ownership slicer
- DAX measures for calculating default rates
- Calculated columns for customer segmentation

## 📊 Key Business Insights

The analysis of 32,409 loan applications revealed the following patterns:

### 1. Overall Loan Default Rate
- Total Applications: 32,409
- Total Defaults: 7,088
- Non-Defaults: 25,321
- Overall Default Rate: 21.87%

### 2. Loan Grade vs Default Rate

| Loan Grade | Default Rate |
|---|---:|
| A | 9.96% |
| B | 16.32% |
| C | 20.76% |
| D | 59.05% |
| E | 64.49% |
| F | 70.54% |
| G | 98.44% |

**Insight:** Higher loan grades in this dataset are associated with substantially higher observed default rates. Grade G has a very small sample size, so its rate should be interpreted cautiously.

### 3. Income Group vs Default Rate

| Income Group | Default Rate |
|---|---:|
| Below 25K | 52.37% |
| 25K–50K | 27.73% |
| 50K–75K | 17.63% |
| 75K–100K | 11.04% |
| Above 100K | 9.55% |

**Insight:** Applicants in lower income groups show higher observed default rates compared with higher income groups.

### 4. Loan Purpose vs Default Rate

| Loan Purpose | Default Rate |
|---|---:|
| Debt Consolidation | 28.68% |
| Medical | 26.76% |
| Home Improvement | 26.15% |
| Personal | 19.89% |
| Education | 17.26% |
| Venture | 14.86% |

**Insight:** Debt consolidation loans have the highest observed default rate among the listed loan purposes.

### 5. Loan-to-Income Ratio vs Default Rate

| Loan-to-Income Ratio | Default Rate |
|---|---:|
| Below 10% | 11.77% |
| 10%–20% | 15.13% |
| 20%–30% | 22.02% |
| 30%–40% | 68.89% |
| Above 40% | 74.15% |

**Insight:** Higher loan-to-income ratios are associated with higher observed default rates, particularly for applicants whose ratios exceed 30%.

### 6. Home Ownership vs Default Rate

| Home Ownership | Default Rate |
|---|---:|
| RENT | 31.61% |
| OTHER | 31.13% |
| MORTGAGE | 12.62% |
| OWN | 7.49% |

**Insight:** Applicants with RENT status have a higher observed default rate than those with MORTGAGE or OWN status. The OTHER category has a small sample size.

## 💡 Business Recommendations

Based on the observed patterns:

- Monitor higher loan-grade segments more closely.
- Pay attention to applicants with high loan-to-income ratios.
- Consider income and affordability indicators during credit risk assessment.
- Monitor loan-purpose segments with relatively high default rates.
- Evaluate previous default history alongside other relevant applicant characteristics.
- Use customer segmentation and portfolio dashboards for ongoing risk monitoring.

These are analytical observations and recommendations, not proof of causation or a production-ready lending policy.

## 📁 Project Structure

```text
Banking-Financial-Risk-Analytics/
│
├── data/
│   ├── raw/
│   ├── cleaned/
│   └── excel/
│
├── python/
│   ├── inspect_data.py
│   ├── data_cleaning.py
│   ├── eda_analysis.py
│   └── import_to_mysql.py
│
├── notebooks/
│
├── sql/
│   └── analysis_queries.sql
│
├── powerbi/
│   └── Banking_Financial_Risk_Analytics.pbix
│
├── reports/
│
├── screenshots/
│
└── README.md
```

## ⚠️ Limitations

- This project analyzes historical loan application data.
- Observed relationships do not establish causation.
- The loan amount represents the requested amount, not actual financial loss.
- The analysis does not calculate actual repayments, recoveries, or outstanding balances.
- Some categories have relatively small sample sizes.
- Missing values were handled through statistical imputation, which may affect analysis.
- The project is intended for educational and portfolio purposes, not automated lending decisions.

## 🚀 Conclusion

This project demonstrates an end-to-end data analytics workflow, starting from raw data cleaning and exploratory analysis to SQL-based business analysis and interactive dashboard development.

By combining Python, MySQL, Excel, and Power BI, the project identifies patterns in loan defaults and presents findings in a business-friendly format.

It helped strengthen practical skills in data cleaning, data analysis, SQL querying, data visualization, dashboard development, and business insight generation.

## 👨‍💻 Author

**Praneeth Teja**

B.Tech – Computer Science and Engineering

Areas of Interest:
- Data Analytics
- Business Intelligence
- Python
- SQL
- Power BI

---

**Dataset Attribution:** Credit Risk Dataset – Lao Tse, Kaggle. Licensed under CC0 – Public Domain.

Dataset Link: https://www.kaggle.com/datasets/laotse/credit-risk-dataset
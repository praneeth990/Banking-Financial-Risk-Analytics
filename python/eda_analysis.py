
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned/credit_risk_cleaned.csv")

# Count default and non-default loans
loan_counts = df["loan_status"].value_counts()

print("Loan Status Distribution:")
print(loan_counts)

# Calculate percentages
loan_percentage = df["loan_status"].value_counts(normalize=True) * 100

print("\nLoan Status Percentage:")
print(loan_percentage.round(2))

# Calculate overall default rate
default_rate = df["loan_status"].mean() * 100

print("\nOverall Default Rate:", round(default_rate, 2), "%")


# Default rate by loan grade

grade_analysis = df.groupby("loan_grade").agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

# Calculate default percentage
grade_analysis["default_rate"] = (
    grade_analysis["defaults"] /
    grade_analysis["total_loans"]
) * 100

# Display results
grade_analysis = grade_analysis.sort_values(
    by="default_rate",
    ascending=False
)

print("\nDefault Rate by Loan Grade:")
print(grade_analysis.round(2))


# Default rate by loan purpose

purpose_analysis = df.groupby("loan_intent").agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

purpose_analysis["default_rate"] = (
    purpose_analysis["defaults"] /
    purpose_analysis["total_loans"]
) * 100

purpose_analysis = purpose_analysis.sort_values(
    by="default_rate",
    ascending=False
)

print("\nDefault Rate by Loan Purpose:")
print(purpose_analysis.round(2))


# Income group analysis

df["income_group"] = pd.cut(
    df["person_income"],
    bins=[0, 25000, 50000, 75000, 100000, float("inf")],
    labels=[
        "Below 25K",
        "25K-50K",
        "50K-75K",
        "75K-100K",
        "Above 100K"
    ]
)

income_analysis = df.groupby(
    "income_group",
    observed=True
).agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

income_analysis["default_rate"] = (
    income_analysis["defaults"] /
    income_analysis["total_loans"]
) * 100

print("\nDefault Rate by Income Group:")
print(income_analysis.round(2))

# Loan amount group analysis

df["loan_amount_group"] = pd.cut(
    df["loan_amnt"],
    bins=[0, 5000, 10000, 15000, 20000, float("inf")],
    labels=[
        "Below 5K",
        "5K-10K",
        "10K-15K",
        "15K-20K",
        "Above 20K"
    ]
)

loan_amount_analysis = df.groupby(
    "loan_amount_group",
    observed=True
).agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

loan_amount_analysis["default_rate"] = (
    loan_amount_analysis["defaults"] /
    loan_amount_analysis["total_loans"]
) * 100

print("\nDefault Rate by Loan Amount Group:")
print(loan_amount_analysis.round(2))

# Loan-to-income ratio analysis

df["loan_income_group"] = pd.cut(
    df["loan_percent_income"],
    bins=[0, 0.1, 0.2, 0.3, 0.4, float("inf")],
    labels=[
        "Below 10%",
        "10%-20%",
        "20%-30%",
        "30%-40%",
        "Above 40%"
    ]
)

ratio_analysis = df.groupby(
    "loan_income_group",
    observed=True
).agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

ratio_analysis["default_rate"] = (
    ratio_analysis["defaults"] /
    ratio_analysis["total_loans"]
) * 100

print("\nDefault Rate by Loan-to-Income Group:")
print(ratio_analysis.round(2))


# Home ownership vs default rate

home_analysis = df.groupby("person_home_ownership").agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

home_analysis["default_rate"] = (
    home_analysis["defaults"] /
    home_analysis["total_loans"]
) * 100

home_analysis = home_analysis.sort_values(
    by="default_rate",
    ascending=False
)

print("\nDefault Rate by Home Ownership:")
print(home_analysis.round(2))


# ==========================================
# ANALYSIS 8: Interest Rate vs Default Rate
# ==========================================

df["interest_rate_group"] = pd.cut(
    df["loan_int_rate"],
    bins=[0, 5, 10, 15, 20, float("inf")],
    labels=[
        "Below 5%",
        "5%-10%",
        "10%-15%",
        "15%-20%",
        "Above 20%"
    ]
)

interest_analysis = df.groupby(
    "interest_rate_group",
    observed=True
).agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

interest_analysis["default_rate"] = (
    interest_analysis["defaults"] /
    interest_analysis["total_loans"]
) * 100

print("\nDefault Rate by Interest Rate:")
print(interest_analysis.round(2))


# ==========================================
# ANALYSIS 9: Previous Default History vs Default Rate
# ==========================================

previous_default_analysis = df.groupby(
    "cb_person_default_on_file"
).agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

previous_default_analysis["default_rate"] = (
    previous_default_analysis["defaults"] /
    previous_default_analysis["total_loans"]
) * 100

print("\nDefault Rate by Previous Default History:")
print(previous_default_analysis.round(2))


# ==========================================
# ANALYSIS 10: Credit History Length vs Default Rate
# ==========================================

df["credit_history_group"] = pd.cut(
    df["cb_person_cred_hist_length"],
    bins=[0, 2, 5, 10, 15, float("inf")],
    labels=[
        "Below 2 Years",
        "2-5 Years",
        "5-10 Years",
        "10-15 Years",
        "Above 15 Years"
    ]
)

credit_history_analysis = df.groupby(
    "credit_history_group",
    observed=True
).agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

credit_history_analysis["default_rate"] = (
    credit_history_analysis["defaults"] /
    credit_history_analysis["total_loans"]
) * 100

print("\nDefault Rate by Credit History Length:")
print(credit_history_analysis.round(2))


# ==========================================
# ANALYSIS 11: Age Group vs Default Rate
# ==========================================

df["age_group"] = pd.cut(
    df["person_age"],
    bins=[0, 25, 35, 45, 55, 100],
    labels=[
        "Below 25",
        "25-35",
        "35-45",
        "45-55",
        "Above 55"
    ]
)

age_analysis = df.groupby(
    "age_group",
    observed=True
).agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

age_analysis["default_rate"] = (
    age_analysis["defaults"] /
    age_analysis["total_loans"]
) * 100

print("\nDefault Rate by Age Group:")
print(age_analysis.round(2))

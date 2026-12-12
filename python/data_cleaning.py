
import pandas as pd

# 1. Load original dataset
df = pd.read_csv("data/raw/credit_risk_dataset.csv")

print("Original records:", len(df))

# 2. Remove duplicate records
df = df.drop_duplicates()

print("Records after duplicate removal:", len(df))

# 3. Remove unrealistic ages
df = df[df["person_age"] <= 100]

print("Records after age validation:", len(df))

# 4. Remove impossible employment lengths
# Preserve missing values temporarily
df = df[
    df["person_emp_length"].isna() |
    (df["person_emp_length"] <= df["person_age"])
]

print("Records after employment validation:", len(df))

# 5. Handle missing employment length using median
emp_median = df["person_emp_length"].median()

df["person_emp_length"] = df["person_emp_length"].fillna(emp_median)

# 6. Handle missing interest rates using loan-grade median
grade_median = df.groupby("loan_grade")["loan_int_rate"].transform("median")

df["loan_int_rate"] = df["loan_int_rate"].fillna(grade_median)

# Fallback in case any missing values remain
df["loan_int_rate"] = df["loan_int_rate"].fillna(
    df["loan_int_rate"].median()
)

# 7. Final validation
print("\n========== FINAL VALIDATION ==========")

print("Total records:", len(df))
print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("Age above 100:", (df["person_age"] > 100).sum())

print(
    "Employment greater than age:",
    (df["person_emp_length"] > df["person_age"]).sum()
)

# 8. Save cleaned dataset
df.to_csv(
    "data/cleaned/credit_risk_cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

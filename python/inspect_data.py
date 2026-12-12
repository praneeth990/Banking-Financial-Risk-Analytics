import pandas as pd

df = pd.read_csv("data/raw/credit_risk_dataset.csv")
print("first five rows")
print(df.head())
print("total duplicste rows")
print(df.duplicated().sum())
print("shape")
print(df.shape)
print("no of columns")
print(df.columns)
print("null values")
print(df.isnull().sum())
print(df.info())
print(df.describe())

print("missing value percentage \n")
missing_percent=(df.isnull().sum()/len(df))*100
print(missing_percent)
# 2. Check unique values in categorical columns
print("\nUnique values in categorical columns:")

categorical_columns = df.select_dtypes(include="object").columns

for col in categorical_columns:
    print(f"\n{col}:")
    print(df[col].value_counts())

# 3. Check numerical column statistics
print("\nNumerical column statistics:")
print(df.describe())

# 4. Check loan status distribution
print("\nLoan Status Distribution:")
print(df["loan_status"].value_counts())

# 5. Check loan grade distribution
print("\nLoan Grade Distribution:")
print(df["loan_grade"].value_counts())


# Default rate by loan grade

grade_analysis = df.groupby("loan_grade").agg(
    total_loans=("loan_status", "count"),
    defaults=("loan_status", "sum")
)

grade_analysis["default_rate"] = (
    grade_analysis["defaults"] / grade_analysis["total_loans"]
) * 100

print("\nDefault Rate by Loan Grade:")
print(grade_analysis.round(2))


# Check missing values in each column

missing_values = df.isnull().sum()

print("\nMissing Values:")
print(missing_values)

# Calculate missing value percentage

missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Value Percentage:")
print(missing_percentage.round(2))


# Count duplicate rows

duplicate_count = df.duplicated().sum()

print("\nTotal Duplicate Records:", duplicate_count)

# Display duplicate records

duplicates = df[df.duplicated()]

print("\nDuplicate Records:")
print(duplicates.head())


# Check unusual or invalid values

print("\nMinimum and Maximum Values:")

print("Minimum Age:", df["person_age"].min())
print("Maximum Age:", df["person_age"].max())

print("Minimum Income:", df["person_income"].min())
print("Minimum Loan Amount:", df["loan_amnt"].min())

print("Minimum Employment Length:", df["person_emp_length"].min())
print("Maximum Employment Length:", df["person_emp_length"].max())

duplicate_count = df.duplicated().sum()
print("Duplicates:", duplicate_count)

df=df.drop_duplicates()

duplicate_count = df.duplicated().sum()
print("Duplicates:", duplicate_count)


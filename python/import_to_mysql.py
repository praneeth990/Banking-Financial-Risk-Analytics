
import pandas as pd
import mysql.connector

# 1. Read the cleaned CSV
df = pd.read_csv(
    "data/cleaned/credit_risk_cleaned.csv"
)

# Convert missing values to Python None
df = df.astype(object).where(pd.notna(df), None)

# 2. Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Praneeth@123",
    database="banking_risk_analytics"
)

cursor = connection.cursor()

# 3. Clear any previous partial import
cursor.execute("TRUNCATE TABLE credit_risk")

# 4. Prepare INSERT query
query = """
INSERT INTO credit_risk (
    person_age,
    person_income,
    person_home_ownership,
    person_emp_length,
    loan_intent,
    loan_grade,
    loan_amnt,
    loan_int_rate,
    loan_status,
    loan_percent_income,
    cb_person_default_on_file,
    cb_person_cred_hist_length
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# 5. Convert DataFrame rows into tuples
records = list(df.itertuples(index=False, name=None))

# 6. Insert records in batches
batch_size = 1000

for i in range(0, len(records), batch_size):
    batch = records[i:i + batch_size]
    cursor.executemany(query, batch)
    connection.commit()

    print(f"Imported {min(i + batch_size, len(records))} / {len(records)} records")

# 7. Verify imported records
cursor.execute("SELECT COUNT(*) FROM credit_risk")
result = cursor.fetchone()

print("\nTotal records imported:", result[0])

cursor.close()
connection.close()

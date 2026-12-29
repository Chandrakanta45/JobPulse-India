
import pandas as pd
import mysql.connector
from getpass import getpass

# Read cleaned CSV
df = pd.read_csv("JobPulse_Cleaned.csv", encoding="utf-8")

print("CSV rows:", len(df))
print("CSV columns:", len(df.columns))

# Connect to MySQL
conn = mysql.connector.connect(
    host="127.0.0.1",
    port=3309,
    user="root",
    password=getpass("Enter MySQL password: "),
    database="jobpulse_india"
)

cursor = conn.cursor()

# Create a fresh table using the existing table structure
cursor.execute("""
CREATE TABLE IF NOT EXISTS jobpulse_cleaned_full
LIKE jobpulse_cleaned
""")

# Make sure the destination table is empty
cursor.execute("SELECT COUNT(*) FROM jobpulse_cleaned_full")
existing_rows = cursor.fetchone()[0]

if existing_rows > 0:
    raise Exception("Destination table is not empty. Stopping import.")

# Check that CSV and MySQL columns match
cursor.execute("SHOW COLUMNS FROM jobpulse_cleaned_full")
mysql_columns = [row[0] for row in cursor.fetchall()]

if list(df.columns) != mysql_columns:
    raise Exception(
        f"Column mismatch!\nCSV: {list(df.columns)}\nMySQL: {mysql_columns}"
    )

# Convert missing values to SQL NULL
def clean_value(value):
    if pd.isna(value):
        return None
    if hasattr(value, "item"):
        return value.item()
    return value

records = [
    tuple(clean_value(value) for value in row)
    for row in df.itertuples(index=False, name=None)
]

columns = ", ".join(f"`{col}`" for col in df.columns)
placeholders = ", ".join(["%s"] * len(df.columns))

query = f"""
INSERT INTO jobpulse_cleaned_full ({columns})
VALUES ({placeholders})
"""

# Insert in batches
batch_size = 500

for start in range(0, len(records), batch_size):
    batch = records[start:start + batch_size]
    cursor.executemany(query, batch)
    conn.commit()
    print(f"Inserted {min(start + batch_size, len(records))} / {len(records)}")

# Verify final count
cursor.execute("SELECT COUNT(*) FROM jobpulse_cleaned_full")
print("Final MySQL rows:", cursor.fetchone()[0])

cursor.close()
conn.close()

print("Import process completed!")

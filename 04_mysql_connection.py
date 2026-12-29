import mysql.connector

conn = mysql.connector.connect(
    host="127.0.0.1",
    port=3309,
    user="root",
    password="Chandra@45",
    database="jobpulse_india"
)

print("Connected Successfully!")
conn.close()
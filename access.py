import pyodbc
import os
import mysql.connector

# === Access Database Setup ===
db_file = r'C:\Users\admin\Desktop\WORKING 5-8-25\senior_db.accdb'

if not os.path.exists(db_file):
    print("Access DB file not found. Check the path:", db_file)
    exit()
else:
    print("Access DB found. Proceeding...")

# Connect to Access
access_conn = pyodbc.connect(
    r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
    rf'DBQ={db_file};'
)
access_cursor = access_conn.cursor()

# === MySQL Database Setup ===
mysql_conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="db_senior"
)
mysql_cursor = mysql_conn.cursor(dictionary=True)

# === Fetch Data from MySQL ===
mysql_cursor.execute("""
    SELECT brgy_id, first_name, middle_name, last_name, address, age, gender, birthday, status
    FROM senior_citizens_new
    WHERE hidden = FALSE
""")

rows = mysql_cursor.fetchall()
print(f"Fetched {len(rows)} senior(s) from MySQL.")

# === Insert into Access Table1 ===
for row in rows:
    full_name = f"{row['first_name']} {row['middle_name']} {row['last_name']}".strip()
    birthday = row['birthday'].strftime('%m/%d/%Y') if row['birthday'] else None

    try:
        access_cursor.execute("""
            INSERT INTO Table1 (
                [Senior ID Number], [Full Name], [Address], [Age], [Gender], [Date of Birth], [Status]
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            row['brgy_id'],
            full_name,
            f"{row['address']}, Boac, Marinduque",
            row['age'],
            row['gender'],
            birthday,
            row['status']
        ))
    except Exception as e:
        print(f"Error inserting {row['brgy_id']}: {e}")

access_conn.commit()
print("Data pushed from MySQL to Access successfully.")

# === Clean Up ===
mysql_cursor.close()
mysql_conn.close()
access_cursor.close()
access_conn.close()
print("Connections closed.")

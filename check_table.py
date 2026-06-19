import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="K@rthik123",
    database="hospital_db"
)
cursor=conn.cursor()
cursor.execute("DESCRIBE doctors")
for row in cursor.fetchall():
    print(row)
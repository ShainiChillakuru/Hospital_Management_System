import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="K@rthik123",
    database="hospital_db"
)
cursor=conn.cursor()
cursor.execute("""
               SELECT * FROM appointments""")
records=cursor.fetchall()
for row in records:
    print(row)
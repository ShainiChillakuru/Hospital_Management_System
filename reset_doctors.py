import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="K@rthik123",
    database="hospital_db"
)
cursor=conn.cursor()
cursor.execute("DROP TABLE doctors")
conn.commit()
print("Doctors table deleted")
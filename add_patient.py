import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="K@rthik123",
    database="hospital_db"
)
cursor=conn.cursor()
patient_name=input("Enter Patient name:")
age=int(input("Enter age:"))
gender=input("Enter gender:")
phone=input("Enter phone number:")
query="""
INSERT INTO patients
(patient_name,age,gender,phone)
VALUES(%s,%s,%s,%s)"""
values=(patient_name,age,gender,phone)
cursor.execute(query,values)
conn.commit()
print("patient added successfully")

import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="K@rthik123",
    database="hospital_db"
)
cursor=conn.cursor()
doctor_name=input("Enter Doctor Name:")
specialization=input("Enter Specialization:")
phone=input("Enter Phone Number:")
query="""
INSERT INTO doctors
(doctor_name,specialization,phone)
VALUES(%s,%s,%s)"""
values=(doctor_name,specialization,phone)
cursor.execute(query,values)
conn.commit()
print("Doctors Added Successfully")


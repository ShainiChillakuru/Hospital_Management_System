import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="K@rthik123",
    database="hospital_db"
)
cursor=conn.cursor()
patient_id=input("Enter patient ID:")
doctor_id=input("Enter doctor ID:")
appointment_date=input("Enter date (YYYY-MM-DD):")
query="""
INSERT INTO appointments
(patient_id,doctor_id,appointment_date)
VALUES(%s,%s,%s)"""
values=(patient_id,doctor_id,appointment_date)
cursor.execute(query,values)
conn.commit()
print("Appointment Booked Successfully")

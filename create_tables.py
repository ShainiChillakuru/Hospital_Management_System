import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="K@rthik123",
    database="hospital_db"
)
cursor=conn.cursor()
#Doctors table
cursor.execute("""
               CREATE TABLE IF NOT EXISTS doctors(
                   doctor_id INT AUTO_INCREMENT PRIMARY KEY,
                   doctor_name VARCHAR(100),
                   specialization VARCHAR(100),
                   phone VARCHAR(15)
               )""")
#patients table
cursor.execute("""
               CREATE TABLE IF NOT EXISTS patients(
                   patient_id INT AUTO_INCREMENT PRIMARY KEY,
                   patient_name VARCHAR(100),
                   age INT,
                   gender VARCHAR(10),
                   phone VARCHAR(15)
               )""")
#Appointment table
cursor.execute("""
               CREATE TABLE IF NOT EXISTS appointments(
                   appointment_id INT AUTO_INCREMENT PRIMARY KEY,
                   patient_id INT,
                   doctor_id INT,
                   appointment_date DATE
               )""")
print("All tables created successfully")
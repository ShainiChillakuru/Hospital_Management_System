import os
while True:
    print("\n==== HOSPITAL MANAGEMENT SYSTEM====")
    print("1. Add Doctor")
    print("2. View Doctors")
    print("3. Add Patients")
    print("4. View Patients")
    print("5. Book Appointment")
    print("6. View Appointments")
    print("7. Exit")
    choice=int(input("Enter Choice:"))
    if choice ==1:
        os.system("python add_doctors.py")
    elif choice==2:
        os.system("python view_doctors.py")
    elif choice==3:
        os.system("python add_patient.py")
    elif choice ==4:
        os.system("python view_patients.py")
    elif choice ==5:
        os.system("python book_appointment.py")
    elif choice ==6:
        os.system("python view_appointments.py")
    elif choice==7:
        print("Thank You")
        break
    else:
        print("Invalid Code")
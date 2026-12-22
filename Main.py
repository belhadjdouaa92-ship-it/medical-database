import sqlite3
import os
from auth import login

DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "medical_db.sqlite")

def check_permission(role, privilege):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM permissions WHERE role = ? AND privilege = ?", (role, privilege))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def log_operation(username, action, status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO audit_log (username, action, status) VALUES (?, ?, ?)", (username, action, status))
    conn.commit()
    conn.close()

def read_patients(username, role):
    if not check_permission(role, "READ"):
        print("Access Denied! You cannot read patients.")
        log_operation(username, "READ", "DENIED")
        return
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, name, age, diagnosis FROM patients")
    patients = cursor.fetchall()
    print("\n===== PATIENTS LIST =====")
    for patient in patients:
        print(f"ID: {patient[0]} | Name: {patient[1]} | Age: {patient[2]} | Diagnosis: {patient[3]}")
    conn.close()
    log_operation(username, "READ", "SUCCESS")

def add_patient(username, role):
    if not check_permission(role, "INSERT"):
        print("Access Denied! You cannot add patients.")
        log_operation(username, "INSERT", "DENIED")
        return
    print("\n===== ADD NEW PATIENT =====")
    name = input("Enter patient name: ")
    age = input("Enter patient age: ")
    diagnosis = input("Enter diagnosis: ")
    try:
        age = int(age)
        if age < 0 or not name.strip():
            raise ValueError
    except ValueError:
        print("Invalid patient information!")
        log_operation(username, "INSERT", "FAILED")
        return
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO patients (name, age, diagnosis) VALUES (?, ?, ?)", (name, age, diagnosis))
    conn.commit()
    conn.close()
    print("Patient added successfully!")
    log_operation(username, "INSERT", "SUCCESS")

def update_patient(username, role):
    if not check_permission(role, "UPDATE"):
        print("Access Denied! You cannot update patients.")
        log_operation(username, "UPDATE", "DENIED")
        return
    patient_id = input("Enter patient ID: ")
    diagnosis = input("Enter new diagnosis: ")
    try:
        patient_id = int(patient_id)
    except ValueError:
        print("Invalid patient ID!")
        log_operation(username, "UPDATE", "FAILED")
        return
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE patients SET diagnosis = ? WHERE patient_id = ?", (diagnosis, patient_id))
    conn.commit()
    if cursor.rowcount > 0:
        print("Patient updated successfully!")
        status = "SUCCESS"
    else:
        print("Patient not found!")
        status = "FAILED"
    conn.close()
    log_operation(username, "UPDATE", status)

def delete_patient(username, role):
    if not check_permission(role, "DELETE"):
        print("Access Denied! You cannot delete patients.")
        log_operation(username, "DELETE", "DENIED")
        return
    patient_id = input("Enter patient ID to delete: ")
    try:
        patient_id = int(patient_id)
    except ValueError:
        print("Invalid patient ID!")
        log_operation(username, "DELETE", "FAILED")
        return
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE patient_id = ?", (patient_id,))
    conn.commit()
    if cursor.rowcount > 0:
        print("Patient deleted successfully!")
        status = "SUCCESS"
    else:
        print("Patient not found!")
        status = "FAILED"
    conn.close()
    log_operation(username, "DELETE", status)

def main():
    print("===== MEDICAL DATABASE LOGIN =====")
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    role = login(username, password)
    
    if role is None:
        print("Invalid username or password!")
        return
        
    print("\nLogin successful!")
    print("Your role is:", role)
    
    while True:
        print("\n===== OPERATIONS MENU =====")
        print("1. Read patients")
        print("2. Add patient")
        print("3. Update patient")
        print("4. Delete patient")
        print("5. Exit")
        
        choice = input("Choose an operation: ")
        
        if choice == "1":
            read_patients(username, role)
        elif choice == "2":
            add_patient(username, role)
        elif choice == "3":
            update_patient(username, role)
        elif choice == "4":
            delete_patient(username, role)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()

import sqlite3
import os

DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "medical_db.sqlite")

def login(username, password):
    conn = sqlite3.connect(DB_NAME)
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT role FROM users WHERE username = ? AND password = ?",
            (username, password)
        )
        result = cursor.fetchone()

        if result:
            return result[0]

        return None
    finally:
        conn.close()

# هذا الجزء يعمل فقط عندما تشغل auth.py لوحده
if __name__ == "__main__":
    print("===== AUTHENTICATION SYSTEM =====")
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    user_role = login(username, password)
    
    if user_role:
        print(f"✅ Login successful! Your role is: {user_role}")
    else:
        print("❌ Invalid username or password!")

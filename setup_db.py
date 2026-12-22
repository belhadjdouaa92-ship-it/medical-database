import sqlite3
import os

DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "medical_db.sqlite")

def setup_database():
    # حذف القاعدة القديمة إذا وجدت لإنشاء واحدة نظيفة
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 1. إنشاء جدول المرضى
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS patients (
        patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        diagnosis TEXT
    )
    ''')

    # 2. إنشاء جدول المستخدمين
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    )
    ''')

    # 3. إنشاء جدول سجل العمليات
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS audit_log (
        log_id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        username TEXT,
        action TEXT,
        status TEXT
    )
    ''')

    # 4. إنشاء جدول الصلاحيات
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS permissions (
        role TEXT NOT NULL,
        privilege TEXT NOT NULL,
        PRIMARY KEY (role, privilege)
    )
    ''')

    # إدخال المرضى
    patients_data = [
        ('yara', 45, 'Flu'),
        ('ines', 30, 'Allergy'),
        ('douaa', 60, 'Diabetes')
    ]
    cursor.executemany('INSERT INTO patients (name, age, diagnosis) VALUES (?, ?, ?)', patients_data)

    # إدخال المستخدمين
    users_data = [
        ('admin_user', 'admin123', 'admin'),
        ('doctor_yara', 'doc123', 'doctor'),
        ('nurse_ines', 'nurse123', 'nurse')
    ]
    cursor.executemany('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', users_data)

    # إدخال الصلاحيات
    permissions_data = [
        ('admin', 'READ'), ('admin', 'INSERT'), ('admin', 'UPDATE'), ('admin', 'DELETE'),
        ('doctor', 'READ'), ('doctor', 'INSERT'), ('doctor', 'UPDATE'),
        ('nurse', 'READ')
    ]
    cursor.executemany('INSERT OR IGNORE INTO permissions (role, privilege) VALUES (?, ?)', permissions_data)

    conn.commit()
    conn.close()
    print("✅ Database created successfully! Tables, permissions, and Fake Data are ready.")

if __name__ == "__main__":
    setup_database()

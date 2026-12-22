import sqlite3
import os

DB_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "medical_db.sqlite"
)


def show_audit_log():
    conn = None

    try:
        # الاتصال بقاعدة البيانات
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # التأكد من وجود جدول audit_log
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='audit_log'
        """)

        if cursor.fetchone() is None:
            print("❌ Error: Table 'audit_log' does not exist!")
            return

        # قراءة جميع العمليات من الأحدث إلى الأقدم
        cursor.execute("""
            SELECT log_id, timestamp, username, action, status
            FROM audit_log
            ORDER BY log_id DESC
        """)

        logs = cursor.fetchall()

        # التحقق من وجود سجلات
        if not logs:
            print("📭 Audit log is currently empty!")
            print("Try performing some operations in main.py first.")
            return

        # عرض سجل التدقيق
        print("\n" + "=" * 85)
        print("📋 AUDIT LOG - سجل التدقيق والعمليات")
        print("=" * 85)

        print(
            f"{'ID':<5} | {'Timestamp':<20} | "
            f"{'User':<15} | {'Action':<15} | {'Status'}"
        )

        print("-" * 85)

        for log in logs:
            print(
                f"{log[0]:<5} | {str(log[1]):<20} | "
                f"{log[2]:<15} | {log[3]:<15} | {log[4]}"
            )

        print("=" * 85 + "\n")

    except sqlite3.Error as e:
        print(f"❌ Database Error: {e}")

    finally:
        # إغلاق الاتصال دائماً
        if conn:
            conn.close()


if __name__ == "__main__":
    show_audit_log()

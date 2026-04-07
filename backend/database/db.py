import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "roadai.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            blood_group TEXT,
            address TEXT,
            emergency_contact_name TEXT,
            emergency_contact_phone TEXT,
            relationship TEXT,
            medical_note TEXT,
            vehicle_number TEXT
        )
    """)

    conn.commit()
    conn.close()


def create_user(data):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO users (
            name, phone, email, blood_group, address,
            emergency_contact_name, emergency_contact_phone,
            relationship, medical_note, vehicle_number
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("name"),
        data.get("phone"),
        data.get("email"),
        data.get("blood_group"),
        data.get("address"),
        data.get("emergency_contact_name"),
        data.get("emergency_contact_phone"),
        data.get("relationship"),
        data.get("medical_note"),
        data.get("vehicle_number")
    ))

    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    return user_id


def get_user(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    user = cur.fetchone()

    conn.close()
    return dict(user) if user else None
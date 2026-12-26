
import sqlite3
import os

from datetime import datetime


# Database file location
DATABASE_PATH = os.path.join(
    "database",
    "maintenance.db"
)


def get_connection():

    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS maintenance_records (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            complaint TEXT NOT NULL,

            issue_type TEXT NOT NULL,

            priority TEXT NOT NULL,

            explanation TEXT NOT NULL,

            created_at TEXT NOT NULL
        )
    """)

    connection.commit()

    connection.close()


def save_maintenance_result(result):

    connection = get_connection()

    cursor = connection.cursor()

    created_at = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO maintenance_records (
            complaint,
            issue_type,
            priority,
            explanation,
            created_at
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        result["complaint"],
        result["issue_type"],
        result["priority"],
        result["explanation"],
        created_at
    ))

    record_id = cursor.lastrowid

    connection.commit()

    connection.close()

    return record_id


def get_all_records():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM maintenance_records
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records

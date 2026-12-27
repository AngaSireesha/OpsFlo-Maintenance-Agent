
import sqlite3
import os


# Database location
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DB_PATH = os.path.join(BASE_DIR, "maintenance.db")


# Function 1: Create database table
def create_table():

    connection = None

    try:

        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS maintenance_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                issue_type TEXT NOT NULL,
                priority TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()

    except sqlite3.Error as error:

        print("Database creation error:", error)
        raise

    finally:

        if connection:
            connection.close()


# Function 2: Save report
def save_report(complaint, issue, priority):

    connection = None

    try:

        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO maintenance_reports
            (complaint, issue_type, priority)
            VALUES (?, ?, ?)
        """, (complaint, issue, priority))

        connection.commit()

    except sqlite3.Error as error:

        print("Database insertion error:", error)
        raise

    finally:

        if connection:
            connection.close()


# Function 3: Retrieve reports
def get_reports():

    connection = None

    try:

        connection = sqlite3.connect(DB_PATH)

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM maintenance_reports"
        )

        records = cursor.fetchall()

        return records

    except sqlite3.Error as error:

        print("Database retrieval error:", error)
        raise

    finally:

        if connection:
            connection.close()

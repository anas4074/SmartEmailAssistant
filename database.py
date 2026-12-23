
import sqlite3

def create_table():

    conn = sqlite3.connect("emails.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS emails (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        category TEXT,
        priority TEXT,
        summary TEXT,
        request TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_email(email, result):

    conn = sqlite3.connect("emails.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO emails (email, category, priority, summary, request)
    VALUES (?, ?, ?, ?, ?)
    """, (
        email,
        result["category"],
        result["priority"],
        result["summary"],
        result["request"]
    ))

    conn.commit()
    conn.close()


def show_emails():

    conn = sqlite3.connect("emails.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM emails")

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

def get_emails():

    conn = sqlite3.connect("emails.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM emails")

    rows = cursor.fetchall()

    conn.close()

    emails = []

    for row in rows:

        emails.append({
            "id": row[0],
            "email": row[1],
            "category": row[2],
            "priority": row[3],
            "summary": row[4],
            "request": row[5]
        })

    return emails

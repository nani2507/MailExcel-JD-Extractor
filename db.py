import sqlite3


def create_table():

    conn = sqlite3.connect("email_data.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jd_emails(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        message_id TEXT UNIQUE,

        date TEXT,

        sender TEXT,

        role TEXT,

        skills TEXT,

        education TEXT,

        experience TEXT,

        summary TEXT,

        body TEXT
    )
    """)

    conn.commit()

    conn.close()


def email_exists(message_id):

    conn = sqlite3.connect("email_data.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM jd_emails
        WHERE message_id = ?
        """,
        (message_id,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def save_jd(
    message_id,
    date,
    sender,
    role,
    skills,
    education,
    experience,
    summary,
    body
):

    conn = sqlite3.connect("email_data.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO jd_emails(
        message_id,
        date,
        sender,
        role,
        skills,
        education,
        experience,
        summary,
        body
    )
    VALUES(?,?,?,?,?,?,?,?,?)
    """,
    (
        message_id,
        date,
        sender,
        role,
        skills,
        education,
        experience,
        summary,
        body
    ))

    conn.commit()

    conn.close()
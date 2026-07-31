import sqlite3

DATABASE = "quotecraft.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS quotations(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        client TEXT NOT NULL,

        project TEXT NOT NULL,

        pages INTEGER,

        urgency TEXT,

        subtotal INTEGER,

        gst INTEGER,

        total INTEGER,

        timeline INTEGER,

        complexity TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_quote(q):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO quotations(

        client,

        project,

        pages,

        urgency,

        subtotal,

        gst,

        total,

        timeline,

        complexity

    )

    VALUES(?,?,?,?,?,?,?,?,?)

    """,

    (

        q["client"],

        q["project"],

        q["pages"],

        q["urgency"],

        q["subtotal"],

        q["gst"],

        q["total"],

        q["timeline"],

        q["complexity"]

    ))

    conn.commit()

    quote_id = cursor.lastrowid

    conn.close()

    return quote_id


def get_all_quotes():

    conn = get_connection()

    quotes = conn.execute("""

    SELECT *

    FROM quotations

    ORDER BY created_at DESC

    """).fetchall()

    conn.close()

    return quotes
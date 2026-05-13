import sqlite3
from datetime import datetime

DB_NAME = "helpdesk.db"


def connect():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        device TEXT,
        category TEXT NOT NULL,
        priority TEXT NOT NULL,
        status TEXT NOT NULL,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    )
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticket_id INTEGER NOT NULL,
        author TEXT NOT NULL,
        note TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(ticket_id) REFERENCES tickets(id)
    )
    """)
    conn.commit()
    conn.close()


def create_ticket(name, email, title, description, device, category, priority, status):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO tickets (name, email, title, description, device, category, priority, status, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, email, title, description, device, category, priority, status, now, now))
    conn.commit()
    ticket_id = cur.lastrowid
    conn.close()
    return ticket_id


def get_tickets(status=None):
    conn = connect()
    if status:
        tickets = conn.execute("SELECT * FROM tickets WHERE status = ? ORDER BY created_at DESC", (status,)).fetchall()
    else:
        tickets = conn.execute("SELECT * FROM tickets ORDER BY created_at DESC").fetchall()
    conn.close()
    return tickets


def get_ticket(ticket_id):
    conn = connect()
    ticket = conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    conn.close()
    return ticket


def update_ticket_status(ticket_id, status):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = connect()
    conn.execute("UPDATE tickets SET status = ?, updated_at = ? WHERE id = ?", (status, now, ticket_id))
    conn.commit()
    conn.close()


def add_note(ticket_id, author, note):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = connect()
    conn.execute("INSERT INTO notes (ticket_id, author, note, created_at) VALUES (?, ?, ?, ?)", (ticket_id, author, note, now))
    conn.commit()
    conn.close()


def get_notes(ticket_id):
    conn = connect()
    notes = conn.execute("SELECT * FROM notes WHERE ticket_id = ? ORDER BY created_at ASC", (ticket_id,)).fetchall()
    conn.close()
    return notes


def dashboard_stats():
    conn = connect()
    rows = conn.execute("SELECT status, COUNT(*) as total FROM tickets GROUP BY status").fetchall()
    priorities = conn.execute("SELECT priority, COUNT(*) as total FROM tickets GROUP BY priority").fetchall()
    categories = conn.execute("SELECT category, COUNT(*) as total FROM tickets GROUP BY category").fetchall()
    total = conn.execute("SELECT COUNT(*) as total FROM tickets").fetchone()["total"]
    conn.close()
    return {
        "total": total,
        "by_status": {row["status"]: row["total"] for row in rows},
        "by_priority": {row["priority"]: row["total"] for row in priorities},
        "by_category": {row["category"]: row["total"] for row in categories}
    }

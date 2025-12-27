# database/db.py
import sqlite3

DB_PATH = "queue.db"

def get_db():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_db() as db:
        c = db.cursor()

        # Queue state
        c.execute("""
        CREATE TABLE IF NOT EXISTS queue (
            channel_id INTEGER PRIMARY KEY,
            message_id INTEGER
        )
        """)

        c.execute("""
        CREATE TABLE IF NOT EXISTS queue_players (
            channel_id INTEGER,
            user_id INTEGER,
            position INTEGER
        )
        """)

        c.execute("""
        CREATE TABLE IF NOT EXISTS queue_testers (
            channel_id INTEGER,
            user_id INTEGER
        )
        """)

        # Active tickets
        c.execute("""
        CREATE TABLE IF NOT EXISTS active_tickets (
            tester_id INTEGER,
            player_id INTEGER,
            channel_id INTEGER
        )
        """)

        db.commit()

# systems/queue_manager.py
from database.db import get_db

class QueueManager:
    def __init__(self, channel_id):
        self.channel_id = channel_id

    def load(self):
        with get_db() as db:
            c = db.cursor()

            c.execute(
                "SELECT user_id FROM queue_players WHERE channel_id=? ORDER BY position",
                (self.channel_id,)
            )
            players = [r[0] for r in c.fetchall()]

            c.execute(
                "SELECT user_id FROM queue_testers WHERE channel_id=?",
                (self.channel_id,)
            )
            testers = [r[0] for r in c.fetchall()]

            return players, testers

    def save_players(self, players):
        with get_db() as db:
            c = db.cursor()
            c.execute("DELETE FROM queue_players WHERE channel_id=?", (self.channel_id,))
            for i, uid in enumerate(players):
                c.execute(
                    "INSERT INTO queue_players VALUES (?, ?, ?)",
                    (self.channel_id, uid, i)
                )
            db.commit()

    def save_testers(self, testers):
        with get_db() as db:
            c = db.cursor()
            c.execute("DELETE FROM queue_testers WHERE channel_id=?", (self.channel_id,))
            for uid in testers:
                c.execute(
                    "INSERT INTO queue_testers VALUES (?, ?)",
                    (self.channel_id, uid)
                )
            db.commit()

import sqlite3
from datetime import datetime
import os


class MailDatabase:

    def __init__(self, db_path="database/app.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()
        self.init_db()

    # ================= INIT =================
    def init_db(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS sender (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            name TEXT,
            password TEXT,
            is_enable INTEGER DEFAULT 0,
            last_login TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS receiver (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id TEXT,
            name TEXT,
            department TEXT,
            is_enable INTEGER DEFAULT 0
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS scheduler (
            id INTEGER PRIMARY KEY,
            enable_auto_mail INTEGER DEFAULT 0,
            send_time TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS mail_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            sender TEXT,
            receiver TEXT,
            result TEXT,
            detail TEXT
        )
        """)

        # ensure scheduler row exists
        self.cursor.execute("SELECT COUNT(*) FROM scheduler")

        if self.cursor.fetchone()[0] == 0:
            self.cursor.execute("""
                                INSERT INTO scheduler(id, enable_auto_mail, send_time)
                                VALUES (1, 0, '09:00')
                                """)

        self.conn.commit()

    # ================= HISTORY =================
    def insert_history(self, sender, receiver, result, detail=""):
        self.cursor.execute("""
            INSERT INTO mail_history(time, sender, receiver, result, detail)
            VALUES (?, ?, ?, ?, ?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            sender,
            receiver,
            result,
            detail
        ))
        self.conn.commit()

    def get_history(self):
        self.cursor.execute("""
            SELECT time, sender, receiver, result, detail
            FROM mail_history
            ORDER BY id DESC
        """)
        return self.cursor.fetchall()

    # ================= SENDER =================
    def get_senders(self):
        self.cursor.execute("""
            SELECT id, user_id, name, password, is_enable, last_login
            FROM sender
        """)
        return self.cursor.fetchall()

    def add_sender(self, user_id, name, password, is_enable=0):
        query = """
        INSERT INTO sender (user_id, name, password, is_enable)
        VALUES (?, ?, ?, ?)
        """
        self.cursor.execute(query, (user_id, name, password, is_enable))
        self.conn.commit()

    def update_sender(self, sender_id, user_id, name, password=None):

        if password:
            query = """
            UPDATE sender
            SET user_id = ?, name = ?, password = ?
            WHERE id = ?
            """
            self.cursor.execute(query, (user_id, name, password, sender_id))
        else:
            query = """
            UPDATE sender
            SET user_id = ?, name = ?
            WHERE id = ?
            """
            self.cursor.execute(query, (user_id, name, sender_id))

        self.conn.commit()

    def get_sender_by_id(self, sender_id):

        self.cursor.execute("""
            SELECT id, user_id, name, password
            FROM sender
            WHERE id = ?
        """, (sender_id,))

        return self.cursor.fetchone()
    def delete_sender(self, id):
        self.cursor.execute("DELETE FROM sender WHERE id=?", (id,))
        self.conn.commit()

    def reset_all_senders(self):
        self.cursor.execute("UPDATE sender SET is_enable = 0")
        self.conn.commit()

    def update_sender_enable(self, sender_id, value):
        self.cursor.execute(
            "UPDATE sender SET is_enable = ? WHERE id = ?",
            (value, sender_id)
        )
        self.conn.commit()
    # ================= RECEIVER =================
    def get_receivers(self):
        self.cursor.execute("""
            SELECT id, emp_id, name, department, is_enable
            FROM receiver
        """)
        return self.cursor.fetchall()

    def add_receiver(self, emp_id, name, department):
        self.cursor.execute("""
            INSERT INTO receiver(emp_id, name, department)
            VALUES (?, ?, ?)
        """, (emp_id, name, department))
        self.conn.commit()

    def update_receiver(
            self,
            receiver_id,
            emp_id,
            name,
            department
    ):

        self.cursor.execute("""

                            UPDATE receiver

                            SET emp_id=?,
                                name=?,
                                department=?

                            WHERE id = ?

                            """, (

                                emp_id,

                                name,

                                department,

                                receiver_id

                            ))

        self.conn.commit()

    def delete_receiver(self, id):
        self.cursor.execute("DELETE FROM receiver WHERE id=?", (id,))
        self.conn.commit()

    # ================= SCHEDULER =================
    def get_scheduler(self):
        self.cursor.execute("""
            SELECT enable_auto_mail, send_time
            FROM scheduler
            WHERE id=1
        """)
        return self.cursor.fetchone()

    def update_scheduler(self, enable, send_time):
        self.cursor.execute("""
            UPDATE scheduler
            SET enable_auto_mail=?, send_time=?
            WHERE id=1
        """, (enable, send_time))
        self.conn.commit()

    def get_receiver_by_id(self, receiver_id):

        self.cursor.execute("""

            SELECT id,
                   emp_id,
                   name,
                   department,
                   is_enable

            FROM receiver

            WHERE id = ?

        """, (receiver_id,))

        return self.cursor.fetchone()

    def reset_all_receivers(self):

        self.cursor.execute("""
                            UPDATE receiver
                            SET is_enable = 0
                            """)

        self.conn.commit()

    def update_receiver_enable(
            self,
            receiver_id,
            value
    ):

        self.cursor.execute("""

                            UPDATE receiver

                            SET is_enable = ?

                            WHERE id = ?

                            """, (

                                value,

                                receiver_id

                            ))

        self.conn.commit()

    def get_enable_sender(self):

        self.cursor.execute("""
            SELECT user_id,
                   name,
                   password
            FROM sender
            WHERE is_enable = 1
            LIMIT 1
        """)

        return self.cursor.fetchone()

    def get_enable_receivers(self):

        self.cursor.execute("""
            SELECT emp_id,
                   name
            FROM receiver
            WHERE is_enable = 1
        """)

        return self.cursor.fetchall()

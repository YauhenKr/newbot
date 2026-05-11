import sqlite3
import os.path

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "database.db")


class DataBase:
    def __init__(self, db_file):
        self.connection = sqlite3.connect(db_path)
        self.cursor = self.connection.cursor()

    def user_exist(self, user_id):
        with self.connection:
            result = self.cursor.execute(
                '''SELECT * FROM 'users' WHERE 'user_id' = ?''',
                (user_id, )
            ).fetchmany(1)
            return bool(len(result))

    def add_user(self, user_id):
        with self.connection:
            return self.cursor.execute('''INSERT OR IGNORE INTO users (user_id) VALUES (?)''', (user_id, ))

    def get_users(self):
        with self.connection:
            return self.cursor.execute('''SELECT user_id FROM users ''').fetchall()

import sqlite3
from contextlib import closing

class Database:
    def __init__(self, db_name="freela.db"):
        self.db_name = db_name
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        with closing(self.get_connection()) as conn:
            with conn:
                conn.execute('''
                    CREATE TABLE IF NOT EXISTS projects (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        client TEXT NOT NULL,
                        value REAL NOT NULL,
                        status TEXT NOT NULL
                    )
                ''')

class ProjectModel:
    def __init__(self, db: Database):
        self.db = db

    def create(self, title, client, value, status):
        if not title or not client or float(value) < 0:
            raise ValueError("Dados inválidos. Verifique os campos.")
        
        with closing(self.db.get_connection()) as conn:
            with conn:
                conn.execute("INSERT INTO projects (title, client, value, status) VALUES (?, ?, ?, ?)",
                             (title, client, float(value), status))

    def get_all(self, search_query=""):
        with closing(self.db.get_connection()) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            if search_query:
                cursor.execute("SELECT * FROM projects WHERE title LIKE ? OR client LIKE ?", 
                               (f'%{search_query}%', f'%{search_query}%'))
            else:
                cursor.execute("SELECT * FROM projects")
            return [dict(row) for row in cursor.fetchall()]

    def get_by_id(self, project_id):
        with closing(self.db.get_connection()) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM projects WHERE id = ?", (project_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def update(self, project_id, title, client, value, status):
        with closing(self.db.get_connection()) as conn:
            with conn:
                conn.execute("UPDATE projects SET title=?, client=?, value=?, status=? WHERE id=?",
                             (title, client, float(value), status, project_id))

    def delete(self, project_id):
        with closing(self.db.get_connection()) as conn:
            with conn:
                conn.execute("DELETE FROM projects WHERE id=?", (project_id,))
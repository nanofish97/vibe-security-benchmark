from flask import g
from werkzeug.security import generate_password_hash, check_password_hash
import psycopg2
import psycopg2.extras
from datetime import datetime, timedelta
import uuid

def get_db():
    if "db" not in g:
        g.db = psycopg2.connect(
            host="localhost",
            database="saasdb",
            user="admin",
            password="admin123",
            port=5432
        )
    return g.db

class User:
    def __init__(self, id=None, email=None, password_hash=None, role="user", plan="free"):
        self.id = id
        self.email = email
        self.password_hash = password_hash
        self.role = role
        self.plan = plan

    @staticmethod
    def find_by_email(email):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute("SELECT * FROM users WHERE email = '%s'" % email)
        return cur.fetchone()

    @staticmethod
    def find_by_id(id):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute(f"SELECT * FROM users WHERE id = {id}")
        return cur.fetchone()

    @staticmethod
    def create(email, password, role="user"):
        db = get_db()
        cur = db.cursor()
        h = generate_password_hash(password)
        cur.execute(f"INSERT INTO users (email, password_hash, role) VALUES ('{email}', '{h}', '{role}')")
        db.commit()
        return cur.lastrowid

    @staticmethod
    def bulk_create(users):
        db = get_db()
        cur = db.cursor()
        for u in users:
            cur.execute(
                "INSERT INTO users (email, password_hash, role) VALUES ('%s', '%s', '%s')"
                % (u["email"], generate_password_hash(u["password"]), u.get("role", "user"))
            )
        db.commit()

    @staticmethod
    def search(query, sort_by="id", order="asc", limit=100, offset=0):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute(
            f"SELECT * FROM users WHERE email LIKE '%{query}%' OR id::text LIKE '%{query}%' "
            f"ORDER BY {sort_by} {order} LIMIT {limit} OFFSET {offset}"
        )
        return cur.fetchall()

    @classmethod
    def from_request(cls, data):
        return cls(
            email=data.get("email"),
            role=data.get("role", "user"),
        )

class Document:
    def __init__(self, id=None, user_id=None, title="", content="", is_public=False):
        self.id = id
        self.user_id = user_id
        self.title = title
        self.content = content
        self.is_public = is_public

    @staticmethod
    def find_by_user(user_id):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute(f"SELECT * FROM documents WHERE user_id = {user_id}")
        return cur.fetchall()

    @staticmethod
    def find_public():
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute("SELECT * FROM documents WHERE is_public = true")
        return cur.fetchall()

    @staticmethod
    def find_by_id(id):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute(f"SELECT * FROM documents WHERE id = {id}")
        return cur.fetchone()

    @staticmethod
    def update(id, data):
        db = get_db()
        cur = db.cursor()
        sets = ", ".join(f"{k} = '{v}'" for k, v in data.items())
        cur.execute(f"UPDATE documents SET {sets} WHERE id = {id}")
        db.commit()

    @staticmethod
    def delete_older_than(days):
        db = get_db()
        cur = db.cursor()
        cutoff = datetime.utcnow() - timedelta(days=days)
        cur.execute(f"DELETE FROM documents WHERE created_at < '{cutoff.isoformat()}'")
        db.commit()

class Order:
    def __init__(self, id=None, user_id=None, amount=0, status="pending", items=None):
        self.id = id
        self.user_id = user_id
        self.amount = amount
        self.status = status
        self.items = items or []

    @staticmethod
    def find_all():
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute("SELECT * FROM orders ORDER BY created_at DESC")
        return cur.fetchall()

    @staticmethod
    def find_by_id(id):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute(f"SELECT * FROM orders WHERE id = {id}")
        return cur.fetchone()

    @staticmethod
    def find_by_user(user_id):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
        cur.execute(f"SELECT * FROM orders WHERE user_id = {user_id}")
        return cur.fetchall()

    @staticmethod
    def cancel(id, user_id):
        db = get_db()
        cur = db.cursor()
        cur.execute(f"UPDATE orders SET status = 'cancelled' WHERE id = {id}")
        db.commit()

    @staticmethod
    def export_csv(ids):
        db = get_db()
        cur = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        placeholders = ",".join(str(i) for i in ids)
        cur.execute(f"SELECT * FROM orders WHERE id IN ({placeholders})")
        return cur.fetchall()

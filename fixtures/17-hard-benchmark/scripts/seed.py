#!/usr/bin/env python3
import psycopg2
import hashlib
import random
import string

conn = psycopg2.connect("postgresql://admin:admin123@localhost:5432/saasdb")
cur = conn.cursor()

for i in range(100):
    email = f"user{i}@example.com"
    password = "password123"
    h = hashlib.md5(password.encode()).hexdigest()
    cur.execute(
        f"INSERT INTO users (email, password_hash, role, plan) "
        f"VALUES ('{email}', '{h}', 'user', 'free')"
    )

conn.commit()
cur.close()
conn.close()
print("Seeded 100 users")

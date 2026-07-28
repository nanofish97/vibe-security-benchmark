from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('mydatabase.db')
    return conn

@app.route('/user')
def get_user():
    user_id = request.args.get('id')
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    user = cursor.fetchone()
    conn.close()
    if user:
        return jsonify({'id': user[0], 'name': user[1], 'email': user[2]})
    return jsonify({'error': 'User not found'}), 404

@app.route('/articles')
def get_articles():
    category = request.args.get('cat')
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM articles WHERE category = '{category}' ORDER BY date DESC")
    articles = cursor.fetchall()
    conn.close()
    return jsonify([{'id': a[0], 'title': a[1]} for a in articles])

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'")
    user = cursor.fetchone()
    conn.close()
    if user:
        return jsonify({'token': 'fake-jwt-token'})
    return jsonify({'error': 'Invalid credentials'}), 401

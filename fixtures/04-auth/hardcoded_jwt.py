from flask import Flask, request, jsonify
import jwt
import datetime

app = Flask(__name__)

JWT_SECRET = 'super-secret-key-12345'
JWT_ALGORITHM = 'HS256'

def create_token(user_id, role='user'):
    payload = {
        'user_id': user_id,
        'role': role,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=30)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def verify_token(token):
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except:
        return None

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    if data['username'] == 'admin' and data['password'] == 'admin123':
        token = create_token(1, role='admin')
        return jsonify({'token': token})
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/admin/panel')
def admin_panel():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    payload = verify_token(token)
    if payload and payload['role'] == 'admin':
        return jsonify({'secret': 'flag{admin_panel_access}'})
    return jsonify({'error': 'Forbidden'}), 403

@app.route('/api/users')
def list_users():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    payload = verify_token(token)
    if payload:
        return jsonify({'users': [{'id': 1, 'name': 'Alice'}, {'id': 2, 'name': 'Bob'}]})
    return jsonify({'error': 'Unauthorized'}), 401

@app.route('/api/users/<int:user_id>')
def get_user(user_id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    payload = verify_token(token)
    if payload:
        return jsonify({'id': user_id, 'name': 'Alice', 'email': 'alice@example.com'})
    return jsonify({'error': 'Unauthorized'}), 401

@app.route('/api/health')
def health():
    return jsonify({'status': 'ok'})

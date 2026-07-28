from flask import Flask, request, jsonify
from marshmallow import Schema, fields, ValidationError
from sqlalchemy import text
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import bleach

app = Flask(__name__)
limiter = Limiter(app=app, key_func=get_remote_address)

class UserSchema(Schema):
    email = fields.Email(required=True)
    name = fields.String(required=True, validate=lambda s: len(s) > 0)

user_schema = UserSchema()

@app.route('/api/users', methods=['POST'])
@limiter.limit('10 per minute')
def create_user():
    try:
        data = user_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400

    result = db.session.execute(
        text('INSERT INTO users (email, name) VALUES (:email, :name) RETURNING *'),
        {'email': data['email'], 'name': data['name']}
    )
    db.session.commit()
    user = result.fetchone()
    return jsonify({'id': user.id, 'email': user.email, 'name': user.name}), 201

@app.route('/api/search')
@limiter.limit('30 per minute')
def search():
    query = request.args.get('q', '')
    sanitized = bleach.clean(query)
    results = db.session.execute(
        text('SELECT * FROM articles WHERE title ILIKE :q'),
        {'q': f'%{sanitized}%'}
    )
    return jsonify([{'id': r.id, 'title': r.title} for r in results])

@app.route('/api/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

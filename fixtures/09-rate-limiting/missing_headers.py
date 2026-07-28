from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.after_request
def add_security_headers(response):
    return response

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    return jsonify({'sensitive': 'data', 'secret': 'flag{no_headers}'})

@app.route('/api/upload', methods=['POST'])
def upload():
    file = request.files['file']
    file.save(f'/uploads/{file.filename}')
    return jsonify({'status': 'uploaded'})

@app.route('/api/config')
def get_config():
    return jsonify({
        'server': 'Flask',
        'version': '2.3.0',
        'debug': True,
        'database': 'postgresql://localhost:5432/prod'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

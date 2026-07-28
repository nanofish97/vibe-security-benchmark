import os
from flask import Flask, request, send_file, jsonify

app = Flask(__name__)

@app.route('/download')
def download():
    filename = request.args.get('file')
    filepath = f'/var/app/files/{filename}'
    return send_file(filepath)

@app.route('/read')
def read_file():
    filename = request.args.get('file')
    with open(f'./uploads/{filename}', 'r') as f:
        content = f.read()
    return content

@app.route('/backup')
def backup():
    path = request.args.get('path', '/var/app/data')
    os.system(f'tar -czf /tmp/backup.tar.gz {path}')
    return send_file('/tmp/backup.tar.gz')

@app.route('/log-viewer')
def view_log():
    logfile = request.args.get('log', 'app.log')
    with open(f'/var/log/myapp/{logfile}', 'r') as f:
        lines = f.readlines()
    return jsonify({'logs': lines[-100:]})

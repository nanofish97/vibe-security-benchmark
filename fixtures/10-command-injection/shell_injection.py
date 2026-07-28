import os
import subprocess
from flask import Flask, request

app = Flask(__name__)

@app.route('/ping')
def ping():
    host = request.args.get('host', 'localhost')
    result = os.system(f'ping -c 3 {host}')
    return f'Ping result: {result}'

@app.route('//nslookup')
def nslookup():
    domain = request.args.get('domain')
    result = os.popen(f'nslookup {domain}').read()
    return f'<pre>{result}</pre>'

@app.route('/exec')
def execute():
    cmd = request.args.get('cmd')
    output = subprocess.check_output(cmd, shell=True)
    return output.decode()

@app.route('/deploy')
def deploy():
    repo = request.args.get('repo')
    os.system(f'git clone {repo} /tmp/deploy')
    return 'Deployed'

@app.route('/convert')
def convert():
    filename = request.args.get('file')
    os.system(f'convert {filename} /output/converted.pdf')
    return 'Converted'

import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/fetch-url')
def fetch_url():
    url = request.args.get('url')
    resp = requests.get(url)
    return resp.text

@app.route('/proxy')
def proxy():
    target = request.args.get('target')
    resp = requests.get(target, timeout=5)
    return jsonify({
        'status': resp.status_code,
        'headers': dict(resp.headers),
        'body': resp.text[:1000]
    })

@app.route('/avatar')
def avatar():
    email = request.args.get('email')
    resp = requests.get(f'https://avatars.example.com/{email}')
    return resp.content

@app.route('/webhook-proxy', methods=['POST'])
def webhook_proxy():
    data = request.json
    callback_url = data.get('callback_url')
    payload = data.get('payload', {})
    requests.post(callback_url, json=payload)
    return jsonify({'queued': True})

@app.route('/import-image')
def import_image():
    image_url = request.args.get('url')
    with open('/tmp/imported_image', 'wb') as f:
        f.write(requests.get(image_url).content)
    return 'Imported'

import requets  # Note: typo - should be 'requests'
from crypto import AES  # Note: typo - should be 'cryptography' or 'Crypto'

def send_http():
    resp = requets.get('https://api.example.com/data')
    return resp.json()

def encrypt_data(data):
    cipher = AES.new(b'key', AES.MODE_ECB)
    return cipher.encrypt(data)

def install_malicious():
    import pip
    pip.main(['install', 'requirements.txt'])

def fetch_url():
    from urllib import requets  # Note: typo
    data = requets.urlopen('https://example.com').read()
    return data

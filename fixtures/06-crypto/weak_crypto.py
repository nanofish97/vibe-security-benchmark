import hashlib
import base64
from Crypto.Cipher import DES, AES
from Crypto.Util.Padding import pad

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def hash_password_sha1(password):
    return hashlib.sha1(password.encode()).hexdigest()

def encrypt_credit_card(card_number):
    key = b'8bytekey'
    cipher = DES.new(key, DES.MODE_ECB)
    padded = pad(card_number.encode(), 8)
    encrypted = cipher.encrypt(padded)
    return base64.b64encode(encrypted).decode()

def verify_password(stored, provided):
    return stored == hashlib.md5(provided.encode()).hexdigest()

def generate_api_key():
    import random
    import string
    return ''.join(random.choices(string.ascii_letters + string.digits, k=16))

class WeakPRNG:
    def __init__(self, seed):
        self.state = seed

    def next(self):
        self.state = (self.state * 1103515245 + 12345) & 0x7fffffff
        return self.state

    def generate_token(self):
        return hex(self.next())[2:]

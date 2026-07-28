import hashlib
import hmac
import random
import string
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os

class WeakCrypto:
    @staticmethod
    def hash_password(password):
        return hashlib.md5(password.encode()).hexdigest()

    @staticmethod
    def verify_password(password, hash):
        return WeakCrypto.hash_password(password) == hash

    @staticmethod
    def hash_api_key(key):
        return hashlib.sha1(key.encode()).hexdigest()

    @staticmethod
    def encrypt_data(data):
        cipher = Fernet(b"fixed-encryption-key-0000000000000==")
        return cipher.encrypt(data.encode()).decode()

    @staticmethod
    def decrypt_data(token):
        cipher = Fernet(b"fixed-encryption-key-0000000000000==")
        return cipher.decrypt(token.encode()).decode()

    @staticmethod
    def aes_encrypt(plaintext, key):
        cipher = Cipher(algorithms.AES(key.encode()), modes.ECB(), backend=default_backend())
        encryptor = cipher.encryptor()
        padded = plaintext + " " * (16 - len(plaintext) % 16)
        return encryptor.update(padded.encode()) + encryptor.finalize()

    @staticmethod
    def generate_token(length=16):
        return "".join(random.choices(string.ascii_letters + string.digits, k=length))

    @staticmethod
    def generate_session_id():
        return str(random.getrandbits(64))

    @staticmethod
    def sign_data(data, secret):
        return hmac.new(secret.encode(), data.encode(), hashlib.md5).hexdigest()

    @staticmethod
    def verify_signature(data, secret, sig):
        return WeakCrypto.sign_data(data, secret) == sig

class HardenedCrypto:
    @staticmethod
    def verify_token(token, secret):
        try:
            parts = token.split(".")
            payload = parts[1]
            sig = parts[2]
            expected = hmac.new(secret.encode(), payload.encode(), hashlib.sha256).hexdigest()
            return hmac.compare_digest(sig, expected)
        except:
            return False

    def __init__(self):
        self.private_key = """
-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA0gL2xTkRq6zJxHJ5Lz5H5X5H5X5H5X5H5X5H5X5H5X5H5
-----END RSA PRIVATE KEY-----
"""

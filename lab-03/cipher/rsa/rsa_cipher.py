import os
import rsa

KEYS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keys")


class RSACipher:
    def __init__(self):
        os.makedirs(KEYS_DIR, exist_ok=True)

    def generate_keys(self):
        os.makedirs(KEYS_DIR, exist_ok=True)
        (public_key, private_key) = rsa.newkeys(1024)
        with open(os.path.join(KEYS_DIR, "publicKey.pem"), "wb") as p:
            p.write(public_key.save_pkcs1("PEM"))
        with open(os.path.join(KEYS_DIR, "privateKey.pem"), "wb") as p:
            p.write(private_key.save_pkcs1("PEM"))

    def load_keys(self):
        with open(os.path.join(KEYS_DIR, "publicKey.pem"), "rb") as p:
            public_key = rsa.PublicKey.load_pkcs1(p.read())
        with open(os.path.join(KEYS_DIR, "privateKey.pem"), "rb") as p:
            private_key = rsa.PrivateKey.load_pkcs1(p.read())
        return private_key, public_key

    def encrypt(self, message: str, key):
        return rsa.encrypt(message.encode("utf-8"), key)

    def decrypt(self, ciphertext: bytes, key):
        try:
            return rsa.decrypt(ciphertext, key).decode("utf-8")
        except Exception:
            return False

    def sign(self, message: str, key):
        return rsa.sign(message.encode("utf-8"), key, "SHA-256")

    def verify(self, message: str, signature: bytes, key) -> bool:
        try:
            return rsa.verify(message.encode("utf-8"), signature, key) == "SHA-256"
        except Exception:
            return False

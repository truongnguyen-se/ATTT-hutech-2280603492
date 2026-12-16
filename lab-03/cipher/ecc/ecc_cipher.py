import os
import ecdsa

KEYS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keys")


class ECCCipher:
    def __init__(self):
        os.makedirs(KEYS_DIR, exist_ok=True)

    def generate_keys(self):
        os.makedirs(KEYS_DIR, exist_ok=True)
        sk = ecdsa.SigningKey.generate()
        vk = sk.get_verifying_key()

        with open(os.path.join(KEYS_DIR, "privateKey.pem"), "wb") as p:
            p.write(sk.to_pem())

        with open(os.path.join(KEYS_DIR, "publicKey.pem"), "wb") as p:
            p.write(vk.to_pem())

    def load_keys(self):
        with open(os.path.join(KEYS_DIR, "privateKey.pem"), "rb") as p:
            sk = ecdsa.SigningKey.from_pem(p.read())

        with open(os.path.join(KEYS_DIR, "publicKey.pem"), "rb") as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())

        return sk, vk

    def sign(self, message: str, key):
        return key.sign(message.encode("utf-8"))

    def verify(self, message: str, signature: bytes, key) -> bool:
        try:
            return bool(key.verify(signature, message.encode("utf-8")))
        except ecdsa.BadSignatureError:
            return False
        except Exception:
            return False

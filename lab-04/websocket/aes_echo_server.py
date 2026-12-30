import json
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad
import tornado.ioloop
import tornado.web
import tornado.websocket

# Khóa AES-128 dùng tại server để mã hóa thông điệp client gửi lên
AES_KEY = get_random_bytes(16)


def encrypt_aes_cbc(plaintext: str, key: bytes = AES_KEY) -> dict:
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(plaintext.encode("utf-8"), AES.block_size))
    return {
        "iv": cipher.iv.hex(),
        "ciphertext": ciphertext.hex(),
        "key": key.hex(),
    }


class AesWebSocketHandler(tornado.websocket.WebSocketHandler):
    def open(self):
        print("Client connected to AES WebSocket server.")

    def on_message(self, message):
        print(f"Received plaintext from client: {message}")
        encrypted = encrypt_aes_cbc(message)
        self.write_message(json.dumps(encrypted))

    def on_close(self):
        print("Client disconnected from AES WebSocket server.")


def make_app():
    return tornado.web.Application(
        [(r"/websocket/aes", AesWebSocketHandler)],
        websocket_ping_interval=10,
        websocket_ping_timeout=30,
    )


def main(port: int = 8889):
    app = make_app()
    app.listen(port)
    print(f"Tornado AES WebSocket Server listening on ws://localhost:{port}/websocket/aes")
    tornado.ioloop.IOLoop.current().start()


if __name__ == "__main__":
    main()

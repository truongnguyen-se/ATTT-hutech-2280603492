from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad
import socket
import threading
import sys


def encrypt_message(key, message):
    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode("utf-8"), AES.block_size))
    return cipher.iv + ciphertext


def decrypt_message(key, encrypted_message):
    iv = encrypted_message[: AES.block_size]
    ciphertext = encrypted_message[AES.block_size :]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_message = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return decrypted_message.decode("utf-8")


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(("localhost", 12345))

    client_key = RSA.generate(2048)

    # Receive server's public key and send client's public key
    _server_public_key = RSA.import_key(client_socket.recv(2048))
    client_socket.send(client_key.publickey().export_key(format="PEM"))

    # Receive and decrypt AES session key
    encrypted_aes_key = client_socket.recv(2048)
    cipher_rsa = PKCS1_OAEP.new(client_key)
    aes_key = cipher_rsa.decrypt(encrypted_aes_key)

    stop_event = threading.Event()

    def receive_messages():
        while not stop_event.is_set():
            try:
                encrypted_message = client_socket.recv(4096)
                if not encrypted_message:
                    break
                decrypted_message = decrypt_message(aes_key, encrypted_message)
                sys.stdout.write(f"\nReceived: {decrypted_message}\n")
                sys.stdout.write("Enter message ('exit' to quit): ")
                sys.stdout.flush()
            except OSError:
                break
            except Exception as exc:
                if not stop_event.is_set():
                    print(f"\nReceive error: {exc}")
                break

    receive_thread = threading.Thread(target=receive_messages, daemon=True)
    receive_thread.start()

    try:
        while True:
            sys.stdout.write("Enter message ('exit' to quit): ")
            sys.stdout.flush()
            message = input()
            encrypted_message = encrypt_message(aes_key, message)
            client_socket.send(encrypted_message)
            if message == "exit":
                break
    finally:
        stop_event.set()
        client_socket.close()


if __name__ == "__main__":
    main()

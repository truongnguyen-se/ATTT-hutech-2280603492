import socket
import sys
import threading
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad
from PyQt5.QtCore import pyqtSignal, QObject
from PyQt5.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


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


class ChatSignals(QObject):
    message_received = pyqtSignal(str)
    status_changed = pyqtSignal(str)


class AesRsaClientWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AES-RSA Socket Chat - Thanh Trường - 2280603492")
        self.resize(560, 440)

        self.client_socket = None
        self.aes_key = None
        self.connected = False
        self.signals = ChatSignals()
        self.signals.message_received.connect(self.append_log)
        self.signals.status_changed.connect(self.update_status)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        conn_row = QHBoxLayout()
        conn_row.addWidget(QLabel("Host:"))
        self.txt_host = QLineEdit("localhost")
        conn_row.addWidget(self.txt_host)
        conn_row.addWidget(QLabel("Port:"))
        self.txt_port = QLineEdit("12345")
        self.txt_port.setFixedWidth(80)
        conn_row.addWidget(self.txt_port)
        self.btn_connect = QPushButton("Connect")
        self.btn_connect.clicked.connect(self.toggle_connection)
        conn_row.addWidget(self.btn_connect)
        layout.addLayout(conn_row)

        self.lbl_status = QLabel("Status: Disconnected")
        layout.addWidget(self.lbl_status)

        self.txt_chat = QTextEdit()
        self.txt_chat.setReadOnly(True)
        layout.addWidget(self.txt_chat)

        send_row = QHBoxLayout()
        self.txt_message = QLineEdit()
        self.txt_message.setPlaceholderText("Nhập tin nhắn cần gửi (mã hóa AES)...")
        self.txt_message.returnPressed.connect(self.send_message)
        send_row.addWidget(self.txt_message)
        self.btn_send = QPushButton("Send")
        self.btn_send.setEnabled(False)
        self.btn_send.clicked.connect(self.send_message)
        send_row.addWidget(self.btn_send)
        layout.addLayout(send_row)

    def append_log(self, text: str):
        self.txt_chat.append(text)

    def update_status(self, status: str):
        self.lbl_status.setText(f"Status: {status}")

    def toggle_connection(self):
        if self.connected:
            self.disconnect_server()
        else:
            self.connect_server()

    def connect_server(self):
        host = self.txt_host.text().strip() or "localhost"
        try:
            port = int(self.txt_port.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Error", "Port phải là số nguyên.")
            return

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((host, port))
            client_key = RSA.generate(2048)
            _server_pub = RSA.import_key(sock.recv(2048))
            sock.send(client_key.publickey().export_key(format="PEM"))
            encrypted_aes_key = sock.recv(2048)
            cipher_rsa = PKCS1_OAEP.new(client_key)
            self.aes_key = cipher_rsa.decrypt(encrypted_aes_key)
            self.client_socket = sock
            self.connected = True
            self.btn_connect.setText("Disconnect")
            self.btn_send.setEnabled(True)
            self.update_status(f"Connected to {host}:{port}")
            self.append_log(f"[System] Đã kết nối {host}:{port} & trao đổi khóa AES qua RSA.")

            t = threading.Thread(target=self.receive_loop, daemon=True)
            t.start()
        except Exception as exc:
            QMessageBox.warning(self, "Connection Error", str(exc))

    def receive_loop(self):
        while self.connected and self.client_socket:
            try:
                data = self.client_socket.recv(4096)
                if not data:
                    break
                msg = decrypt_message(self.aes_key, data)
                self.signals.message_received.emit(f"Other: {msg}")
            except OSError:
                break
            except Exception as exc:
                self.signals.message_received.emit(f"[Error] {exc}")
                break
        if self.connected:
            self.connected = False
            self.signals.status_changed.emit("Disconnected")

    def send_message(self):
        if not self.connected or not self.client_socket:
            return
        msg = self.txt_message.text().strip()
        if not msg:
            return
        try:
            encrypted = encrypt_message(self.aes_key, msg)
            self.client_socket.send(encrypted)
            self.append_log(f"Me: {msg}")
            self.txt_message.clear()
            if msg == "exit":
                self.disconnect_server()
        except Exception as exc:
            QMessageBox.warning(self, "Send Error", str(exc))

    def disconnect_server(self):
        self.connected = False
        if self.client_socket:
            try:
                self.client_socket.close()
            except OSError:
                pass
            self.client_socket = None
        self.btn_connect.setText("Connect")
        self.btn_send.setEnabled(False)
        self.update_status("Disconnected")

    def closeEvent(self, event):
        self.disconnect_server()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AesRsaClientWindow()
    window.show()
    sys.exit(app.exec_())

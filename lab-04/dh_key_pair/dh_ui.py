import os
import sys
from cryptography.hazmat.primitives import serialization
from PyQt5.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from server import PEM_PATH, generate_dh_parameters, generate_server_key_pair
from client import derive_shared_secret, generate_client_key_pair


class DhKeyPairWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Diffie-Hellman Key Pair - Thanh Trường - 2280603492")
        self.resize(640, 480)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        btn_row = QHBoxLayout()
        self.btn_gen_server = QPushButton("Generate Server Public Key")
        self.btn_gen_server.clicked.connect(self.handle_generate_server)
        btn_row.addWidget(self.btn_gen_server)

        self.btn_derive = QPushButton("Derive Client Shared Secret")
        self.btn_derive.clicked.connect(self.handle_derive_secret)
        btn_row.addWidget(self.btn_derive)
        layout.addLayout(btn_row)

        layout.addWidget(QLabel("Server Public Key (PEM):"))
        self.txt_pem = QTextEdit()
        self.txt_pem.setReadOnly(True)
        layout.addWidget(self.txt_pem)

        layout.addWidget(QLabel("Derived Shared Secret (Hex):"))
        self.txt_secret = QTextEdit()
        self.txt_secret.setReadOnly(True)
        self.txt_secret.setMaximumHeight(120)
        layout.addWidget(self.txt_secret)

    def handle_generate_server(self):
        parameters = generate_dh_parameters()
        _priv, pub = generate_server_key_pair(parameters)
        pem_bytes = pub.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        with open(PEM_PATH, "wb") as f:
            f.write(pem_bytes)
        self.txt_pem.setPlainText(pem_bytes.decode("utf-8"))
        QMessageBox.information(self, "DH Key Pair", "Generated server_public_key.pem!")

    def handle_derive_secret(self):
        if not os.path.exists(PEM_PATH):
            QMessageBox.warning(
                self, "Missing Key", "Chưa có server_public_key.pem. Hãy tạo khóa trước!"
            )
            return
        with open(PEM_PATH, "rb") as f:
            pem_data = f.read()
        self.txt_pem.setPlainText(pem_data.decode("utf-8"))
        server_pub = serialization.load_pem_public_key(pem_data)
        priv, _pub = generate_client_key_pair(server_pub.parameters())
        secret = derive_shared_secret(priv, server_pub)
        self.txt_secret.setPlainText(secret.hex())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DhKeyPairWindow()
    window.show()
    sys.exit(app.exec_())

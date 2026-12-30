import hashlib
import sys
from Crypto.Hash import SHA3_256
from PyQt5.QtWidgets import (
    QApplication,
    QFormLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from md5_hash import md5 as md5_custom


class HashWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hash Functions Demo - Thanh Trường - 2280603492")
        self.resize(680, 440)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        layout.addWidget(QLabel("Nhập chuỗi văn bản cần băm:"))
        self.txt_input = QTextEdit()
        self.txt_input.setMaximumHeight(90)
        layout.addWidget(self.txt_input)

        self.btn_hash = QPushButton("Tính giá trị băm")
        self.btn_hash.clicked.connect(self.compute_hashes)
        layout.addWidget(self.btn_hash)

        form = QFormLayout()
        self.out_md5_custom = QLineEdit()
        self.out_md5_lib = QLineEdit()
        self.out_sha256 = QLineEdit()
        self.out_sha3 = QLineEdit()
        self.out_blake2 = QLineEdit()
        for field in (
            self.out_md5_custom,
            self.out_md5_lib,
            self.out_sha256,
            self.out_sha3,
            self.out_blake2,
        ):
            field.setReadOnly(True)

        form.addRow("MD5 (tự cài đặt):", self.out_md5_custom)
        form.addRow("MD5 (hashlib):", self.out_md5_lib)
        form.addRow("SHA-256:", self.out_sha256)
        form.addRow("SHA-3 (256):", self.out_sha3)
        form.addRow("BLAKE2b (64B):", self.out_blake2)
        layout.addLayout(form)

    def compute_hashes(self):
        data = self.txt_input.toPlainText().encode("utf-8")
        self.out_md5_custom.setText(md5_custom(data))
        self.out_md5_lib.setText(hashlib.md5(data).hexdigest())
        self.out_sha256.setText(hashlib.sha256(data).hexdigest())
        self.out_sha3.setText(SHA3_256.new(data).hexdigest())
        self.out_blake2.setText(hashlib.blake2b(data, digest_size=64).hexdigest())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HashWindow()
    window.show()
    sys.exit(app.exec_())

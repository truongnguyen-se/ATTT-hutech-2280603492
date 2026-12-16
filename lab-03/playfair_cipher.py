import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.playfair import Ui_MainWindow
from api_client import call_post, show_info


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_create_matrix.clicked.connect(self.call_api_create_matrix)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_create_matrix(self):
        payload = {"key": self.ui.txt_key.text()}
        data = call_post("http://127.0.0.1:5000/api/playfair/creatematrix", payload)
        if data is not None:
            matrix = data.get("playfair_matrix", [])
            formatted = "\n".join("   ".join(row) for row in matrix)
            self.ui.txt_matrix.setText(formatted)

    def call_api_encrypt(self):
        self.call_api_create_matrix()
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        }
        data = call_post("http://127.0.0.1:5000/api/playfair/encrypt", payload)
        if data is not None:
            self.ui.txt_cipher_text.setText(data.get("encrypted_text", ""))
            show_info("Playfair Cipher", "Encrypted Successfully")

    def call_api_decrypt(self):
        self.call_api_create_matrix()
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        }
        data = call_post("http://127.0.0.1:5000/api/playfair/decrypt", payload)
        if data is not None:
            self.ui.txt_plain_text.setText(data.get("decrypted_text", ""))
            show_info("Playfair Cipher", "Decrypted Successfully")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())

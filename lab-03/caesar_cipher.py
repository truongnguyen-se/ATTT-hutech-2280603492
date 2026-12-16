import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.caesar import Ui_MainWindow
from api_client import call_post, show_info


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/encrypt"
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        }
        data = call_post(url, payload)
        if data is not None:
            result = data.get("encrypted_message", data.get("encrypted_text", ""))
            self.ui.txt_cipher_text.setText(result)
            show_info("Caesar Cipher", "Encrypted Successfully")

    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/decrypt"
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text(),
        }
        data = call_post(url, payload)
        if data is not None:
            result = data.get("decrypted_message", data.get("decrypted_text", ""))
            self.ui.txt_plain_text.setText(result)
            show_info("Caesar Cipher", "Decrypted Successfully")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.rsa import Ui_MainWindow
from api_client import call_get, call_post, show_info, show_error


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    def call_api_gen_keys(self):
        data = call_get("http://127.0.0.1:5000/api/rsa/generate_keys")
        if data is not None:
            show_info("RSA Cipher", data["message"])

    def call_api_encrypt(self):
        payload = {
            "message": self.ui.txt_plain_text.toPlainText(),
            "key_type": "public",
        }
        data = call_post("http://127.0.0.1:5000/api/rsa/encrypt", payload)
        if data is not None:
            self.ui.txt_cipher_text.setText(data["encrypted_message"])
            show_info("RSA Cipher", "Encrypted Successfully")

    def call_api_decrypt(self):
        payload = {
            "ciphertext": self.ui.txt_cipher_text.toPlainText(),
            "key_type": "private",
        }
        data = call_post("http://127.0.0.1:5000/api/rsa/decrypt", payload)
        if data is not None:
            decrypted = data.get("decrypted_message")
            if decrypted is False:
                show_error("RSA Cipher", "Decryption failed!")
            else:
                self.ui.txt_plain_text.setText(str(decrypted))
                show_info("RSA Cipher", "Decrypted Successfully")

    def call_api_sign(self):
        payload = {"message": self.ui.txt_info.toPlainText()}
        data = call_post("http://127.0.0.1:5000/api/rsa/sign", payload)
        if data is not None:
            self.ui.txt_sign.setText(data["signature"])
            show_info("RSA Cipher", "Signed Successfully")

    def call_api_verify(self):
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_sign.toPlainText(),
        }
        data = call_post("http://127.0.0.1:5000/api/rsa/verify", payload)
        if data is not None:
            if data.get("is_verified"):
                show_info("RSA Cipher", "Verified Successfully")
            else:
                show_info("RSA Cipher", "Verified Fail")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())

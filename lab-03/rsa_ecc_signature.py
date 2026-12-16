import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.rsa_ecc_signature import Ui_MainWindow
from api_client import call_get, call_post, show_info


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # RSA digital signature handlers
        self.ui.btn_rsa_gen_keys.clicked.connect(self.call_rsa_gen_keys)
        self.ui.btn_rsa_sign.clicked.connect(self.call_rsa_sign)
        self.ui.btn_rsa_verify.clicked.connect(self.call_rsa_verify)

        # ECC digital signature handlers
        self.ui.btn_ecc_gen_keys.clicked.connect(self.call_ecc_gen_keys)
        self.ui.btn_ecc_sign.clicked.connect(self.call_ecc_sign)
        self.ui.btn_ecc_verify.clicked.connect(self.call_ecc_verify)

    def call_rsa_gen_keys(self):
        data = call_get("http://127.0.0.1:5000/api/rsa/generate_keys")
        if data is not None:
            show_info("RSA Signature", data["message"])

    def call_rsa_sign(self):
        payload = {"message": self.ui.txt_rsa_info.toPlainText()}
        data = call_post("http://127.0.0.1:5000/api/rsa/sign", payload)
        if data is not None:
            self.ui.txt_rsa_sign.setText(data["signature"])
            show_info("RSA Signature", "Signed Successfully")

    def call_rsa_verify(self):
        payload = {
            "message": self.ui.txt_rsa_info.toPlainText(),
            "signature": self.ui.txt_rsa_sign.toPlainText(),
        }
        data = call_post("http://127.0.0.1:5000/api/rsa/verify", payload)
        if data is not None:
            if data.get("is_verified"):
                show_info("RSA Signature", "Verified Successfully")
            else:
                show_info("RSA Signature", "Verified Fail")

    def call_ecc_gen_keys(self):
        data = call_get("http://127.0.0.1:5000/api/ecc/generate_keys")
        if data is not None:
            show_info("ECC Signature", data["message"])

    def call_ecc_sign(self):
        payload = {"message": self.ui.txt_ecc_info.toPlainText()}
        data = call_post("http://127.0.0.1:5000/api/ecc/sign", payload)
        if data is not None:
            self.ui.txt_ecc_sign.setText(data["signature"])
            show_info("ECC Signature", "Signed Successfully")

    def call_ecc_verify(self):
        payload = {
            "message": self.ui.txt_ecc_info.toPlainText(),
            "signature": self.ui.txt_ecc_sign.toPlainText(),
        }
        data = call_post("http://127.0.0.1:5000/api/ecc/verify", payload)
        if data is not None:
            if data.get("is_verified"):
                show_info("ECC Signature", "Verified Successfully")
            else:
                show_info("ECC Signature", "Verified Fail")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())

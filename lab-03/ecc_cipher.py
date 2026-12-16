import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from ui.ecc import Ui_MainWindow
from api_client import call_get, call_post, show_info


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    def call_api_gen_keys(self):
        data = call_get("http://127.0.0.1:5000/api/ecc/generate_keys")
        if data is not None:
            show_info("ECC Cipher", data["message"])

    def call_api_sign(self):
        payload = {"message": self.ui.txt_info.toPlainText()}
        data = call_post("http://127.0.0.1:5000/api/ecc/sign", payload)
        if data is not None:
            self.ui.txt_sign.setText(data["signature"])
            show_info("ECC Cipher", "Signed Successfully")

    def call_api_verify(self):
        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_sign.toPlainText(),
        }
        data = call_post("http://127.0.0.1:5000/api/ecc/verify", payload)
        if data is not None:
            if data.get("is_verified"):
                show_info("ECC Cipher", "Verified Successfully")
            else:
                show_info("ECC Cipher", "Verified Fail")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())

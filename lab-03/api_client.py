from PyQt5.QtWidgets import QMessageBox
import requests


def show_info(title: str, text: str):
    msg = QMessageBox()
    msg.setWindowTitle(title)
    msg.setIcon(QMessageBox.Information)
    msg.setText(text)
    msg.exec_()


def show_error(title: str, text: str):
    msg = QMessageBox()
    msg.setWindowTitle(title)
    msg.setIcon(QMessageBox.Warning)
    msg.setText(text)
    msg.exec_()


def call_get(url: str):
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        show_error("API Error", f"HTTP {response.status_code}: {response.text}")
    except requests.exceptions.RequestException as exc:
        show_error("Connection Error", f"Cannot connect to API:\n{exc}")
    return None


def call_post(url: str, payload: dict):
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            return response.json()
        show_error("API Error", f"HTTP {response.status_code}: {response.text}")
    except requests.exceptions.RequestException as exc:
        show_error("Connection Error", f"Cannot connect to API:\n{exc}")
    return None

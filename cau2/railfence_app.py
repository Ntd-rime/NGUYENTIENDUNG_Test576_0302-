import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox

from ui.railfence import Ui_MainWindow
from Rail_Fence.railfence_cipher import RailFenceCipher


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.cipher = RailFenceCipher()

        # connect button
        self.ui.btn_encrypt.clicked.connect(self.handle_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.handle_decrypt)

    # ===== Encrypt =====
    def handle_encrypt(self):
        try:
            plain = self.ui.plain_txt.toPlainText()
            key = int(self.ui.key_txt.toPlainText())

            if key < 2:
                self.show_message("Key phải >= 2")
                return

            result = self.cipher.rail_fence_encrypt(plain, key)
            self.ui.cipher_txt.setPlainText(result)

            self.show_message("Encrypt thành công")

        except Exception as e:
            self.show_message("Lỗi: " + str(e))

    # ===== Decrypt =====
    def handle_decrypt(self):
        try:
            cipher_text = self.ui.cipher_txt.toPlainText()
            key = int(self.ui.key_txt.toPlainText())

            if key < 2:
                self.show_message("Key phải >= 2")
                return

            result = self.cipher.rail_fence_decrypt(cipher_text, key)
            self.ui.plain_txt.setPlainText(result)

            self.show_message("Decrypt thành công")

        except Exception as e:
            self.show_message("Lỗi: " + str(e))

    # ===== Message Box =====
    def show_message(self, text):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Information)
        msg.setText(text)
        msg.exec_()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtCore import *
import sys
import bcrypt
from sqlalchemy.orm import Session
from models import User, engine, SessionLocal

class LoginForm(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Вход в систему")
        self.initUI()

    def initUI(self):
        layout = QFormLayout()

        self.emailInput = QLineEdit()
        self.passwordInput = QLineEdit(echoMode=QLineEdit.Password)

        layout.addRow("E-mail:", self.emailInput)
        layout.addRow("Пароль:", self.passwordInput)

        buttonLogin = QPushButton("Войти")
        buttonLogin.clicked.connect(self.loginUser)
        layout.addRow(buttonLogin)

        self.setLayout(layout)

    def loginUser(self):
        email = self.emailInput.text().strip()
        password = self.passwordInput.text().strip()

        if len(email) == 0 or len(password) == 0:
            QMessageBox.warning(self, "Ошибка", "Необходимо заполнить оба поля!")
            return

        session = SessionLocal()
        user = session.query(User).filter_by(email=email).first()

        if not user:
            QMessageBox.warning(self, "Ошибка", "Пользователь с указанным E-mail не найден!")
            return

        if not bcrypt.checkpw(password.encode('utf-8'), user.password_hash.encode()):
            QMessageBox.warning(self, "Ошибка", "Неверный пароль!")
            return

        QMessageBox.information(self, "Успех", f"Вход выполнен успешно!\nДобро пожаловать, {user.first_name} {user.last_name}")
        self.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = LoginForm()
    form.show()
    sys.exit(app.exec())
from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtCore import *
import sys
import bcrypt
from sqlalchemy.orm import Session
from models.user_model import User  
from database.db_setup import SessionLocal  

class LoginForm(QDialog):
    user_logged_in = pyqtSignal(int)  

    def __init__(self, parent=None, controller=None):
        super().__init__(parent)
        self.controller = controller  # принимаем контроллер
        self.setWindowTitle("Вход в систему")
        self.initUI()

    def initUI(self):
        layout = QFormLayout()

        self.emailInput = QLineEdit()
        self.passwordInput = QLineEdit()
        self.passwordInput.setEchoMode(QLineEdit.EchoMode.Password)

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

        self.user_logged_in.emit(user.id)
        QMessageBox.information(self, "Успех", f"Вход выполнен успешно!\nДобро пожаловать, {user.first_name} {user.last_name}")
        self.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = LoginForm()
    form.show()
    sys.exit(app.exec())
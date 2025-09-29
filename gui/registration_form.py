from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtCore import *
import sys
import bcrypt
from sqlalchemy.orm import Session
from utils.validation import validate_email, validate_phone 
from models import Base, User, engine, SessionLocal

class RegistrationForm(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Регистрация пользователя")
        self.initUI()

    def initUI(self):
        layout = QFormLayout()

        self.firstNameInput = QLineEdit()
        self.lastNameInput = QLineEdit()
        self.emailInput = QLineEdit()
        self.passwordInput = QLineEdit(echoMode=QLineEdit.Password)
        self.confirmPasswordInput = QLineEdit(echoMode=QLineEdit.Password)
        self.phoneNumberInput = QLineEdit()

        layout.addRow("Имя:", self.firstNameInput)
        layout.addRow("Фамилия:", self.lastNameInput)
        layout.addRow("E-mail:", self.emailInput)
        layout.addRow("Пароль:", self.passwordInput)
        layout.addRow("Подтверждение пароля:", self.confirmPasswordInput)
        layout.addRow("Телефон:", self.phoneNumberInput)

        buttonRegister = QPushButton("Зарегистрироваться")
        buttonRegister.clicked.connect(self.registerUser)
        layout.addRow(buttonRegister)

        self.setLayout(layout)

    def registerUser(self):
        firstName = self.firstNameInput.text().strip()
        lastName = self.lastNameInput.text().strip()
        email = self.emailInput.text().strip()
        password = self.passwordInput.text().strip()
        confirmPassword = self.confirmPasswordInput.text().strip()
        phoneNumber = self.phoneNumberInput.text().strip()

        errors = []

        if len(firstName) == 0 or len(lastName) == 0 or len(email) == 0 or len(password) == 0 or len(confirmPassword) == 0 or len(phoneNumber) == 0:
            errors.append("Все поля должны быть заполнены!")

        if not validate_email(email):
            errors.append("Некорректный адрес электронной почты!")

        if password != confirmPassword:
            errors.append("Пароли не совпадают!")

        if not validate_phone(phoneNumber):
            errors.append("Некорректный номер телефона!")

        if errors:
            error_message = "\n".join(errors)
            QMessageBox.warning(self, "Ошибка", error_message)
            return

        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)

        session = SessionLocal()

        existing_user = session.query(User).filter_by(email=email).first()
        if existing_user:
            QMessageBox.warning(self, "Ошибка", "Пользователь с таким E-mail уже существует!")
            return

        new_user = User(
            first_name=firstName,
            last_name=lastName,
            email=email,
            password_hash=hashed_password.decode('utf-8'),
            phone_number=phoneNumber
        )

        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        QMessageBox.information(self, "Регистрация успешна", "Поздравляем! Ваш аккаунт создан.")
        self.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = RegistrationForm()
    form.show()
    sys.exit(app.exec())
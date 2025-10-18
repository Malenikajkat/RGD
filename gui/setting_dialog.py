from PyQt6.QtWidgets import *
import json

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super(SettingsDialog, self).__init__(parent)
        self.setWindowTitle("Настройки")
        self.setMinimumSize(400, 300)
        main_layout = QVBoxLayout()

        title_label = QLabel("Основные настройки")
        title_label.setStyleSheet("font-weight: bold; font-size: 16px;")
        main_layout.addWidget(title_label)
        password_group = QVBoxLayout()

        old_password_label = QLabel("Текущий пароль:")
        self.old_password_field = QLineEdit()
        self.old_password_field.setEchoMode(QLineEdit.EchoMode.Password)
        
        new_password_label = QLabel("Новый пароль:")
        self.new_password_field = QLineEdit()
        self.new_password_field.setEchoMode(QLineEdit.EchoMode.Password)
        
        confirm_new_password_label = QLabel("Подтвердите новый пароль:")
        self.confirm_new_password_field = QLineEdit()
        self.confirm_new_password_field.setEchoMode(QLineEdit.EchoMode.Password)

        password_group.addWidget(old_password_label)
        password_group.addWidget(self.old_password_field)
        password_group.addWidget(new_password_label)
        password_group.addWidget(self.new_password_field)
        password_group.addWidget(confirm_new_password_label)
        password_group.addWidget(self.confirm_new_password_field)

        self.notifications_checkbox = QCheckBox("Получать уведомления")
        main_layout.addLayout(password_group)
        main_layout.addWidget(self.notifications_checkbox)

        save_button = QPushButton("Сохранить")
        save_button.clicked.connect(self.save_settings)
        main_layout.addWidget(save_button)
        
        self.setLayout(main_layout)
    
    def load_settings(self):
        """Загружает текущие настройки из settings.json"""
        with open('settings.json', 'r') as file:
            data = json.load(file)
            current_password = data.get('password')
            notifications_enabled = data.get('notifications_enabled')
        return current_password, notifications_enabled

    def save_settings(self):
        """Сохраняет новые настройки в settings.json"""
        old_pass = self.old_password_field.text()
        new_pass = self.new_password_field.text()
        confirmed_pass = self.confirm_new_password_field.text()
        notifications_enabled = self.notifications_checkbox.isChecked()

        if not old_pass or not new_pass or not confirmed_pass:
            message = "Все поля обязательны!"
        elif new_pass != confirmed_pass:
            message = "Пароли не совпадают!"
        else:
            current_password, _ = self.load_settings()

            if old_pass != current_password:
                message = "Неправильный текущий пароль!"
            else:
                with open('settings.json', 'w') as file:
                    data = {"password": new_pass, "notifications_enabled": notifications_enabled}
                    json.dump(data, file)
                
                message = "Настройки успешно сохранены."

        QMessageBox.information(self, "Результат", message)
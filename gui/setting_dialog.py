from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QCheckBox

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super(SettingsDialog, self).__init__(parent)
        self.setWindowTitle("Настройки")
        self.setMinimumSize(400, 300)

        layout = QVBoxLayout()

        # Название раздела настроек
        label_title = QLabel("Основные настройки")
        label_title.setStyleSheet("font-weight: bold; font-size: 16px;")
        layout.addWidget(label_title)

        # Форма для изменения пароля
        password_group = QHBoxLayout()
        old_password_label = QLabel("Текущий пароль:")
        new_password_label = QLabel("Новый пароль:")
        confirm_new_password_label = QLabel("Подтвердите новый пароль:")

        self.old_password_field = QLineEdit()
        self.new_password_field = QLineEdit()
        self.confirm_new_password_field = QLineEdit()

        password_group.addWidget(old_password_label)
        password_group.addWidget(new_password_label)
        password_group.addWidget(confirm_new_password_label)

        layout.addLayout(password_group)

        # Опции уведомлений
        checkbox_notifications = QCheckBox("Получать уведомления")
        layout.addWidget(checkbox_notifications)

        # Кнопка сохранения настроек
        save_button = QPushButton("Сохранить")
        save_button.clicked.connect(self.save_settings)
        layout.addWidget(save_button)

        self.setLayout(layout)

    def save_settings(self):
        # Тут можно реализовать сохранение настроек
        print("Настройки сохранены!")
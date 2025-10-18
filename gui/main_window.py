from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon
from gui.ui_main_window import Ui_MainWindow
from gui.order_form import OrderForm
from gui.schedule_viewer import ScheduleViewer
from gui.ticket_list_widget import TicketListWidget
from gui.registration_form import RegistrationForm
from gui.login_form import LoginForm
from gui.setting_dialog import SettingsDialog
from database.db_connector import DatabaseConnector
from controllers.ticket_controller import TicketController
from controllers.user_controller import UserController
import os

class MainWindow(QMainWindow):
    def __init__(self, db_connector: DatabaseConnector):
        super().__init__()
        self.db_connector = db_connector
        self.ticket_controller = TicketController(db_connector)
        self.user_controller = UserController(db_connector)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        central_widget = QWidget()
        self.layout = QVBoxLayout(central_widget)  
        self.setCentralWidget(central_widget)

        self.title_label = QLabel("Система бронирования билетов")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("font-size: 24pt; color: navy;")
        self.layout.addWidget(self.title_label)

        self.tab_widget = QTabWidget()
        self.tab_widget.addTab(OrderForm(controller=self.ticket_controller), "Оформление заказа")
        self.tab_widget.addTab(ScheduleViewer(controller=self.ticket_controller), "Просмотр расписания")
        self.tab_widget.addTab(TicketListWidget(controller=self.ticket_controller), "История билетов")
        self.tab_widget.addTab(LoginForm(controller=self.user_controller), "Авторизация")
        self.tab_widget.addTab(RegistrationForm(controller=self.user_controller), "Регистрация")
        self.tab_widget.setCurrentIndex(0)  

        right_panel_buttons = QVBoxLayout()
        self.login_button = QPushButton("Войти")
        self.register_button = QPushButton("Зарегистрироваться")
        self.logout_button = QPushButton("Выйти")
        self.help_button = QPushButton("Справка")
        self.settings_button = QPushButton("Настройки")  

        self.login_button.clicked.connect(self.open_login_form)
        self.register_button.clicked.connect(self.open_registration_form)
        self.logout_button.clicked.connect(self.logout_user)
        self.help_button.clicked.connect(self.show_help)
        self.settings_button.clicked.connect(self.open_settings_dialog)  

        right_panel_buttons.addWidget(self.settings_button)

        right_panel_buttons.addWidget(self.login_button)
        right_panel_buttons.addWidget(self.register_button)
        right_panel_buttons.addWidget(self.logout_button)
        right_panel_buttons.addWidget(self.help_button)

        button_panel = QWidget()
        button_panel.setFixedWidth(200)
        button_panel.setLayout(right_panel_buttons)
        button_panel.setStyleSheet("background-color: lightgray;")

        left_right_layout = QHBoxLayout()
        left_right_layout.addWidget(self.tab_widget)
        left_right_layout.addWidget(button_panel)

        self.layout.addLayout(left_right_layout)
        self.current_user = None
        self.update_ui_state()

    def open_login_form(self):
        login_form = LoginForm(parent=self, controller=self.user_controller)
        login_form.user_logged_in.connect(self.on_user_logged_in)  
        login_form.show()

    def open_registration_form(self):
        registration_form = RegistrationForm(parent=self, controller=self.user_controller)
        registration_form.show()

    def on_user_logged_in(self, user_id):
        self.current_user = {"id": user_id}
        self.update_ui_state()

    def logout_user(self):
        self.current_user = None
        self.update_ui_state()  

    def update_ui_state(self):
        if self.current_user:
            self.title_label.setText(f"Приветствуем вас, {self.current_user['id']}")  
            self.login_button.hide()
            self.register_button.hide()
            self.logout_button.show()
            self.help_button.show()
        else:
            self.title_label.setText("Система бронирования билетов")
            self.login_button.show()
            self.register_button.show()
            self.logout_button.hide()
            self.help_button.hide()

    def show_help(self):
        help_message = (
            "Справочное руководство по работе с программой.\n\n"
            "- Для оформления билета зайдите во вкладку 'Оформление заказа'.\n"
            "- Посмотреть расписание можно во вкладке 'Просмотр расписания'.\n"
            "- Ваша история заказов доступна во вкладке 'История билетов'."
        )
        QMessageBox.information(self, "Справка", help_message)

    def open_settings_dialog(self):
        """
        Метод открывает окно настроек
        """
        dialog = SettingsDialog(parent=self)
        dialog.show()

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self, "Подтверждение выхода",
            "Вы действительно хотите выйти?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()
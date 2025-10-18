from PyQt6.QtWidgets import QMainWindow, QPushButton, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QMessageBox, QLabel, QTabWidget, QLineEdit, QTreeWidget, QTreeWidgetItem, QHeaderView
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon
from gui.ui_main_window import Ui_MainWindow
from gui.order_form import OrderForm
from gui.schedule_viewer import ScheduleViewer
from gui.ticket_list_widget import TicketListWidget
from gui.registration_form import RegistrationForm
from gui.login_form import LoginForm
from database.db_connector import DatabaseConnector
from controllers.ticket_controller import TicketController
from controllers.user_controller import UserController
import os

class MainWindow(QMainWindow):
    def __init__(self, db_connector: DatabaseConnector):
        super().__init__()
        self.db_connector = db_connector
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        central_widget = QWidget()
        self.layout = QVBoxLayout(central_widget)  
        self.setCentralWidget(central_widget)

        header_layout = QHBoxLayout()
        tabs_and_labels = QHBoxLayout()  
        buttons_right_side = QHBoxLayout()  

        self.tab_widget = QTabWidget()
        self.tab_widget.addTab(OrderForm(), "Заказ")
        self.tab_widget.addTab(ScheduleViewer(), "Расписание")
        self.tab_widget.addTab(LoginForm(), "Справочная информация")
        tabs_and_labels.addWidget(self.tab_widget)

        self.login_button = QPushButton("Вход")
        self.register_button = QPushButton("Регистрация")
        self.logout_button = QPushButton("Выход")
        buttons_right_side.addWidget(self.login_button)
        buttons_right_side.addWidget(self.register_button)
        buttons_right_side.addWidget(self.logout_button)

        self.login_button.clicked.connect(self.open_login_form)
        self.register_button.clicked.connect(self.open_registration_form)
        self.logout_button.clicked.connect(self.logout_user)  

        header_layout.addLayout(tabs_and_labels)
        header_layout.addStretch(1)  
        header_layout.addLayout(buttons_right_side)

        self.title_label = QLabel("Система бронирования билетов")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("font-size: 24pt;")

        self.layout.addLayout(header_layout)
        self.layout.addWidget(self.title_label)

        self.current_user = None
        self.update_ui_state()

    def open_login_form(self):
        login_form = LoginForm(parent=self)
        login_form.user_logged_in.connect(self.on_user_logged_in)  
        login_form.show()

    def open_registration_form(self):
        registration_form = RegistrationForm(parent=self)
        registration_form.show()

    def on_user_logged_in(self, user_id):
        self.current_user = {"id": user_id}
        self.update_ui_state()

    def logout_user(self):
        self.current_user = None
        self.update_ui_state()  

    def update_ui_state(self):
        if self.current_user:
            self.title_label.hide()
            self.tab_widget.show()
            self.login_button.hide()
            self.register_button.hide()
            self.logout_button.show()
        else:
            self.title_label.show()
            self.tab_widget.hide()
            self.login_button.show()
            self.register_button.show()
            self.logout_button.hide()

    def show_orders(self):
        form = OrderForm(parent=self)
        form.show()

    def show_schedule(self):
        viewer = ScheduleViewer(parent=self)
        viewer.resize(600, 400)  
        viewer.move(100, 100)    
        viewer.show()

    def show_help(self):
        help_message = (
            "Справочное руководство по работе с программой.\n\n"
            "- Оформление заказа: перейдите во вкладку 'Заказ' и нажмите 'Оформить заказ'.\n"
            "- Просмотр расписания: откройте вкладку 'Расписание'.\n"
            "- История билетов: посмотрите историю покупок во вкладке 'История билетов'."
        )
        QMessageBox.information(self, "Помощь", help_message)
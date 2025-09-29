from PyQt6.QtWidgets import QMainWindow, QPushButton, QWidget, QVBoxLayout, QMessageBox, QLabel, QTabWidget
from .ui_main_window import Ui_MainWindow
from .order_form import OrderForm  
from .schedule_viewer import ScheduleViewer 
from .ticket_list_widget import TicketListWidget 
from .registration_form import RegistrationForm
from .login_form import LoginForm
from database.db_connector import DatabaseConnector
from controllers.ticket_controller import TicketController  
from controllers.user_controller import UserController 

class MainWindow(QMainWindow):
    def __init__(self, db_connector: DatabaseConnector):
        super().__init__()
        self.db_connector = db_connector  
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        self.setCentralWidget(central_widget)

        self.user_status_label = QLabel("")
        layout.addWidget(self.user_status_label)

        tab_widget = QTabWidget()
        layout.addWidget(tab_widget)

        tab_order = QWidget()
        tab_order_layout = QVBoxLayout(tab_order)
        self.order_button = QPushButton('Оформить заказ')
        self.order_button.setEnabled(False)  
        self.order_button.clicked.connect(self.show_orders)
        tab_order_layout.addWidget(self.order_button)
        tab_widget.addTab(tab_order, "Заказ")

        tab_schedule = QWidget()
        tab_schedule_layout = QVBoxLayout(tab_schedule)
        self.schedule_viewer = ScheduleViewer(parent=self)
        tab_schedule_layout.addWidget(self.schedule_viewer)
        tab_widget.addTab(tab_schedule, "Расписание")

        tab_history = QWidget()
        tab_history_layout = QVBoxLayout(tab_history)
        self.tickets_widget = TicketListWidget(parent=self, controller=TicketController(db_connector))
        tab_history_layout.addWidget(self.tickets_widget)
        tab_widget.addTab(tab_history, "История билетов")

        self.login_button = QPushButton('Войти')
        self.register_button = QPushButton('Зарегистрироваться')
        self.logout_button = QPushButton('Выйти')  
        self.logout_button.setEnabled(False)  

        self.login_button.clicked.connect(self.open_login_form)
        self.register_button.clicked.connect(self.open_registration_form)
        self.logout_button.clicked.connect(self.logout_user)

        layout.addWidget(self.login_button)
        layout.addWidget(self.register_button)
        layout.addWidget(self.logout_button)

        self.current_user = None
        self.update_ui_state()

    def open_login_form(self):
        """Открывает форму входа."""
        login_form = LoginForm(parent=self)
        login_form.user_logged_in.connect(self.on_user_logged_in)  
        login_form.show()

    def open_registration_form(self):
        """Открывает форму регистрации."""
        registration_form = RegistrationForm(parent=self)
        registration_form.show()

    def on_user_logged_in(self, user_id):
        """Обработчик события удачного входа пользователя."""
        self.current_user = {"id": user_id}
        self.update_ui_state()

    def logout_user(self):
        """Обрабатывает выход пользователя из системы."""
        self.current_user = None
        self.update_ui_state()

    def update_ui_state(self):
        """Обновляет UI в зависимости от состояния пользователя."""
        if self.current_user:
            self.user_status_label.setText(f"Авторизован как: {self.current_user['id']}")
            self.order_button.setEnabled(True)
            self.logout_button.setEnabled(True)
        else:
            self.user_status_label.setText("Вы не вошли в систему.")
            self.order_button.setEnabled(False)
            self.logout_button.setEnabled(False)

    def show_orders(self):
        """Открывает форму оформления заказа."""
        form = OrderForm(parent=self)
        form.show()

    def show_schedule(self):
        """Открывает просмотр расписания поездов."""
        viewer = ScheduleViewer(parent=self)
        viewer.resize(600, 400)  
        viewer.move(100, 100)    
        viewer.show()

    def show_help(self):
        """Открывает справочную информацию."""
        help_message = (
            "Справочное руководство по работе с программой.\n\n"
            "- Оформление заказа: перейдите во вкладку 'Заказ' и нажмите 'Оформить заказ'.\n"
            "- Просмотр расписания: откройте вкладку 'Расписание'.\n"
            "- История билетов: посмотрите историю покупок во вкладке 'История билетов'."
        )
        QMessageBox.information(self, "Помощь", help_message)
from PyQt6.QtWidgets import QMainWindow, QPushButton, QWidget, QVBoxLayout, QMessageBox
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

        login_button = QPushButton('Войти')
        register_button = QPushButton('Зарегистрироваться')

        login_button.clicked.connect(self.open_login_form)
        register_button.clicked.connect(self.open_registration_form)

        layout.addWidget(login_button)
        layout.addWidget(register_button)

        self.ticket_controller = TicketController(db_connector=db_connector) 
        self.user_controller = UserController(db_connector=db_connector)  
        self.tickets_widget = TicketListWidget(parent=self, controller=self.ticket_controller)  
        layout.addWidget(self.tickets_widget)  
        if not self.ticket_controller:
            print("Ошибка: контроллер билетов не создан.")
            
        self.current_user = {"id": 1}  
        self.tickets_widget.current_user = self.current_user

        print("Инициализация завершилась успешно.")

        self.ui.btn_orders.triggered.connect(self.show_orders)
        self.ui.btn_schedule.triggered.connect(self.show_schedule)
        self.ui.btn_help.triggered.connect(self.show_help)

    def open_login_form(self):
        """Открывает форму входа."""
        login_form = LoginForm(parent=self)
        login_form.show()

    def open_registration_form(self):
        """Открывает форму регистрации."""
        registration_form = RegistrationForm(parent=self)
        registration_form.show()

    def show_orders(self):
        """Открывает форму оформления заказа"""
        form = OrderForm(parent=self)
        form.show()

    def show_schedule(self):
        """Открывает просмотр расписания поездов"""
        viewer = ScheduleViewer(parent=self)
        viewer.resize(600, 400)  
        viewer.move(100, 100)    
        viewer.show()

    def show_help(self):
        """Открывает справочную информацию"""
        help_message = (
            "Справочное руководство по работе с программой.\n\n"
            "- Оформление заказа: нажмите \"Заказать билет\", чтобы оформить новый заказ.\n"
            "- Просмотр расписания: нажмите \"Расписание\", чтобы увидеть расписание поездов.\n"
            "- Профиль пользователя: здесь можно просмотреть свои личные данные."
        )
        QMessageBox.information(self, "Помощь", help_message)

    def set_current_user(self, user_id: int):
        """
        Устанавливает текущего активного пользователя в приложении.
        :param user_id: ID пользователя
        """
        self.current_user = {"id": user_id}
        self.tickets_widget.current_user = self.current_user
        print(f"Текущий пользователь сменился на ID {user_id}")
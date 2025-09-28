from PyQt6.QtWidgets import QMainWindow
from .ui_main_window import Ui_MainWindow
from .order_form import OrderForm  
from .schedule_viewer import ScheduleViewer 
from .ticket_list_widget import TicketListWidget 
from database.db_connector import DatabaseConnector
from controllers.ticket_controller import TicketController  


class MainWindow(QMainWindow):
    def __init__(self, db_connector: DatabaseConnector):
        super().__init__()
        self.db_connector = db_connector  
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ticket_controller = TicketController(db_connector=db_connector) 
        self.tickets_widget = TicketListWidget(parent=self, controller=self.ticket_controller)  
        self.ui.horizontalLayout.addWidget(self.tickets_widget)  
        if not self.ticket_controller:
            print("Ошибка: контроллер билетов не создан.")

        self.current_user = {"id": 1}  
        self.tickets_widget.current_user = self.current_user

        print("Инициализация завершилась успешно.")
        
        self.ui.btn_orders.triggered.connect(self.show_orders)
        self.ui.btn_schedule.triggered.connect(self.show_schedule)
        self.ui.btn_help.triggered.connect(self.show_help)

    def show_orders(self):
        """Переход к форме заказа билетов."""
        form = OrderForm(parent=self)
        form.show()

    def show_schedule(self):
        """Переход к отдельной форме просмотра расписания поездов."""
        viewer = ScheduleViewer(parent=self)
        viewer.resize(600, 400)  
        viewer.move(100, 100)    
        viewer.show()

    def show_help(self):
        pass
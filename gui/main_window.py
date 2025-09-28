from PyQt6.QtWidgets import QMainWindow
from .ui_main_window import Ui_MainWindow
from .order_form import OrderForm  
from .schedule_viewer import ScheduleViewer 
from database.db_connector import DatabaseConnector
from controllers.schedule_controller import ScheduleController

class MainWindow(QMainWindow):
    def __init__(self, db_connector: DatabaseConnector):
        super().__init__()
        self.db_connector = db_connector  
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.controller = ScheduleController()

        self.ui.btn_orders.triggered.connect(self.show_orders)
        self.ui.btn_schedule.triggered.connect(self.show_schedule)
        self.ui.btn_help.triggered.connect(self.show_help)
    
    def show_orders(self):
        """Переходим к форме заказа билетов."""
        form = OrderForm(parent=self)
        form.show()
    
    def show_schedule(self):
        """Переходим к форме просмотра расписания поездов."""
        viewer = ScheduleViewer(parent=self)
        viewer.resize(600, 400)  
        viewer.move(100, 100)    
        viewer.show()
    
    def show_help(self):
        pass
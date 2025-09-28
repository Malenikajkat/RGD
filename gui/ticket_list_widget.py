from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QListWidget, QHBoxLayout, QMessageBox
from PyQt6.QtCore import Qt
from controllers.ticket_controller import TicketController

class TicketListWidget(QWidget):
    def __init__(self, parent=None, controller=None):
        super().__init__(parent)
        self.controller = controller  
        self.list_widget = QListWidget()  
        self.edit_button = QPushButton("Редактировать")
        self.cancel_button = QPushButton("Отменить бронь")

        layout = QVBoxLayout()
        button_layout = QHBoxLayout()
        
        button_layout.addWidget(self.edit_button)
        button_layout.addWidget(self.cancel_button)
        
        layout.addWidget(self.list_widget)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
        self.edit_button.clicked.connect(self.on_edit_clicked)
        self.cancel_button.clicked.connect(self.on_cancel_clicked)

        self.load_tickets()

    def load_tickets(self):
        """
        Метод для загрузки билетов из контроллера и отображения их в QListWidget.
        """
        tickets = self.controller.load_user_tickets(user_id=1) 
        self.list_widget.clear() 
        for ticket in tickets:
            item_text = f"{ticket['train_id']} ({ticket['departure_station']} → {ticket['arrival_station']}) [{ticket['seat_number']}]"
            self.list_widget.addItem(item_text)

    def on_edit_clicked(self):
        selected_items = self.list_widget.selectedItems()
        if len(selected_items) > 0:
            ticket_info = selected_items[0].text()  
            print("Открытие окна редактирования...")
        else:
            QMessageBox.warning(self, "Предупреждение", "Выберите билет для редактирования!")

    def on_cancel_clicked(self):
        selected_items = self.list_widget.selectedItems()
        if len(selected_items) > 0:
            ticket_info = selected_items[0].text()  
            answer = QMessageBox.question(
                self, "Подтверждение",
                f"Уверены, что хотите отменить бронь билета '{ticket_info}'?",
                QMessageBox.Yes | QMessageBox.No
            )
            if answer == QMessageBox.Yes:
                ticket_id = self.extract_ticket_id_from_item(selected_items[0])
                self.controller.cancel_ticket(ticket_id)
                self.load_tickets()  
        else:
            QMessageBox.warning(self, "Предупреждение", "Выберите билет для отмены!")

    def extract_ticket_id_from_item(self, item):
        """
        Функция для извлечения уникального идентификатора билета из строки отображаемого элемента.
        """
        text = item.text()
        start_idx = text.find("[") + 1
        end_idx = text.find("]")
        ticket_id_str = text[start_idx:end_idx]
        try:
            return int(ticket_id_str)
        except ValueError:
            raise Exception("Невозможно извлечь идентификатор билета.")
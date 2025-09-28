from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QListWidget, QHBoxLayout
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
        Загрузка билетов из контроллера и отображение их в QListWidget.
        """
        current_user_id = getattr(self.parent(), 'current_user', {}).get('id')
        if not current_user_id:
            print("Пользователь не определён. Билет загружен не будет.")
            return

        tickets = self.controller.load_user_tickets(current_user_id)
        self.list_widget.clear()
        self._tickets_map = {}

        for idx, ticket in enumerate(tickets):
            item_text = f"{ticket['train_id']} ({ticket['departure_station']} → {ticket['arrival_station']}) [{ticket['seat_number']}]"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, ticket['id'])
            self.list_widget.addItem(item)
            self._tickets_map[item.data(Qt.UserRole)] = ticket

    def on_edit_clicked(self):
        """
        Обработка клика кнопки "Редактировать".
        """
        selected_item = self.list_widget.currentItem()
        if selected_item:
            ticket_id = selected_item.data(Qt.UserRole)
            ticket = self._tickets_map.get(ticket_id)
            if ticket:
                print(f"Открываем окно редактирования билета с ID {ticket_id}")
            else:
                print("Билет не найден.")
        else:
            print("Выберите билет для редактирования!")

    def on_cancel_clicked(self):
        """
        Обработка клика кнопки "Отменить бронирование".
        """
        selected_item = self.list_widget.currentItem()
        if selected_item:
            ticket_id = selected_item.data(Qt.UserRole)
            ticket = self._tickets_map.get(ticket_id)
            if ticket:
                print(f"Запущено удаление билета с ID {ticket_id}")
            else:
                print("Билет не найден.")
        else:
            print("Выберите билет для удаления!")
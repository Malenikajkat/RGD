from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from controllers.ticket_controller import TicketController
from .edit_order_form import EditOrderForm  # импортируем форму редактирования
from .cancel_order_form import CancelOrderForm  # импортируем форму отмены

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
        if self.controller is not None:
            tickets = self.controller.load_tickets()
            if len(tickets) > 0:
                print("Количество билетов:", len(tickets))
                for ticket in tickets:
                    print(f"Тикет: {ticket}")
            else:
                print("Нет билетов в базе данных.")
                
            self.list_widget.clear()
            self._tickets_map = {}
            
            for idx, ticket in enumerate(tickets):
                # Формат строки отображаемого элемента списка
                item_text = f"""
                ID: {ticket['id']}
                Фамилия пассажира: {ticket['passenger_surname']}, Имя: {ticket['passenger_name']},
                Пол: {ticket['passenger_gender']}, Дата рождения: {ticket['passenger_birthday']},
                Серия документа: {ticket['document_series']}, Номер документа: {ticket['document_number']},
                Поезд: {ticket['train_id']}, Вагон: {ticket['carriage_id']}, Место: {ticket['place_id']},
                Привилегии: {ticket['privilege']}, Страховка: {ticket['insurance']},
                Базовая стоимость: {ticket['base_fare']}, НДС ставка: {ticket['vat_rate']}, Итоговая цена: {ticket['final_price']}
                """
                item = QListWidgetItem(item_text.strip())
                item.setData(Qt.ItemDataRole.UserRole, ticket['id'])
                self.list_widget.addItem(item)
                self._tickets_map[ticket['id']] = ticket
                
            # Принудительное обновление интерфейса
            self.list_widget.update()
        else:
            print("Контроллер не настроен.")

    def on_edit_clicked(self):
        selected_item = self.list_widget.currentItem()
        if selected_item:
            ticket_id = selected_item.data(Qt.ItemDataRole.UserRole)
            ticket = self._tickets_map.get(ticket_id)
            if ticket:
                # Открытие формы редактирования
                edit_form = EditOrderForm(self, controller=self.controller, ticket_id=ticket_id)
                edit_form.exec()
            else:
                print("Билет не найден.")
        else:
            print("Выберите билет для редактирования!")

    def on_cancel_clicked(self):
        selected_item = self.list_widget.currentItem()
        if selected_item:
            ticket_id = selected_item.data(Qt.ItemDataRole.UserRole)
            ticket = self._tickets_map.get(ticket_id)
            if ticket:
                # Открытие формы отмены
                cancel_form = CancelOrderForm(self, controller=self.controller, ticket_id=ticket_id)
                cancel_form.exec()
            else:
                print("Билет не найден.")
        else:
            print("Выберите билет для удаления!")
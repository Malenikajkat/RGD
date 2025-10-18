from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QTableWidget, QTableWidgetItem, QDateTimeEdit, QFrame, QCalendarWidget
from PyQt6.QtCore import Qt
from controllers.schedule_controller import ScheduleController

class ScheduleViewer(QWidget):
    def __init__(self, parent=None, controller=None):
        super(ScheduleViewer, self).__init__(parent)
        self.controller = controller
        self.initUI()
        self.schedule_controller = ScheduleController()

    def initUI(self):
        layout = QVBoxLayout()
        self.setLayout(layout)

        top_panel = QHBoxLayout()
        title_label = QLabel("Расписание поездов", alignment=Qt.AlignmentFlag.AlignCenter)
        close_button = QPushButton("Закрыть")
        close_button.clicked.connect(self.close)
        top_panel.addStretch()
        top_panel.addWidget(title_label)
        top_panel.addStretch()
        top_panel.addWidget(close_button)
        layout.addLayout(top_panel)

        search_panel = QHBoxLayout()
        from_label = QLabel("Откуда:", alignment=Qt.AlignmentFlag.AlignRight)
        self.from_field = QLineEdit()
        to_label = QLabel("Куда:", alignment=Qt.AlignmentFlag.AlignLeft)
        self.to_field = QLineEdit()
        swap_button = QPushButton("<->")
        swap_button.clicked.connect(self.swap_fields)
        date_label = QLabel("Дата отправления:", alignment=Qt.AlignmentFlag.AlignCenter)
        self.date_edit = QDateTimeEdit()
        self.date_edit.setDisplayFormat("yyyy-MM-dd")
        self.date_edit.setCalendarPopup(True)
        search_button = QPushButton("Поиск")
        search_button.clicked.connect(self.fetch_schedule)

        search_panel.addWidget(from_label)
        search_panel.addWidget(self.from_field)
        search_panel.addWidget(swap_button)
        search_panel.addWidget(to_label)
        search_panel.addWidget(self.to_field)
        search_panel.addWidget(date_label)
        search_panel.addWidget(self.date_edit)
        search_panel.addWidget(search_button)
        layout.addLayout(search_panel)

        self.schedule_table = QTableWidget()
        layout.addWidget(self.schedule_table)

    def swap_fields(self):
        """Меняет местами поля 'Откуда' и 'Куда'."""
        temp_from = self.from_field.text()
        self.from_field.setText(self.to_field.text())
        self.to_field.setText(temp_from)
       

        
    def fetch_schedule(self):
        """Выполняет поиск расписания по введённым данным."""
        origin = self.from_field.text().strip()
        destination = self.to_field.text().strip()
        selected_date = self.date_edit.dateTime().toString(Qt.DateFormat.ISODate)

        if not origin or not destination:
            print("Необходимо заполнить поля 'Откуда' и 'Куда'.")
            return

        print(f"Происходит поиск поездов из '{origin}' в '{destination}', дата отправления: {selected_date}.")
        departures = self.schedule_controller.fetch_train_departures(origin, destination, selected_date)
        print(f"Количество поездов найдено: {len(departures)}")  # Добавлен временный лог
        self.update_schedule(departures)

    
    def update_schedule(self, departures):
        """Обновляет таблицу расписания."""
        self.schedule_table.clearContents()
        headers = ["Номер поезда", "Маршрут", "Отправление", "Прибытие"]
        self.schedule_table.setColumnCount(len(headers))
        self.schedule_table.setHorizontalHeaderLabels(headers)

        rows = []
        for dep in departures:
            row_data = [
                dep.number,
                f"{dep.route[0]} → {dep.route[-1]}",
                dep.departure_time.strftime("%Y-%m-%d %H:%M"),
                dep.arrival_time.strftime("%Y-%m-%d %H:%M")
            ]
            rows.append(row_data)

        self.schedule_table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                item = QTableWidgetItem(str(value))
                self.schedule_table.setItem(i, j, item)
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from controllers.ticket_controller import TicketController
from models.ticket_model import PassengerData, TrainInfo

class EditOrderForm(QDialog):
    def __init__(self, parent=None, controller=None, ticket_id=None):
        super().__init__(parent)
        self.controller = controller
        self.ticket_id = ticket_id
        self.setWindowTitle("Редактирование заказа")
        self.resize(600, 400)
        self.initUI()

    def initUI(self):
        layout = QFormLayout()

        # Загрузка существующего заказа
        ticket = self.controller.load_ticket(self.ticket_id)
        if ticket is None:
            QMessageBox.warning(self, "Ошибка", "Заказ не найден.")
            self.reject()
            return

        # Поля для редактирования
        self.surnameInput = QLineEdit(ticket['passenger_surname'])  # изменено на ['ключ']
        self.nameInput = QLineEdit(ticket['passenger_name'])
        self.trainIdInput = QLineEdit(str(ticket['train_id']))  # ключи в квадратных скобках
        self.carriageIdInput = QLineEdit(str(ticket['carriage_id']))
        self.placeIdInput = QLineEdit(str(ticket['place_id']))
        self.baseFareInput = QLineEdit(str(ticket['base_fare']))
        self.finalPriceInput = QLineEdit(str(ticket['final_price']))

        layout.addRow("Фамилия:", self.surnameInput)
        layout.addRow("Имя:", self.nameInput)
        layout.addRow("Номер поезда:", self.trainIdInput)
        layout.addRow("Номер вагона:", self.carriageIdInput)
        layout.addRow("Номер места:", self.placeIdInput)
        layout.addRow("Базовая стоимость:", self.baseFareInput)
        layout.addRow("Окончательная стоимость:", self.finalPriceInput)

        # Кнопка сохранить
        saveButton = QPushButton("Сохранить изменения")
        saveButton.clicked.connect(self.saveChanges)
        layout.addRow(saveButton)

        self.setLayout(layout)

    def saveChanges(self):
        # Извлекаем данные из полей
        surname = self.surnameInput.text().strip()
        name = self.nameInput.text().strip()
        train_id = int(self.trainIdInput.text().strip())
        carriage_id = int(self.carriageIdInput.text().strip())
        place_id = int(self.placeIdInput.text().strip())
        base_fare = float(self.baseFareInput.text().strip())
        final_price = float(self.finalPriceInput.text().strip())

        # Применяем изменения
        updated_data = {
            "passenger_surname": surname,
            "passenger_name": name,
            "train_id": train_id,
            "carriage_id": carriage_id,
            "place_id": place_id,
            "base_fare": base_fare,
            "final_price": final_price
        }

        # Отправляем изменения контроллеру
        success = self.controller.update_ticket(self.ticket_id, updated_data)
        if success:
            QMessageBox.information(self, "Успех", "Данные успешно обновлены.")
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", "Ошибка при сохранении изменений.")

if __name__ == "__main__":
    app = QApplication([])
    form = EditOrderForm(None, controller=TicketController(), ticket_id=1)
    form.show()
    app.exec()
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from controllers.ticket_controller import TicketController

class CancelOrderForm(QDialog):
    def __init__(self, parent=None, controller=None, ticket_id=None):
        super().__init__(parent)
        self.controller = controller
        self.ticket_id = ticket_id
        self.setWindowTitle("Отмена заказа")
        self.resize(400, 200)
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        label = QLabel("Вы уверены, что хотите отменить заказ?\nДанная операция необратима.")
        layout.addWidget(label)

        # Использование StandardButton.Ok и StandardButton.Cancel
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.cancelOrder)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)

    def cancelOrder(self):
        # Удаляем заказ через контроллер
        success = self.controller.cancel_ticket(self.ticket_id)
        if success:
            QMessageBox.information(self, "Успех", "Заказ успешно отменён.")
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", "Ошибка при отмене заказа.")

if __name__ == "__main__":
    app = QApplication([])
    form = CancelOrderForm(None, controller=TicketController(), ticket_id=1)
    form.show()
    app.exec()
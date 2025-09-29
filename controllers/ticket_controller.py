from typing import List
from models.ticket_model import Ticket, PassengerData, TrainInfo
from database.db_connector import DatabaseConnector

class TicketController:
    def __init__(self, db_connector: DatabaseConnector):
        self.db_connector = db_connector

    def book_ticket(self, passenger_data: PassengerData, train_info: TrainInfo, seat_number: str, final_price: float):
        """
        Регистрация билета в базе данных.
        """
        ticket_dict = {
            'passenger_surname': passenger_data.surname,
            'passenger_name': passenger_data.name,
            'passenger_gender': passenger_data.gender,
            'passenger_birthday': passenger_data.birthday,
            'document_series': passenger_data.document_series,
            'document_number': passenger_data.document_number,
            'train_id': train_info.train_id,
            'departure_station': train_info.departure_station,
            'arrival_station': train_info.arrival_station,
            'departure_time': train_info.departure_time,
            'arrival_time': train_info.arrival_time,
            'carriage_type': train_info.carriage_type,
            'carriage_number': train_info.carriage_number,
            'place_number': seat_number,
            'privilege': train_info.privilege,
            'insurance': train_info.insurance,
            'base_fare': train_info.base_fare,
            'vat_rate': train_info.vat_rate,
            'final_price': final_price 
        }
        self.db_connector.add_ticket(ticket_dict)

    def cancel_ticket(self, ticket_id: int):
        """
        Отмена бронирования билета по ID.
        """
        success = self.db_connector.cancel_ticket(ticket_id)
        if success:
            print(f"Билет с ID={ticket_id} успешно отменён.")
        else:
            print(f"Ошибка отмены билета с ID={ticket_id}. Возможно, билет уже аннулирован или не существует.")

    def find_available_seats(self, train_id: str):
        """
        Получение списка свободных мест на указанный поезд.
        """
        available_seats = self.db_connector.get_available_seats(train_id)
        return available_seats

    def load_user_tickets(self, user_id: int) -> List[dict]:
        """
        Загрузка всех билетов конкретного пользователя.
        """
        tickets = self.db_connector.get_user_tickets(user_id)
        processed_tickets = [
            {
                'id': t['id'],
                'train_id': t['train_id'],  
                'departure_station': t['departure_station'],
                'arrival_station': t['arrival_station'],
                'seat_number': t['place_number']
            }
            for t in tickets
        ]
        return processed_tickets

    def update_ticket(self, ticket_id: int, updated_data: dict):
        """
        Редактирование существующего билета.
        """
        result = self.db_connector.update_ticket(ticket_id, updated_data)
        if result:
            print(f"Билет с ID={ticket_id} успешно обновлён.")
        else:
            print(f"Произошла ошибка при изменении билета с ID={ticket_id}. Проверьте введённые данные.")

    def check_discount(self, passenger_data: PassengerData) -> float:
        """
        Проверяет, доступна ли скидка пассажиру.
        :param passenger_data: данные пассажира
        :return: процент скидки (float)
        """
        age = self.calculate_age(passenger_data.birthday)
        if age < 18:
            return 0.15 
        elif age > 60:
            return 0.10 
        return 0.0

    def calculate_age(self, birthdate_str: str) -> int:
        """
        Высчитывает возраст пассажира по дате рождения.
        :param birthdate_str: Дата рождения в формате YYYY-MM-DD
        :return: Возраст (целое число)
        """
        from datetime import date
        today = date.today()
        born = date.fromisoformat(birthdate_str)
        return today.year - born.year - ((today.month, today.day) < (born.month, born.day))
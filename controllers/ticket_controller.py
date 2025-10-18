from typing import List
from models.ticket_model import Ticket, PassengerData, TrainInfo
from database.db_connector import DatabaseConnector

class TicketController:
    def __init__(self, db_connector: DatabaseConnector):
        self.db_connector = db_connector

    def book_ticket(self, passenger_data: PassengerData, train_info: TrainInfo, seat_number: str, final_price: float):
        # Получаем доступные свободные места для указанного поезда
        available_seats = self.find_available_seats(train_info.train_id)
        if not available_seats or seat_number not in available_seats:
            raise ValueError("Selected seat is occupied or unavailable.")

        # Находим идентификатор места по выбранному номеру
        place_id = self.db_connector.get_place_id_by_number(seat_number, train_info.carriage_id)
        if not place_id:
            raise ValueError("Место не найдено в базе данных.")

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
            'carriage_class': '',
            'place_number': seat_number,
            'place_id': place_id,  # Идентификатор места сохраняется
            'privilege': train_info.privilege,
            'insurance': train_info.insurance,
            'base_fare': train_info.base_fare,
            'vat_rate': train_info.vat_rate,
            'final_price': final_price,
            'carriage_number': train_info.carriage_number,
            'carriage_id': train_info.carriage_id  
        }
        self.db_connector.add_ticket(ticket_dict)

    def cancel_ticket(self, ticket_id: int):
        success = self.db_connector.cancel_ticket(ticket_id)
        if success:
            print(f"Билет с номером {ticket_id} успешно отменён.")
        else:
            print(f"Ошибка отмены билета с номером {ticket_id}: возможно, билет уже отменён или не существует.")

    def find_available_seats(self, train_id: str):
        available_seats = self.db_connector.get_available_seats(train_id)
        return available_seats

    def load_tickets(self) -> List[dict]:
        tickets = self.db_connector.get_all_tickets()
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
        result = self.db_connector.update_ticket(ticket_id, updated_data)
        if result:
            print(f"Билет с номером {ticket_id} успешно обновлён.")
        else:
            print(f"Произошла ошибка обновления билета с номером {ticket_id}. Проверьте вводимые данные.")

    def check_discount(self, passenger_data: PassengerData) -> float:
        age = self.calculate_age(passenger_data.birthday)
        if age < 18:
            return 0.15 
        elif age > 60:
            return 0.10 
        return 0.0

    def calculate_age(self, birthdate_str: str) -> int:
        from datetime import date
        today = date.today()
        born = date.fromisoformat(birthdate_str)
        return today.year - born.year - ((today.month, today.day) < (born.month, born.day))
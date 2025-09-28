from dataclasses import dataclass
from typing import Optional

@dataclass
class PassengerData:
    surname: str
    name: str
    gender: str
    birthday: str
    document_series: str
    document_number: str

@dataclass
class TrainInfo:
    train_id: str
    departure_station: str
    arrival_station: str
    departure_time: str
    arrival_time: str
    carriage_type: str
    carriage_number: str
    place_number: str
    privilege: str
    insurance: bool
    base_fare: float
    vat_rate: float
    final_price: float  

@dataclass
class Ticket:
    id_: Optional[int] = None
    passenger_data: Optional[PassengerData] = None
    train_info: Optional[TrainInfo] = None
    seat_number: Optional[str] = None
    final_price: Optional[float] = None

    @staticmethod
    def create_ticket(
        passenger_data: PassengerData,
        train_info: TrainInfo,
        seat_number: str,
        final_price: float
    ):
        """
        Создание нового билета с подробностями пассажира и поездной информацией.
        
        :param passenger_data: Данные пассажира
        :param train_info: Информация о рейсе
        :param seat_number: Номер места
        :param final_price: Итоговая стоимость проезда
        :return: Новый объект класса Ticket
        """
        return Ticket(
            passenger_data=passenger_data,
            train_info=train_info,
            seat_number=seat_number,
            final_price=final_price
        )
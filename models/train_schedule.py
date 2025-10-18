from datetime import datetime

class TrainSchedule:
    def __init__(self, train_id: str, number: str, departure_time: datetime, arrival_time: datetime, route: list[str]):
        self.train_id = train_id
        self.number = number
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.route = route

    @classmethod
    def from_api_response(cls, api_response):
        """Конвертирует ответ API в объект расписания."""
        try:
            departure_time = datetime.strptime(api_response["departure"], "%Y-%m-%d %H:%M")
            arrival_time = datetime.strptime(api_response["arrival"], "%Y-%m-%d %H:%M")
            route = [stop["title"] for stop in api_response["stops"]]
            
            return cls(
                train_id=api_response["id"],
                number=api_response["number"],
                departure_time=departure_time,
                arrival_time=arrival_time,
                route=route
            )
        except KeyError as ke:
            raise ValueError(f"Некорректный ответ API: отсутствует поле '{ke}'.")
        except ValueError as ve:
            raise ValueError(f"Ошибка преобразования даты-времени: {ve}.")
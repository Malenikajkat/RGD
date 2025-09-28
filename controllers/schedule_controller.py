import requests
from models.train_schedule import TrainSchedule

class ScheduleController:
    def __init__(self):
        pass

    def search_train_stations(self, query):
        """Поиск станций по запросу через API Яндекс.Расписаний."""
        BASE_URL = 'https://api.rasp.yandex.net/v3.0/stations_list/'
        params = {'apikey': '76054d58-7dd8-4017-936e-a64f9e99c2ad', 'format': 'json', 'lang': 'ru', 'query': query}
        response = requests.get(BASE_URL, params=params)
        if response.status_code == 200:
            return response.json()
        else:
            return {}

    def fetch_train_departures(self, station_id, transport_type='train'):
        """Получение расписания поездов для определенной станции."""
        BASE_URL = 'https://api.rasp.yandex.net/v3.0/departures/'
        params = {'apikey': '76054d58-7dd8-4017-936e-a64f9e99c2ad', 'format': 'json', 'station': station_id, 'transport_types': transport_type}
        response = requests.get(BASE_URL, params=params)
        if response.status_code == 200:
            departures = response.json().get('departures', [])
            return [TrainSchedule.from_api_response(dep) for dep in departures]
        else:
            return []
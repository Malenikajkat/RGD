import requests
from bs4 import BeautifulSoup

def fetch_train_schedule(station_from, station_to):
    """
    Получение расписания поездов методом POST на сайте rzd.ru.
    
    :param station_from: станция отправления
    :param station_to: станция прибытия
    :return: список поездов с информацией о рейсах
    """
    headers = {
        'User-Agent': 'Mozilla/5.0',
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    
    data = {
        'stationFrom': station_from,
        'stationTo': station_to
    }
    
    response = requests.post('https://www.rzd.ru/api/passenger/trainSchedule', headers=headers, data=data)
    
    if response.status_code != 200:
        raise Exception("Ошибка при получении расписания")
        
    soup = BeautifulSoup(response.text, 'html.parser')
    trains = []
    for row in soup.find_all('tr'):
        cells = row.find_all('td')
        if len(cells) > 0:
            train_data = {
                'train_number': cells[0].text.strip(),
                'departure_time': cells[1].text.strip(),
                'arrival_time': cells[2].text.strip()
            }
            trains.append(train_data)
            
    return trains
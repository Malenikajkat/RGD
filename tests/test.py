import requests
import logging

logging.basicConfig(level=logging.DEBUG)

BASE_URL = 'https://api.rasp.yandex.net/v3.0/stations/'
params = {
    'apikey': '76054d58-7dd8-4017-936e-a64f9e99c2ad',
    'format': 'json',
    'station_name': 'Сортавала',
    'lang': 'ru_RU'
}

try:
    response = requests.get(BASE_URL, params=params, timeout=30)  # Увеличили тайм-аут до 30 секунд
    print(f"Статус: {response.status_code}")
    if response.status_code == 200:
        print(response.json())
    else:
        print(f"Ошибка: {response.text}")
except requests.exceptions.ConnectionError as e:
    print("Ошибка соединения:", e)
except requests.exceptions.Timeout as e:
    print("Время ожидания истекло:", e)
except requests.exceptions.RequestException as e:
    print("Другая ошибка:", e)
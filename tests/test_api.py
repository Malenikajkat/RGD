import requests

BASE_URL = 'https://api.rasp.yandex.net/v3.0/search/'
params = {
    'apikey': '76054d58-7dd8-4017-936e-a64f9e99c2ad',
    'format': 'json',
    'from': 'НОВЫЙ_КОРРЕКТНЫЙ_КОД',  # Получите через /stations/
    'to': 'НОВЫЙ_КОРРЕКТНЫЙ_КОД',    # Получите через /stations/
    'lang': 'ru_RU',
    'date': '2025-10-20'
}

try:
    response = requests.get(BASE_URL, params=params, timeout=10)
    if response.status_code == 200:
        print(response.json())
    else:
        print(f"Ошибка: {response.status_code}")
        print(response.json())
except requests.exceptions.RequestException as e:
    print(f"Ошибка запроса: {e}")

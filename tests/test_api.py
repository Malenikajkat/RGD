import requests

BASE_URL = 'https://api.rasp.yandex.net/v3.0/search/'
params = {
    'apikey': '76054d58-7dd8-4017-936e-a64f9e99c2ad',
    'format': 'json',
    'from': 'Сортавала',
    'to': 'Москва',
    'lang': 'ru',
    'date': '2025-11-01'
}
response = requests.get(BASE_URL, params=params)
print(response.json())
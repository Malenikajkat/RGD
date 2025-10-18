import sqlite3
import requests
from datetime import date
import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_KEY = os.getenv('RAILWAY_API_KEY')
FROM_CODE = os.getenv('FROM_STATION_CODE', 's9600000')
TO_CODE = os.getenv('TO_STATION_CODE', 's9600001')

def fetch_trains(api_key, from_code, to_code, date_str):
    """
    Выполняет запрос к Яндекс API для получения списка поездов.
    """
    url = f'https://api.rasp.yandex.net/v3.0/search/?apikey={api_key}&format=json&from={from_code}&to={to_code}&lang=ru&date={date_str}'
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json().get('threads', [])
    except requests.HTTPError as http_err:
        logger.error(f"HTTP ошибка при запросе: {http_err}")
    except requests.ConnectionError as conn_err:
        logger.error(f"Ошибка соединения: {conn_err}")
    except requests.Timeout as timeout_err:
        logger.error(f"Тайм-аут при запросе: {timeout_err}")
    except requests.RequestException as req_err:
        logger.error(f"Общая ошибка запроса: {req_err}")
    return []

def insert_into_db(conn, threads):
    """
    Вставка полученных данных в базу данных.
    """
    cursor = conn.cursor()
    for thread in threads:
        try:
            sql_insert = """
            INSERT OR IGNORE INTO trains (name, departure_station, arrival_station, departure_time, arrival_time)
            VALUES (:number, :from_title, :to_title, :departure_time, :arrival_time);
            """

            values = {
                'number': thread['number'],
                'from_title': thread['from']['title'],
                'to_title': thread['to']['title'],
                'departure_time': thread['departure'],  
                'arrival_time': thread['arrival']
            }

            cursor.execute(sql_insert, values)
        except sqlite3.Error as e:
            logger.error(f"Ошибка при вставке данных в базу: {e}")

    conn.commit()

def update_train_data():
    """
    Основной рабочий процесс обновления данных в базе.
    """
    global API_KEY, FROM_CODE, TO_CODE

    if not API_KEY:
        logger.error("API ключ не установлен. Проверьте переменные окружения.")
        return

    today_date = date.today().isoformat()

    try:
        with sqlite3.connect('railway.db') as conn:
            trains_data = fetch_trains(API_KEY, FROM_CODE, TO_CODE, today_date)

            if len(trains_data) > 0:
                insert_into_db(conn, trains_data)
                logger.info("Данные успешно загружены!")
            else:
                logger.warning("Нет рейсов на указанную дату.")
    except sqlite3.DatabaseError as db_err:
        logger.error(f"Ошибка при соединении с базой данных: {db_err}")

if __name__ == '__main__':
    update_train_data()
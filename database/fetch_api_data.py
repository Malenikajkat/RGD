import sqlite3
import requests
from datetime import date


def fetch_trains(api_key, from_code, to_code, date_str):
    """Запрашиваем расписание поездов."""
    url = f'https://api.rasp.yandex.net/v3.0/search/?apikey={api_key}&format=json&from={from_code}&to={to_code}&lang=ru&date={date_str}'
    response = requests.get(url)
    return response.json()['threads']


def insert_into_db(conn, threads):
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

        except Exception as e:
            print(f"Ошибка записи данных: {e}")

    conn.commit()

def update_train_data():

    api_key = '76054d58-7dd8-4017-936e-a64f9e99c2ad' 
    from_code = 's9600000' 
    to_code = 's9600001'   
    today_date = date.today().isoformat()

    with sqlite3.connect('railway.db') as conn:
        trains_data = fetch_trains(api_key, from_code, to_code, today_date)

        if len(trains_data) > 0:
            insert_into_db(conn, trains_data)
            print("Данные успешно загружены!")
        else:
            print("Нет рейсов на указанную дату.")
import sqlite3
from pathlib import Path
from typing import Optional, List
import logging

DB_PATH = 'rgd.db'
logger = logging.getLogger(__name__)

class DatabaseConnector:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.connect()

    def connect(self):
        """Создание подключения к базе данных."""
        try:
            if not Path(DB_PATH).exists():
                logger.warning('База данных не найдена. Создается новая база данных.')
            
            self.conn = sqlite3.connect(DB_PATH)
            self.cursor = self.conn.cursor()
        except Exception as e:
            logger.error(f'Ошибка подключения к базе данных: {e}')
            raise RuntimeError("Ошибка подключения к базе данных") from e

    def close_connection(self):
        """Закрытие соединения с базой данных."""
        if self.conn is not None:
            self.conn.close()

    def execute_query(self, query: str, params: tuple = ()) -> Optional[int]:
        """Выполнение SQL-запросов и возвращение последнего вставленного unique ID."""
        try:
            with self.conn:
                result = self.cursor.execute(query, params)
                return result.lastrowid
        except Exception as e:
            logger.error(f'Ошибка выполнения запроса: {query}, {params}: {e}')
            return None

    def fetch_all(self, query: str, params: tuple = ()) -> List[tuple]:
        """Выборка всех записей по запросу."""
        try:
            with self.conn:
                self.cursor.execute(query, params)
                rows = self.cursor.fetchall()
                return rows
        except Exception as e:
            logger.error(f'Ошибка выборки данных: {query}, {params}: {e}')
            return []

    def fetch_one(self, query: str, params: tuple = ()) -> Optional[tuple]:
        """Выборка единственной записи по запросу."""
        try:
            with self.conn:
                self.cursor.execute(query, params)
                row = self.cursor.fetchone()
                return row
        except Exception as e:
            logger.error(f'Ошибка выборки данных: {query}, {params}: {e}')
            return None

    def add_ticket(self, ticket: dict):
        """
        Добавление билета в базу данных.
        
        :param ticket: Словарь с полями билета
        """
        sql = '''
        INSERT INTO tickets (
            passenger_surname, passenger_name, passenger_gender, passenger_birthday,
            document_series, document_number, train_id, departure_station, arrival_station,
            departure_time, arrival_time, carriage_type, carriage_number, place_number,
            privilege, insurance, base_fare, vat_rate, final_price
        )
        VALUES (:passenger_surname, :passenger_name, :passenger_gender, :passenger_birthday,
               :document_series, :document_number, :train_id, :departure_station, :arrival_station,
               :departure_time, :arrival_time, :carriage_type, :carriage_number, :place_number,
               :privilege, :insurance, :base_fare, :vat_rate, :final_price);
        '''
        try:
            with self.conn:
                self.cursor.execute(sql, ticket)
                return self.cursor.lastrowid
        except Exception as e:
            logger.error(f'Ошибка добавления билета: {e}')
            return None

    def cancel_ticket(self, ticket_id: int):
        """
        Удаление билета из базы данных по его идентификатору.
        
        :param ticket_id: уникальный идентификатор билета
        """
        sql = "DELETE FROM tickets WHERE id=:ticket_id;"
        try:
            with self.conn:
                self.cursor.execute(sql, {'ticket_id': ticket_id})
                return self.cursor.rowcount > 0
        except Exception as e:
            logger.error(f'Ошибка отмены билета: {e}')
            return False

    def get_available_seats(self, train_id: str):
        """
        Получение списка свободных мест для указанного поезда.
        
        :param train_id: идентификатор поезда
        :return: список свободных мест
        """
        sql = '''
        SELECT DISTINCT place_number 
        FROM places 
        WHERE train_id=:train_id AND NOT EXISTS (
            SELECT 1 FROM tickets 
            WHERE tickets.train_id=:train_id AND tickets.place_number=places.place_number
        );
        '''
        try:
            with self.conn:
                self.cursor.execute(sql, {'train_id': train_id})
                rows = self.cursor.fetchall()
                return [row[0] for row in rows]
        except Exception as e:
            logger.error(f'Ошибка получения свободных мест: {e}')
            return []

    def get_user_tickets(self, user_id: int):
        """
        Выборка всех билетов для заданного пользователя.
        
        :param user_id: идентификатор пользователя
        :return: список билетов
        """
        sql = '''
        SELECT *
        FROM tickets
        WHERE user_id=?;  # Убедитесь, что такая колонка действительно присутствует в схеме!
        '''
        try:
            with self.conn:
                self.cursor.execute(sql, (user_id,))
                rows = self.cursor.fetchall()
                tickets = []
                for row in rows:
                    ticket = {
                        'id': row[0],
                        'passenger_surname': row[1],
                        'passenger_name': row[2],
                        'passenger_gender': row[3],
                        'passenger_birthday': row[4],
                        'document_series': row[5],
                        'document_number': row[6],
                        'train_id': row[7],
                        'departure_station': row[8],
                        'arrival_station': row[9],
                        'departure_time': row[10],
                        'arrival_time': row[11],
                        'carriage_type': row[12],
                        'carriage_number': row[13],
                        'place_number': row[14],
                        'privilege': row[15],
                        'insurance': row[16],
                        'base_fare': row[17],
                        'vat_rate': row[18],
                        'final_price': row[19]
                    }
                    tickets.append(ticket)
                return tickets
        except Exception as e:
            logger.error(f'Ошибка получения билетов пользователя: {e}')
            return []
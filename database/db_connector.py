import sqlite3
from pathlib import Path
from typing import Optional, List
import logging

DB_PATH = 'rgd.db'

SCHEMA_SQL = '''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    surname TEXT NOT NULL,
    name TEXT NOT NULL,
    patronymic TEXT DEFAULT '',
    gender TEXT CHECK(gender IN ('Male', 'Female')) NOT NULL,
    birthday DATE NOT NULL,
    citizenship TEXT NOT NULL,
    document_series TEXT NOT NULL,
    document_number TEXT NOT NULL,
    email TEXT DEFAULT NULL UNIQUE,
    UNIQUE(document_series, document_number)
);

CREATE TABLE IF NOT EXISTS trains (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    departure_station TEXT NOT NULL,
    arrival_station TEXT NOT NULL,
    departure_time DATETIME NOT NULL,
    arrival_time DATETIME NOT NULL,
    duration INT GENERATED ALWAYS AS ((julianday(arrival_time) - julianday(departure_time)) * 24 * 60) VIRTUAL,
    price_per_km REAL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS carriages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT CHECK(type IN ('СВ', 'Купе', 'Плацкарт')) NOT NULL,
    number INTEGER NOT NULL,
    train_id INTEGER REFERENCES trains(id) ON DELETE CASCADE,
    UNIQUE(number, train_id)
);

CREATE TABLE IF NOT EXISTS places (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    number INTEGER NOT NULL,
    carriage_id INTEGER REFERENCES carriages(id) ON DELETE CASCADE,
    UNIQUE(number, carriage_id)
);

CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
    passenger_surname TEXT NOT NULL,
    passenger_name TEXT NOT NULL,
    passenger_gender TEXT NOT NULL,
    passenger_birthday TEXT NOT NULL,
    document_series TEXT NOT NULL,
    document_number TEXT NOT NULL,
    train_id INTEGER REFERENCES trains(id) ON DELETE SET NULL,
    carriage_id INTEGER REFERENCES carriages(id) ON DELETE SET NULL,
    place_id INTEGER REFERENCES places(id) ON DELETE SET NULL,
    privilege TEXT NOT NULL,
    insurance BOOLEAN NOT NULL,
    base_fare REAL NOT NULL,
    vat_rate REAL NOT NULL,
    final_price REAL NOT NULL
);
'''

INDEX_SQL = '''
CREATE INDEX IF NOT EXISTS idx_trains_departure ON trains(departure_time);
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_tickets_train ON tickets(train_id);
CREATE INDEX IF NOT EXISTS idx_tickets_user ON tickets(user_id);
CREATE INDEX IF NOT EXISTS idx_places_carriage ON places(carriage_id);
'''

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseConnector:
    def __init__(self):
        self.conn = None
        self.cursor = None
        self.connect()

    def connect(self):
        """Создание подключения к базе данных и настройка начальной структуры."""
        try:
            if not Path(DB_PATH).exists():
                logger.info('Создан новый файл базы данных.')
            
            self.conn = sqlite3.connect(DB_PATH)
            self.cursor = self.conn.cursor()
            self.initialize_schema()
        except Exception as e:
            logger.error(f'Ошибка подключения к базе данных: {e}')
            raise RuntimeError("Ошибка подключения к базе данных") from e

    def initialize_schema(self):
        """Создание начальных таблиц и индексов в базе данных."""
        try:
            self.cursor.executescript(SCHEMA_SQL)
            self.cursor.executescript(INDEX_SQL) 
            self.conn.commit()
        except Exception as e:
            logger.error(f'Ошибка инициализации схемы базы данных: {e}')
            raise RuntimeError("Ошибка инициализации схемы базы данных") from e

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

    def register_user(self, user: dict):
        """
        Регистрация нового пользователя в базе данных.
        """
        sql = '''
        INSERT INTO users (username, email, password_hash, phone_number)
        VALUES (:username, :email, :password_hash, :phone_number);
        '''
        try:
            with self.conn:
                self.cursor.execute(sql, user)
                return self.cursor.lastrowid
        except Exception as e:
            logger.error(f'Ошибка регистрации пользователя: {e}')
            return None

    def authenticate_user(self, username: str, password_hash: str):
        """
        Аутентификация пользователя по имени и хэшу пароля.
        """
        sql = '''
        SELECT id FROM users WHERE username=? AND password_hash=? LIMIT 1;
        '''
        try:
            with self.conn:
                self.cursor.execute(sql, (username, password_hash))
                row = self.cursor.fetchone()
                return row[0] if row else None
        except Exception as e:
            logger.error(f'Ошибка аутентификации пользователя: {e}')
            return None

    def add_ticket(self, ticket: dict):
        """
        Добавление билета в базу данных.
        """
        sql = '''
        INSERT INTO tickets (
            passenger_surname, passenger_name, passenger_gender, passenger_birthday,
            document_series, document_number, train_id, departure_station, arrival_station,
            departure_time, arrival_time, carriage_type, carriage_number, place_number,
            privilege, insurance, base_fare, vat_rate, final_price, user_id
        ) VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        );
        '''
        try:
            with self.conn:
                values = (
                    ticket['passenger_surname'], ticket['passenger_name'], ticket['passenger_gender'],
                    ticket['passenger_birthday'], ticket['document_series'], ticket['document_number'],
                    ticket['train_id'], ticket['departure_station'], ticket['arrival_station'],
                    ticket['departure_time'], ticket['arrival_time'], ticket['carriage_type'],
                    ticket['carriage_number'], ticket['place_number'], ticket['privilege'],
                    ticket['insurance'], ticket['base_fare'], ticket['vat_rate'], ticket['final_price'],
                    ticket['user_id']
                )
                self.cursor.execute(sql, values)
                return self.cursor.lastrowid
        except Exception as e:
            logger.error(f'Ошибка добавления билета: {e}')
            return None

    def cancel_ticket(self, ticket_id: int):
        """
        Удаление билета из базы данных по его идентификатору.
        """
        sql = "DELETE FROM tickets WHERE id=?;"
        try:
            with self.conn:
                self.cursor.execute(sql, (ticket_id,))
                return self.cursor.rowcount > 0
        except Exception as e:
            logger.error(f'Ошибка отмены билета: {e}')
            return False

    def get_available_seats(self, train_id: str):
        """
        Получение списка свободных мест для указанного поезда.
        """
        sql = '''
        SELECT DISTINCT place_number 
        FROM places 
        WHERE train_id=? AND NOT EXISTS (
            SELECT 1 FROM tickets 
            WHERE tickets.train_id=? AND tickets.place_number=places.place_number
        );
        '''
        try:
            with self.conn:
                self.cursor.execute(sql, (train_id, train_id))
                rows = self.cursor.fetchall()
                return [row[0] for row in rows]
        except Exception as e:
            logger.error(f'Ошибка получения свободных мест: {e}')
            return []

    def get_user_tickets(self, user_id: int):
        """
        Выборка всех билетов для заданного пользователя.
        """
        sql = '''
        SELECT *
        FROM tickets
        WHERE user_id=?;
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
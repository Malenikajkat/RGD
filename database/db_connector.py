import logging
from sqlalchemy.sql.expression import text
from contextlib import contextmanager
from database.db_setup import engine, SessionLocal

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@contextmanager
def session_scope():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()

class DatabaseConnector:
    def __init__(self):
        pass

    @staticmethod
    def initialize_schema():
        """Создать схему базы данных (таблицы и индексы)"""
        schema_sql = '''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            active BOOLEAN DEFAULT TRUE,
            roles TEXT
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
            user_id INTEGER REFERENCES users(id),
            passenger_surname TEXT NOT NULL,
            passenger_name TEXT NOT NULL,
            passenger_gender TEXT NOT NULL,
            passenger_birthday TEXT NOT NULL,
            document_series TEXT NOT NULL,
            document_number TEXT NOT NULL,
            train_id INTEGER REFERENCES trains(id),
            carriage_id INTEGER REFERENCES carriages(id),
            place_id INTEGER REFERENCES places(id),
            privilege TEXT NOT NULL,
            insurance BOOLEAN NOT NULL,
            base_fare REAL NOT NULL,
            vat_rate REAL NOT NULL,
            final_price REAL NOT NULL
        );
        '''

        index_sql = '''
        CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
        CREATE INDEX IF NOT EXISTS idx_trains_departure ON trains(departure_time);
        CREATE INDEX IF NOT EXISTS idx_tickets_train ON tickets(train_id);
        CREATE INDEX IF NOT EXISTS idx_tickets_user ON tickets(user_id);
        CREATE INDEX IF NOT EXISTS idx_places_carriage ON places(carriage_id);
        '''

        with session_scope() as session:
            session.execute(text(schema_sql))
            session.execute(text(index_sql))

    @staticmethod
    def register_user(user_data: dict):
        """
        Регистрация нового пользователя.
        Аргументы:
        - user_data: словарь с параметрами для создания пользователя.
        Возвращает:
        - ID зарегистрированного пользователя или None в случае ошибки.
        """
        insert_sql = '''
        INSERT INTO users (first_name, last_name, email, password_hash, phone_number)
        VALUES (:first_name, :last_name, :email, :password_hash, :phone_number)
        RETURNING id;
        '''

        with session_scope() as session:
            result = session.execute(text(insert_sql), user_data)
            return result.scalars().first()

    @staticmethod
    def authenticate_user(email: str, password_hash: str):
        """
        Проверка наличия пользователя по email и hash-паролю.
        Аргументы:
        - email: Email пользователя.
        - password_hash: Hash-пароль пользователя.
        Возвращает:
        - ID пользователя или None, если пользователь не найден.
        """
        select_sql = '''
        SELECT id FROM users WHERE email=:email AND password_hash=:password_hash LIMIT 1;
        '''

        with session_scope() as session:
            result = session.execute(text(select_sql), {"email": email, "password_hash": password_hash})
            return result.scalars().first()

    @staticmethod
    def add_ticket(ticket_data: dict):
        """
        Добавляет билет в базу данных.
        Аргументы:
        - ticket_data: словарь с информацией о билете.
        Возвращает:
        - ID созданного билета или None в случае ошибки.
        """
        insert_sql = '''
        INSERT INTO tickets (
            user_id, passenger_surname, passenger_name, passenger_gender, passenger_birthday,
            document_series, document_number, train_id, carriage_id, place_id,
            privilege, insurance, base_fare, vat_rate, final_price
        ) VALUES (
            :user_id, :passenger_surname, :passenger_name, :passenger_gender, :passenger_birthday,
            :document_series, :document_number, :train_id, :carriage_id, :place_id,
            :privilege, :insurance, :base_fare, :vat_rate, :final_price
        ) RETURNING id;
        '''

        with session_scope() as session:
            result = session.execute(text(insert_sql), ticket_data)
            return result.scalars().first()

    @staticmethod
    def cancel_ticket(ticket_id: int):
        """
        Удаляет билет из базы данных.
        Аргументы:
        - ticket_id: идентификатор билета.
        Возвращает:
        - True, если удаление прошло успешно, иначе False.
        """
        delete_sql = '''
        DELETE FROM tickets WHERE id=:ticket_id;
        '''

        with session_scope() as session:
            result = session.execute(text(delete_sql), {'ticket_id': ticket_id})
            return bool(result.rowcount)

    @staticmethod
    def get_available_seats(train_id: int):
        """
        Получает список свободных мест для указанного поезда.
        Аргументы:
        - train_id: идентификатор поезда.
        Возвращает:
        - Список номеров свободных мест.
        """
        select_sql = '''
        SELECT p.number 
        FROM places p
        LEFT JOIN tickets t ON p.id = t.place_id
        WHERE p.carriage_id IN (SELECT id FROM carriages WHERE train_id=:train_id)
          AND t.id IS NULL;
        '''

        with session_scope() as session:
            result = session.execute(text(select_sql), {'train_id': train_id})
            return [row[0] for row in result.all()]

    @staticmethod
    def get_user_tickets(user_id: int):
        """
        Получает список билетов пользователя.
        Аргументы:
        - user_id: идентификатор пользователя.
        Возвращает:
        - Список словарей с деталями билетов.
        """
        select_sql = '''
        SELECT t.*
        FROM tickets t
        WHERE t.user_id=:user_id;
        '''

        with session_scope() as session:
            result = session.execute(text(select_sql), {'user_id': user_id})
            columns = result.keys()
            return [{col: value for col, value in zip(columns, row)} for row in result.all()]
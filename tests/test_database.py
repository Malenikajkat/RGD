import unittest
from database.db_connector import DatabaseConnector
from database.db_setup import engine, SessionLocal
from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
from datetime import date
import random
import string
import logging
import uuid

# Настройка уровня логирования
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Создаем тестовую сессию
TestEngine = create_engine("sqlite:///:memory:")
TestSession = sessionmaker(autocommit=False, autoflush=False, bind=TestEngine)

@contextmanager
def test_session_scope():
    """Контекстный менеджер для работы с тестовыми сессиями."""
    session = TestSession()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        raise
    finally:
        session.close()

class TestDatabase(unittest.TestCase):
    def setUp(self):
        # Формируем схему базы данных
        from database.db_setup import Base
        Base.metadata.create_all(TestEngine)
        
        # Устанавливаем соединение с тестовой базой данных
        self.connector = DatabaseConnector()
        self.connector.engine = TestEngine
        self.connector.Session = TestSession

    def tearDown(self):
        # Удаляем тестовые данные после завершения тестов
        from database.db_setup import Base
        Base.metadata.drop_all(TestEngine)

    def generate_random_string(self, length=10):
        letters = string.ascii_letters + string.digits
        return ''.join(random.choice(letters) for _ in range(length))

    def generate_unique_email(self):
        return f"test-{uuid.uuid4()}@example.com"

    def test_initialize_schema(self):
        # Формируем схему базы данных
        from database.db_setup import Base
        Base.metadata.create_all(TestEngine)
        
        # Проверяем, что все таблицы созданы
        inspector = inspect(TestEngine)
        table_names = inspector.get_table_names()
        expected_tables = ['users', 'tickets', 'places', 'carriages', 'trains']
        self.assertSetEqual(set(expected_tables), set(table_names))

    def test_register_user(self):
        # Генерируем уникальный адрес электронной почты для каждого теста
        unique_email = self.generate_unique_email()
        test_password_hash = "test_hash"
        self.connector.register_user({
            'first_name': 'John',
            'last_name': 'Doe',
            'email': unique_email,
            'password_hash': test_password_hash,
            'phone_number': '+79991234567',
        })
        
        # Проверяем, зарегистрирован ли пользователь
        auth_result = self.connector.authenticate_user(unique_email, test_password_hash)
        self.assertIsNotNone(auth_result)

    def test_authenticate_user(self):
        # Регистрация пользователя для аутентификации
        test_email = "test@example.com"
        test_password_hash = "test_hash"
        self.connector.register_user({
            'first_name': 'John',
            'last_name': 'Doe',
            'email': test_email,
            'password_hash': test_password_hash,
            'phone_number': '+79991234567',
        })
        
        # Аутентификация пользователя
        auth_result = self.connector.authenticate_user(test_email, test_password_hash)
        self.assertIsNotNone(auth_result)

    def test_add_and_cancel_ticket(self):
        # Создание билета
        ticket_data = {
            'passenger_surname': 'Иванов',
            'passenger_name': 'Иван',
            'passenger_gender': 'Male',
            'passenger_birthday': '1990-01-01',
            'document_series': '1234',
            'document_number': '567890',
            'train_id': 1,
            'carriage_id': 1,
            'place_id': 1,
            'privilege': 'Regular',
            'insurance': 1,
            'base_fare': 1000.0,
            'vat_rate': 15.0,
            'final_price': 1150.0,
        }
        ticket_id = self.connector.add_ticket(ticket_data)
        self.assertIsNotNone(ticket_id)

        # Отмена билета
        canceled = self.connector.cancel_ticket(ticket_id)
        self.assertTrue(canceled)

    def test_get_available_seats(self):
        # Получаем доступные места (предположительно пустая таблица мест)
        seats = self.connector.get_available_seats(1)
        self.assertListEqual([], seats)

    def test_update_ticket(self):
        # Сначала создаем билет
        ticket_data = {
            'passenger_surname': 'Иванов',
            'passenger_name': 'Иван',
            'passenger_gender': 'Male',
            'passenger_birthday': '1990-01-01',
            'document_series': '1234',
            'document_number': '567890',
            'train_id': 1,
            'carriage_id': 1,
            'place_id': 1,
            'privilege': 'Regular',
            'insurance': 1,
            'base_fare': 1000.0,
            'vat_rate': 15.0,
            'final_price': 1150.0,
        }
        ticket_id = self.connector.add_ticket(ticket_data)
        self.assertIsNotNone(ticket_id)

        # Обновляем билет
        updated_data = {
            'passenger_surname': 'Новиков',
            'final_price': 1200.0
        }
        updated = self.connector.update_ticket(ticket_id, updated_data)
        self.assertTrue(updated)

if __name__ == '__main__':
    unittest.main()
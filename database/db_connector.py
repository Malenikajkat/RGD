import logging
from sqlalchemy.sql.expression import text
from contextlib import contextmanager
from database.db_setup import engine, SessionLocal
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

# Настройка логирования
logging.basicConfig(level=logging.DEBUG)  # DEBUG режим удобен для разработки
logger = logging.getLogger(__name__)

Session = sessionmaker(bind=engine)

@contextmanager
def session_scope():
    session = Session()
    try:
        yield session
        session.commit()
    except IntegrityError as ie:
        session.rollback()
        logger.error(f"Ошибка целостности данных: {ie}", exc_info=True)
    except Exception as e:
        session.rollback()
        logger.error(f"Ошибка при выполнении транзакции: {e}", exc_info=True)
    finally:
        session.close()

class DatabaseConnector:
    @staticmethod
    def initialize_schema():
        from database.models import Base
        Base.metadata.create_all(engine)

    @staticmethod
    def register_user(user_data: dict):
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
        select_sql = '''
        SELECT id FROM users WHERE email=:email AND password_hash=:password_hash LIMIT 1;
        '''
        with session_scope() as session:
            result = session.execute(text(select_sql), {"email": email, "password_hash": password_hash})
            return result.scalars().first()

    @staticmethod
    def add_ticket(ticket_data: dict):
        insert_sql = '''
        INSERT INTO tickets (
            passenger_surname, passenger_name, passenger_gender, passenger_birthday,
            document_series, document_number, train_id, carriage_id, place_id,
            privilege, insurance, base_fare, vat_rate, final_price
        ) VALUES (
            :passenger_surname, :passenger_name, :passenger_gender, :passenger_birthday,
            :document_series, :document_number, :train_id, :carriage_id, :place_id,
            :privilege, :insurance, :base_fare, :vat_rate, :final_price
        ) RETURNING id;
        '''
        with session_scope() as session:
            result = session.execute(text(insert_sql), ticket_data)
            return result.scalars().first()

    @staticmethod
    def cancel_ticket(ticket_id: int):
        delete_sql = '''
        DELETE FROM tickets WHERE id=:ticket_id;
        '''
        with session_scope() as session:
            result = session.execute(text(delete_sql), {'ticket_id': ticket_id})
            return bool(result.rowcount)

    @staticmethod
    def get_available_seats(train_id: int):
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
    def get_all_tickets():
        select_sql = '''
        SELECT * FROM tickets;
        '''
        with session_scope() as session:
            result = session.execute(text(select_sql))
            columns = result.keys()
            return [{col: value for col, value in zip(columns, row)} for row in result.all()]

    @staticmethod
    def update_ticket(ticket_id: int, updated_data: dict):
        keys = ', '.join([f'{k}=:{k}' for k in updated_data])
        update_sql = f'''
        UPDATE tickets SET {keys} WHERE id=:ticket_id;
        '''
        with session_scope() as session:
            result = session.execute(text(update_sql), {**updated_data, 'ticket_id': ticket_id})
            return bool(result.rowcount)

    @staticmethod
    def get_place_id_by_number(place_number: str, carriage_id: int):
        place_number_clean = int(place_number.split('_')[0])

        select_sql = '''
        SELECT id FROM places WHERE number=:number AND carriage_id=:carriage_id;
        '''
        with session_scope() as session:
            result = session.execute(text(select_sql), {'number': place_number_clean, 'carriage_id': carriage_id})
            return result.scalars().first()

    @staticmethod
    def get_ticket_by_id(ticket_id):
        """
        Возвращает информацию о билете по его идентификатору.
        """
        select_sql = '''
        SELECT * FROM tickets WHERE id=:ticket_id;
        '''
        with session_scope() as session:
            result = session.execute(text(select_sql), {'ticket_id': ticket_id})
            columns = result.keys()
            return {col: value for col, value in zip(columns, next(iter(result)))}
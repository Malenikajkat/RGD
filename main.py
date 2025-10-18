import sys
import logging
from PyQt6.QtWidgets import QApplication
from gui.main_window import MainWindow
from utils.logger import setup_logging
from utils.config import load_config
from utils.styles import apply_styles  
from database.db_setup import engine, Base
from database.db_connector import DatabaseConnector

import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv('RAILWAY_API_KEY')
DATABASE_URI = os.getenv('DATABASE_URI')

def main():
    logging.basicConfig(level=logging.INFO)
    log = logging.getLogger(__name__)
    log.info("Запуск приложения...")

    # Создать схему базы данных
    Base.metadata.create_all(engine)

    # Создание экземпляра главного окна
    app = QApplication(sys.argv)
    main_window = MainWindow(DatabaseConnector())
    main_window.show()

    sys.exit(app.exec())

setup_logging()
log = logging.getLogger(__name__)

def main():
    """
    Главная функция для запуска приложения.
    Инициализирует логирование, конфигурацию, базу данных и графический интерфейс пользователя.
    """
    log.info("Запуск приложения 'Система бронирования билетов'.")

    try:
        load_config()
        log.info("Конфигурация успешно загружена.")
    except FileNotFoundError as e:
        log.error(f"Ошибка: Файл конфигурации не найден ({e}).")
        sys.exit(1)
    except ValueError as ve:
        log.error(f"Ошибка загрузки конфигурации: Некорректный формат файла ({ve}).")
        sys.exit(1)
    except Exception as e:
        log.error(f"Ошибка при загрузке конфигурации: {e}.")
        sys.exit(1)

    try:
        Base.metadata.create_all(engine)
        log.info("Структуры таблиц успешно созданы.")
    except Exception as e:
        log.error(f"Ошибка при создании структур таблиц: {e}.")
        sys.exit(1)

    try:
        connector = DatabaseConnector()  
        log.info("Успешное подключение к базе данных.")
    except Exception as e:
        log.error(f"Ошибка при подключении к базе данных: {e}.")
        log.error("Приложение не может продолжить работу без подключения к базе данных.")
        sys.exit(1)

    app = QApplication(sys.argv)
    apply_styles(app)  
    main_window = MainWindow(connector)
    main_window.show()
    log.info("Главное окно открыто.")

    exit_code = app.exec()

    log.info(f"Приложение завершено с кодом выхода: {exit_code}")
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
import logging
from logging.handlers import RotatingFileHandler

LOG_FILENAME = 'application.log'
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'

def setup_logging():
    """
    Настройка логирования приложения.
    """
    logging.basicConfig(level=logging.DEBUG, format=LOG_FORMAT)
    handler = RotatingFileHandler(LOG_FILENAME, mode='a', maxBytes=1*1024*1024, backupCount=5)
    handler.setFormatter(logging.Formatter(LOG_FORMAT))
    logging.getLogger().addHandler(handler)

    logging.debug("Логирование настроено.")
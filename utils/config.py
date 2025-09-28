import os

APP_NAME = 'Система бронирования билетов'
VERSION = '1.0.0'

ENVIRONMENT = os.getenv('ENV', 'production').lower()
DEBUG_MODE = ENVIRONMENT != 'production'
DATABASE_URL = 'sqlite:///rgd.db'
DEFAULT_CURRENCY = 'RUB'
LANGUAGE_CODE = 'ru-RU'

SECRET_KEY = os.getenv('SECRET_KEY', 'default-secret-key')
SALT_ROUNDS = 12

EMAIL_HOST = os.getenv('EMAIL_HOST', '')
EMAIL_PORT = os.getenv('EMAIL_PORT', '587')
EMAIL_USERNAME = os.getenv('EMAIL_USERNAME', '')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', '')

API_KEY = os.getenv('76054d58-7dd8-4017-936e-a64f9e99c2ad', '')

def load_config():
    """
    Возвращает словарь с конфигурационными значениями.
    """
    return {
        'APP_NAME': APP_NAME,
        'VERSION': VERSION,
        'ENVIRONMENT': ENVIRONMENT,
        'DEBUG_MODE': DEBUG_MODE,
        'DATABASE_URL': DATABASE_URL,
        'DEFAULT_CURRENCY': DEFAULT_CURRENCY,
        'LANGUAGE_CODE': LANGUAGE_CODE,
        'SECRET_KEY': SECRET_KEY,
        'SALT_ROUNDS': SALT_ROUNDS,
        'EMAIL_HOST': EMAIL_HOST,
        'EMAIL_PORT': EMAIL_PORT,
        'EMAIL_USERNAME': EMAIL_USERNAME,
        'EMAIL_PASSWORD': EMAIL_PASSWORD,
        'API_KEY': API_KEY  
    }

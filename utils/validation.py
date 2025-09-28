import re
import datetime

EMAIL_REGEX = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
PHONE_REGEX = r'^(\+?[1-9]\d{1,14})$'
CARD_NUMBER_REGEX = r'^\d{16}$'
EXPIRY_DATE_REGEX = r'^([0-9]{2})/([0-9]{2})$'

def validate_email(email: str) -> bool:
    """Проверяет адрес электронной почты."""
    return re.match(EMAIL_REGEX, email) is not None

def validate_phone(phone: str) -> bool:
    """Проверяет телефонный номер."""
    return re.match(PHONE_REGEX, phone) is not None

def validate_card_number(card_number: str) -> bool:
    """Проверяет номер банковской карты."""
    return re.match(CARD_NUMBER_REGEX, card_number) is not None

def validate_expiry_date(expiry_date: str) -> bool:
    """Проверяет срок действия карты формата MM/YY."""
    match = re.match(EXPIRY_DATE_REGEX, expiry_date)
    if match:
        month, year = map(int, match.groups())
        current_year = datetime.now().year % 100
        if 1 <= month <= 12 and year >= current_year:
            return True
    return False
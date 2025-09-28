from dataclasses import dataclass

@dataclass
class User:
    username: str
    email: str
    password_hash: str
    phone_number: str

def register_user(username: str, email: str, password_hash: str, phone_number: str):
    """
    Регистрация нового пользователя.
    :param username: Имя пользователя
    :param email: Адрес электронной почты
    :param password_hash: Хеш пароля
    :param phone_number: Телефонный номер
    :return: Объект класса User
    """
    return User(username=username, email=email, password_hash=password_hash, phone_number=phone_number)
from models.user_model import User
from database.db_connector import DatabaseConnector

class UserController:
    def __init__(self, db_connector: DatabaseConnector):
        self.db_connector = db_connector

    def register_new_user(self, user: User):
        """
        Регистрация нового пользователя.
        Сохраняет объект пользователя в базе данных.
        :param user: Экземпляр класса User
        :return: ID пользователя (int) или None в случае ошибки
        """
        user_id = self.db_connector.register_user(vars(user))
        return user_id

    def login_user(self, username: str, password_hash: str):
        """
        Осуществляет аутентификацию пользователя.
        :param username: Имя пользователя
        :param password_hash: Хэш пароля
        :return: ID пользователя (int) или None, если пользователь не найден
        """
        user_id = self.db_connector.authenticate_user(username, password_hash)
        return user_id

    def update_user(self, user_id: int, updated_data: dict):
        """
        Обновляет профиль пользователя.
        :param user_id: ID пользователя
        :param updated_data: Словарь с новыми значениями
        :return: Результат обновления (True/False)
        """
        result = self.db_connector.update_user(user_id, updated_data)
        return result

    def delete_user(self, user_id: int):
        """
        Удаляет пользователя из базы данных.
        :param user_id: ID пользователя
        :return: Результат удаления (True/False)
        """
        result = self.db_connector.delete_user(user_id)
        return result

    def change_password(self, user_id: int, old_password_hash: str, new_password_hash: str):
        """
        Меняет пароль пользователя.
        :param user_id: ID пользователя
        :param old_password_hash: Старый хэш пароля
        :param new_password_hash: Новый хэш пароля
        :return: Результат смены пароля (True/False)
        """
        result = self.db_connector.change_password(user_id, old_password_hash, new_password_hash)
        return result
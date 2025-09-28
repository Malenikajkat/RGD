from ..models.user_model import User, register_user
from ..database.db_connector import DatabaseConnector

class UserController:
    def __init__(self, db_connector: DatabaseConnector):
        self.db_connector = db_connector

    def register_new_user(self, username: str, email: str, password_hash: str, phone_number: str):
        new_user = register_user(username, email, password_hash, phone_number)
        self.db_connector.register_user(new_user)
    
    def login_user(self, username: str, password_hash: str):
        user_data = self.db_connector.authenticate_user(username, password_hash)
        if user_data:
            return True
        else:
            return False
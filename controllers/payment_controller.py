from ..models.payment import Payment, make_payment
from ..database.db_connector import DatabaseConnector

class PaymentController:
    def __init__(self, db_connector: DatabaseConnector):
        self.db_connector = db_connector

    def process_payment(self, amount: float, card_number: str, expiry_month: int, expiry_year: int):
        payment_details = make_payment(amount, card_number, expiry_month, expiry_year)
        result = self.db_connector.process_payment(payment_details)
        return result
    
    def apply_discount(self, discount_code: str, ticket_price: float):
        discount_amount = self.db_connector.get_discount(discount_code)
        final_price = ticket_price * (1 - discount_amount / 100)
        return final_priceф
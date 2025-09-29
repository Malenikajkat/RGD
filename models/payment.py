import uuid
from dataclasses import dataclass


@dataclass
class Payment:
    payment_id: str
    amount: float
    card_number: str
    expiry_month: int
    expiry_year: int
    is_paid: bool = False

def make_payment(amount: float, card_number: str, expiry_month: int, expiry_year: int):
    """
    Осуществление платежа.
    :param amount: Сумма оплаты
    :param card_number: Номер карты
    :param expiry_month: Срок действия карты (месяц)
    :param expiry_year: Срок действия карты (год)
    :return: Объект класса Payment
    """
    payment_id = str(uuid.uuid4())[:8]
    return Payment(payment_id=payment_id, amount=amount, card_number=card_number,
                   expiry_month=expiry_month, expiry_year=expiry_year)
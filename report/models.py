from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class OrderLine:
    order_id: str
    date: date
    customer: str
    product: str
    category: str
    quantity: int
    price: Decimal

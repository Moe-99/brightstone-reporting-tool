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


@dataclass
class SalesReport:
    total_orders: int
    total_revenue: Decimal
    top_products: list[tuple[str, Decimal]]
    top_customers: list[tuple[str, Decimal]]
    category_revenue: list[tuple[str, Decimal]]

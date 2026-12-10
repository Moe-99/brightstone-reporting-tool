from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class OrderLine:
    """Represent a single order line from the input CSV file.

    Attributes:
        order_id: Unique identifier of the order.
        date: Date on which the order was placed.
        customer: Name of the customer.
        product: Name of the product.
        category: Product category.
        quantity: Number of units ordered.
        price: Unit price of the product.
    """

    order_id: str
    date: date
    customer: str
    product: str
    category: str
    quantity: int
    price: Decimal


@dataclass
class SalesReport:
    """Store the calculated sales metrics for a sales report.

    Attributes:
        total_orders: Number of unique orders.
        total_revenue: Total revenue across all order lines.
        top_products: Up to five products ranked by total revenue.
        top_customers: Up to five customers ranked by total spending.
        category_revenue: Revenue totals for each product category.
    """

    total_orders: int
    total_revenue: Decimal
    top_products: list[tuple[str, Decimal]]
    top_customers: list[tuple[str, Decimal]]
    category_revenue: list[tuple[str, Decimal]]

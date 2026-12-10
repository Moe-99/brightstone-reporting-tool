from decimal import Decimal

from .models import OrderLine, SalesReport


def calculate_total_orders(orders: list[OrderLine]) -> int:
    """Calculate the number of unique orders.

    Args:
        orders: List of validated order lines.

    Returns:
        Number of unique orders.
    """
    unique_orders = {order.order_id for order in orders}
    total_orders = len(unique_orders)
    return total_orders


def calculate_total_revenue(orders: list[OrderLine]) -> Decimal:
    """Calculate total revenue across all order lines.

    Revenue is calculated by multiplying quantity by unit price
    for each order line.

    Args:
        orders: List of validated order lines.

    Returns:
        Total revenue across all order lines.
    """
    total = Decimal("0")
    for item in orders:
        line_revenue = item.quantity * item.price
        total += line_revenue
    return total


def top_five_revenue_by_products(orders: list[OrderLine]) -> list[tuple[str, Decimal]]:
    """Calculate the five products with the highest revenue.

    Products are sorted by revenue in descending order, with
    alphabetical order used to break ties.

    Args:
        orders: List of validated order lines.

    Returns:
        Up to five products and their total revenue.
    """
    product_revenue: dict[str, Decimal] = {}
    for item in orders:
        revenue = item.price * item.quantity
        if item.product in product_revenue:
            product_revenue[item.product] += revenue
        else:
            product_revenue[item.product] = revenue

    sorted_products = sorted(
        product_revenue.items(), key=lambda item: (-item[1], item[0])
    )
    return sorted_products[:5]


def calculate_top_customers(orders: list[OrderLine]) -> list[tuple[str, Decimal]]:
    """Calculate the five customers with the highest spending.

    Customers are sorted by total spending in descending order,
    with alphabetical order used to break ties.

    Args:
        orders: List of validated order lines.

    Returns:
        Up to five customers and their total spending.
    """
    customer_revenue: dict[str, Decimal] = {}
    for item in orders:
        revenue = item.price * item.quantity
        if item.customer in customer_revenue:
            customer_revenue[item.customer] += revenue
        else:
            customer_revenue[item.customer] = revenue

    sorted_customers = sorted(
        customer_revenue.items(), key=lambda item: (-item[1], item[0])
    )
    return sorted_customers[:5]


def revenue_by_category(orders: list[OrderLine]) -> list[tuple[str, Decimal]]:
    """Calculate revenue per category, sorted in descending order.

    Categories are sorted by revenue in descending order, with
    alphabetical order used to break ties.

    Args:
        orders: List of validated order lines.

    Returns:
        All categories and their total revenue, sorted by revenue.
    """
    category_revenue: dict[str, Decimal] = {}
    for item in orders:
        revenue = item.price * item.quantity
        if item.category in category_revenue:
            category_revenue[item.category] += revenue
        else:
            category_revenue[item.category] = revenue

    sorted_category = sorted(
        category_revenue.items(), key=lambda item: (-item[1], item[0])
    )
    return sorted_category


def generate_sales_report(orders: list[OrderLine]) -> SalesReport:
    """Generate a sales report by combining all reporting calculations.

    Args:
        orders: List of validated order lines.

    Returns:
        A SalesReport object containing order count, total revenue,
        top products, top customers, and revenue by category.
    """
    total_orders = calculate_total_orders(orders)
    total_revenue = calculate_total_revenue(orders)
    top_products = top_five_revenue_by_products(orders)
    top_customers = calculate_top_customers(orders)
    category_revenue = revenue_by_category(orders)

    report = SalesReport(
        total_orders=total_orders,
        total_revenue=total_revenue,
        top_products=top_products,
        top_customers=top_customers,
        category_revenue=category_revenue,
    )
    return report

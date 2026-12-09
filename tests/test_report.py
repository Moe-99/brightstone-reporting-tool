from decimal import Decimal
from pathlib import Path

import pytest

from report.reader import read_orders
from report.report import (
    calculate_top_customers,
    calculate_total_orders,
    calculate_total_revenue,
    generate_sales_report,
    revenue_by_category,
    top_five_revenue_by_products,
)
from report.models import OrderLine


@pytest.fixture
def orders() -> list[OrderLine]:
    fixture_path = Path("tests/fixtures/reporting_scenario.csv")
    return read_orders(fixture_path)


def test_calculate_total_orders(orders: list[OrderLine]) -> None:
    total_orders = calculate_total_orders(orders)

    assert total_orders == 8


def test_calculate_total_revenue(orders: list[OrderLine]) -> None:
    total_revenue = calculate_total_revenue(orders)

    assert total_revenue == Decimal("3400.00")


def test_top_five_revenue_by_products(orders: list[OrderLine]) -> None:
    top_five_products = top_five_revenue_by_products(orders)

    assert top_five_products == [
        ("desk", Decimal("1125")),
        ("laptop", Decimal("800")),
        ("keyboard", Decimal("550")),
        ("chair", Decimal("300")),
        ("monitor", Decimal("300")),
    ]


def test_calculate_top_customers(orders: list[OrderLine]) -> None:
    top_five_customers = calculate_top_customers(orders)

    assert top_five_customers == [
        ("emma", Decimal("925")),
        ("alice", Decimal("725")),
        ("bob", Decimal("700")),
        ("diana", Decimal("700")),
        ("charlie", Decimal("200")),
    ]


def test_revenue_by_category(orders: list[OrderLine]) -> None:
    top_revenue_by_category = revenue_by_category(orders)

    assert top_revenue_by_category == [
        ("furniture", Decimal("1425.00")),
        ("electronics", Decimal("1325.00")),
        ("accessories", Decimal("650.00")),
    ]


def test_generate_sales_report(orders: list[OrderLine]) -> None:
    report = generate_sales_report(orders)

    assert report.total_orders == 8
    assert report.total_revenue == Decimal("3400.00")

    assert report.category_revenue == [
        ("furniture", Decimal("1425.00")),
        ("electronics", Decimal("1325.00")),
        ("accessories", Decimal("650.00")),
    ]

    assert report.top_customers == [
        ("emma", Decimal("925")),
        ("alice", Decimal("725")),
        ("bob", Decimal("700")),
        ("diana", Decimal("700")),
        ("charlie", Decimal("200")),
    ]

    assert report.top_products == [
        ("desk", Decimal("1125")),
        ("laptop", Decimal("800")),
        ("keyboard", Decimal("550")),
        ("chair", Decimal("300")),
        ("monitor", Decimal("300")),
    ]

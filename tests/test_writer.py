import json
from decimal import Decimal

from report.models import SalesReport
from report.writer import format_json, format_markdown


def test_format_markdown() -> None:
    report = SalesReport(
        8,
        Decimal("3400.00"),
        [
            ("desk", Decimal("1125")),
            ("laptop", Decimal("800")),
            ("keyboard", Decimal("550")),
        ],
        [
            ("emma", Decimal("925")),
            ("alice", Decimal("725")),
            ("bob", Decimal("700")),
        ],
        [
            ("electronics", Decimal("925")),
            ("accessories", Decimal("725")),
            ("furniture", Decimal("700")),
        ],
    )

    actual_output = format_markdown(report)

    expected_output = (
        "# Sales Report\n"
        "\n"
        "## Overview\n"
        "Total orders: 8\n"
        "Total revenue: 3400.00\n"
        "\n"
        "## Top 5 Products\n"
        "\n"
        "| Product | Revenue |\n"
        "|---|---:|\n"
        "| desk | 1125 |\n"
        "| laptop | 800 |\n"
        "| keyboard | 550 |\n"
        "\n"
        "## Top 5 Customers\n"
        "\n"
        "| Customer | Revenue |\n"
        "|---|---:|\n"
        "| emma | 925 |\n"
        "| alice | 725 |\n"
        "| bob | 700 |\n"
        "\n"
        "## Revenue by Category\n"
        "\n"
        "| Category | Revenue |\n"
        "|---|---:|\n"
        "| electronics | 925 |\n"
        "| accessories | 725 |\n"
        "| furniture | 700 |"
    )

    assert actual_output == expected_output


def test_format_json() -> None:
    report = SalesReport(
        8,
        Decimal("3400.00"),
        [
            ("desk", Decimal("1125")),
            ("laptop", Decimal("800")),
            ("keyboard", Decimal("550")),
        ],
        [
            ("emma", Decimal("925")),
            ("alice", Decimal("725")),
            ("bob", Decimal("700")),
        ],
        [
            ("electronics", Decimal("925")),
            ("accessories", Decimal("725")),
            ("furniture", Decimal("700")),
        ],
    )

    actual_output = format_json(report)
    actual_data = json.loads(actual_output)

    expected_data = {
        "total_orders": 8,
        "total_revenue": "3400.00",
        "top_products": [
            {"product": "desk", "revenue": "1125.00"},
            {"product": "laptop", "revenue": "800.00"},
            {"product": "keyboard", "revenue": "550.00"},
        ],
        "top_customers": [
            {"customer": "emma", "revenue": "925.00"},
            {"customer": "alice", "revenue": "725.00"},
            {"customer": "bob", "revenue": "700.00"},
        ],
        "category_revenue": [
            {"category": "electronics", "revenue": "925.00"},
            {"category": "accessories", "revenue": "725.00"},
            {"category": "furniture", "revenue": "700.00"},
        ],
    }

    assert actual_data == expected_data

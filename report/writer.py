import json
from typing import Any

from .models import SalesReport


def format_markdown(report: SalesReport) -> str:
    """Format a sales report as a readable Markdown document.

    Args:
        report: Sales report containing the calculated sales metrics.

    Returns:
        A string containing the formatted Markdown report.
    """
    content = [
        "# Sales Report",
        "",
        "## Overview",
        f"Total orders: {report.total_orders}",
        f"Total revenue: {report.total_revenue}",
    ]

    content.extend(
        [
            "",
            "## Top 5 Products",
            "",
            "| Product | Revenue |",
            "|---|---:|",
        ]
    )

    for product, revenue in report.top_products:
        content.append(f"| {product} | {revenue} |")

    content.extend(
        [
            "",
            "## Top 5 Customers",
            "",
            "| Customer | Revenue |",
            "|---|---:|",
        ]
    )

    for customer, revenue in report.top_customers:
        content.append(f"| {customer} | {revenue} |")

    content.extend(
        [
            "",
            "## Revenue by Category",
            "",
            "| Category | Revenue |",
            "|---|---:|",
        ]
    )

    for category, revenue in report.category_revenue:
        content.append(f"| {category} | {revenue} |")

    markdown = "\n".join(content)

    return markdown


def format_json(report: SalesReport) -> str:
    """Format a sales report as a JSON string.

    Monetary values are serialized as strings with two decimal places
    to preserve their precision.

    Args:
        report: Sales report containing the calculated sales metrics.

    Returns:
        A string containing the formatted JSON report.
    """
    report_dict: dict[str, Any] = {}

    report_dict["total_orders"] = report.total_orders
    report_dict["total_revenue"] = format(report.total_revenue, ".2f")

    report_dict["top_products"] = []

    for product, revenue in report.top_products:
        report_dict["top_products"].append(
            {"product": product, "revenue": format(revenue, ".2f")}
        )

    report_dict["top_customers"] = []

    for customer, revenue in report.top_customers:
        report_dict["top_customers"].append(
            {"customer": customer, "revenue": format(revenue, ".2f")}
        )

    report_dict["category_revenue"] = []

    for category, revenue in report.category_revenue:
        report_dict["category_revenue"].append(
            {"category": category, "revenue": format(revenue, ".2f")}
        )

    json_report = json.dumps(report_dict, indent=4)
    return json_report

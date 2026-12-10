import csv
from collections.abc import Sequence
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .models import OrderLine

REQUIRED_COLUMNS = {
    "order_id",
    "date",
    "customer",
    "product",
    "category",
    "quantity",
    "price",
}


class MissingColumnsError(Exception):
    """Raised when required CSV columns are missing."""


class InvalidDataError(Exception):
    """Raised when CSV data contains invalid values."""


def validate_headers(fieldnames: Sequence[str] | None) -> None:
    """Check that all required CSV columns exist."""
    if fieldnames is None:
        raise MissingColumnsError("CSV file is empty or contains no column headers.")

    missing_columns = REQUIRED_COLUMNS.difference(fieldnames)
    if missing_columns:
        raise MissingColumnsError(
            f"Missing required columns: {', '.join(sorted(missing_columns))}"
        )


def validate_row(row: dict[str, str]) -> None:
    """Check that a CSV row contains valid required values."""
    expected_format = "%Y-%m-%d"

    try:
        parsed_date = datetime.strptime(row["date"], expected_format)
    except ValueError:
        raise InvalidDataError(f"Invalid date: {row['date']}")

    if parsed_date.strftime(expected_format) != row["date"]:
        raise InvalidDataError(f"Invalid date format: {row['date']}")

    try:
        quantity = int(row["quantity"])
    except ValueError:
        raise InvalidDataError(f"Invalid quantity: {row['quantity']}")

    if quantity <= 0:
        raise InvalidDataError(f"Quantity must be greater than zero: {row['quantity']}")

    try:
        price = Decimal(row["price"])
    except InvalidOperation:
        raise InvalidDataError(f"Invalid price: {row['price']}")

    if not price.is_finite() or price < 0:
        raise InvalidDataError(
            f"Invalid price: {row['price']}. Price must be finite and non-negative."
        )


def create_order_line(row: dict[str, str]) -> OrderLine:
    """Convert a CSV row into an OrderLine object."""
    order_line = OrderLine(
        order_id=row["order_id"],
        date=date.fromisoformat(row["date"]),
        customer=row["customer"],
        product=row["product"],
        category=row["category"],
        quantity=int(row["quantity"]),
        price=Decimal(row["price"]),
    )
    return order_line


def read_orders(csv_file: Path) -> list[OrderLine]:
    """Read order records from a CSV file.

    Args:
        csv_file: Path to the input CSV file.

    Returns:
        A list of validated OrderLine objects.
    """
    with open(csv_file, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        validate_headers(reader.fieldnames)

        records = []

        for row in reader:
            if None in row:
                raise InvalidDataError("CSV row contains unexpected extra values.")

            for column in REQUIRED_COLUMNS:
                value = row[column]

                if not value or not value.strip():
                    raise InvalidDataError(f"Required field '{column}' is empty.")

            row["order_id"] = row["order_id"].strip()
            row["date"] = row["date"].strip()
            row["customer"] = row["customer"].strip().lower()
            row["product"] = row["product"].strip().lower()
            row["category"] = row["category"].strip().lower()
            row["quantity"] = row["quantity"].strip()
            row["price"] = row["price"].strip()

            validate_row(row)
            order_line = create_order_line(row)
            records.append(order_line)

        if not records:
            raise InvalidDataError("The CSV file contains no order records.")

        return records

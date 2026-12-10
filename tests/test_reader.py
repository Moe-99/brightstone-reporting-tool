from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from report.models import OrderLine
from report.reader import InvalidDataError, MissingColumnsError, read_orders


def test_read_valid_orders() -> None:
    fixture_path = Path(__file__).parent / "fixtures" / "valid_orders.csv"
    orders = read_orders(fixture_path)

    assert len(orders) == 2

    assert orders[0] == OrderLine(
        order_id="1001",
        date=date(2026, 12, 1),
        customer="john smith",
        product="laptop",
        category="electronics",
        quantity=2,
        price=Decimal("899.99"),
    )

    assert orders[1] == OrderLine(
        order_id="1002",
        date=date(2026, 12, 2),
        customer="emma wilson",
        product="keyboard",
        category="accessories",
        quantity=1,
        price=Decimal("79.99"),
    )


def test_read_empty_orders() -> None:
    fixture_path = Path(__file__).parent / "fixtures" / "empty_orders.csv"

    with pytest.raises(InvalidDataError):
        read_orders(fixture_path)


def test_read_missing_columns() -> None:
    fixture_path = Path(__file__).parent / "fixtures" / "missing_column.csv"

    with pytest.raises(MissingColumnsError):
        read_orders(fixture_path)


def test_read_invalid_values() -> None:
    fixture_path = Path(__file__).parent / "fixtures" / "invalid_values.csv"

    with pytest.raises(InvalidDataError):
        read_orders(fixture_path)


def test_read_malformed_orders() -> None:
    fixture_path = Path(__file__).parent / "fixtures" / "malformed_orders.csv"

    with pytest.raises(InvalidDataError):
        read_orders(fixture_path)


def test_read_completely_empty_file(tmp_path: Path) -> None:
    file_path = tmp_path / "empty.csv"
    file_path.touch()

    with pytest.raises(MissingColumnsError):
        read_orders(file_path)

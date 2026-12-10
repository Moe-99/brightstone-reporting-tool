import sys
from pathlib import Path

import pytest

from report.cli import main


def test_cli_generates_markdown_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    input_file = Path("data/orders.csv")
    output_file = tmp_path / "sales.md"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "report",
            "--input",
            str(input_file),
            "--output",
            str(output_file),
            "--format",
            "markdown",
        ],
    )

    result = main()

    assert result == 0
    assert output_file.exists()
    assert "# Sales Report" in output_file.read_text(encoding="utf-8")


def test_cli_generates_json_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    input_file = Path("data/orders.csv")
    output_file = tmp_path / "sales.json"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "report",
            "--input",
            str(input_file),
            "--output",
            str(output_file),
            "--format",
            "json",
        ],
    )

    result = main()

    assert result == 0
    assert output_file.exists()
    assert '"total_revenue"' in output_file.read_text(encoding="utf-8")


def test_cli_missing_input_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    input_file = tmp_path / "nonexistent.csv"
    output_file = tmp_path / "sales.md"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "report",
            "--input",
            str(input_file),
            "--output",
            str(output_file),
            "--format",
            "markdown",
        ],
    )

    result = main()

    assert result == 1
    assert not output_file.exists()


def test_cli_invalid_csv(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    input_file = Path("tests/fixtures/invalid_values.csv")
    output_file = tmp_path / "sales.md"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "report",
            "--input",
            str(input_file),
            "--output",
            str(output_file),
            "--format",
            "markdown",
        ],
    )

    result = main()

    assert result == 1
    assert not output_file.exists()


def test_cli_output_error(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    input_file = Path("data/orders.csv")
    output_file = tmp_path / "nonexistent" / "sales.md"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "report",
            "--input",
            str(input_file),
            "--output",
            str(output_file),
            "--format",
            "markdown",
        ],
    )

    result = main()

    assert result == 2
    assert not output_file.exists()

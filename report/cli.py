import argparse
import logging
from pathlib import Path

from .models import SalesReport
from .reader import (
    InvalidDataError,
    MissingColumnsError,
    read_orders,
)
from .report import generate_sales_report
from .writer import format_json, format_markdown

logger = logging.getLogger(__name__)


def create_argument_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser.

    Returns:
        An ArgumentParser configured with the required report arguments.
    """
    parser = argparse.ArgumentParser(
        description="Generate sales reports from order CSV files."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input CSV file",
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Path to the output report",
    )

    parser.add_argument(
        "--format",
        required=True,
        choices=["markdown", "json"],
        help="Format of the output report",
    )

    return parser


def generate_report(input_path: str) -> SalesReport:
    """Read order data and generate a sales report.

    Args:
        input_path: Path to the input CSV file.

    Returns:
        A SalesReport containing the calculated sales metrics.
    """
    orders = read_orders(Path(input_path))
    return generate_sales_report(orders)


def format_report(report: SalesReport, output_format: str) -> str:
    """Format a sales report in the requested output format.

    Args:
        report: Sales report containing the calculated metrics.
        output_format: Requested format, either markdown or json.

    Returns:
        The formatted report as a string.
    """
    if output_format == "markdown":
        return format_markdown(report)

    return format_json(report)


def write_report(output_path: str, content: str) -> None:
    """Write formatted report content to an output file.

    Args:
        output_path: Path to the output report file.
        content: Formatted report content.
    """
    Path(output_path).write_text(content, encoding="utf-8")


def run_report(args: argparse.Namespace) -> int:
    """Execute the reporting workflow and handle application errors.

    Args:
        args: Parsed command-line arguments.

    Returns:
        Exit code 0 for success, 1 for input errors, or 2 for output errors.
    """
    try:
        sales_report = generate_report(args.input)
    except FileNotFoundError as error:
        logger.error("Input file not found: %s", error)
        return 1
    except PermissionError as error:
        logger.error("Cannot access input file: %s", error)
        return 1
    except MissingColumnsError as error:
        logger.error("CSV is missing required columns: %s", error)
        return 1
    except InvalidDataError as error:
        logger.error("Invalid CSV data: %s", error)
        return 1

    content = format_report(sales_report, args.format)

    try:
        write_report(args.output, content)
    except OSError as error:
        logger.error("Could not write output file: %s", error)
        return 2

    return 0


def main() -> int:
    """Configure logging and run the command-line application.

    Returns:
        The application exit code.
    """
    logging.basicConfig(
        level=logging.ERROR,
        format="%(levelname)s: %(message)s",
    )

    parser = create_argument_parser()
    args = parser.parse_args()

    return run_report(args)

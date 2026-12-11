\# Brightstone Reporting Tool



A Python command-line application that processes CSV order exports and generates sales reports in Markdown or JSON format.



The application was developed as part of the Basic Programming in Python (Advanced) assignment for the Brightstone Logistics scenario. It demonstrates modular application design, data validation, automated testing, error handling, and command-line development.



\## 1. Project Overview



The Brightstone Reporting Tool transforms raw order CSV files into structured sales reports.



It calculates key business metrics to help users understand order volume, revenue performance, product sales, customer spending, and revenue distribution across product categories.



The application supports two output formats:



\- \*\*Markdown:\*\* Human-readable reports with tables and summary metrics.

\- \*\*JSON:\*\* Structured output suitable for further processing or integration.



\## 2. Features



\- Read and process CSV order exports.

\- Validate required columns and individual records.

\- Normalize text fields and validate dates, quantities, and prices.

\- Calculate the number of unique orders and total revenue.

\- Identify the five highest-revenue products.

\- Identify the five highest-spending customers.

\- Calculate revenue per product category.

\- Generate Markdown and JSON reports.

\- Handle input and output errors with custom exceptions, logging, and exit codes.

\- Run automated tests using pytest.



\## 3. Technology Stack



| Technology | Purpose |

|---|---|

| Python 3.12+ | Core application |

| Standard library | CSV processing, Decimal arithmetic, JSON, argparse, logging, dataclasses |

| pytest | Automated testing |

| pytest-cov | Test coverage |

| Ruff | Linting and formatting |

| mypy | Static type checking |



The application has no third-party runtime dependencies. Development tools are available through the optional `dev` dependency group.



\## 4. Project Structure



```text

Brightstone-Reporting-Tool/

│

├── report/

│   ├── \_\_init\_\_.py

│   ├── \_\_main\_\_.py

│   ├── cli.py

│   ├── models.py

│   ├── reader.py

│   ├── report.py

│   └── writer.py

│

├── tests/

│   ├── fixtures/

│   ├── test\_cli.py

│   ├── test\_reader.py

│   ├── test\_report.py

│   └── test\_writer.py

│

├── data/

│   └── orders.csv

│

├── reports/

├── .gitignore

├── pyproject.toml

└── README.md

```



\### Module responsibilities



| Module | Responsibility |

|---|---|

| `cli.py` | Parses arguments and coordinates the reporting workflow. |

| `\_\_main\_\_.py` | Provides the package entry point. |

| `models.py` | Defines the `OrderLine` and `SalesReport` dataclasses. |

| `reader.py` | Reads, validates, normalizes, and converts CSV records. |

| `report.py` | Calculates sales metrics and generates the report model. |

| `writer.py` | Serializes the report into Markdown or JSON. |



\## 5. Installation and Setup



\### Prerequisites



\- Python 3.12 or later

\- Git



\### Clone the repository



```bash

git clone https://github.com/Moe-99/brightstone-reporting-tool.git

cd brightstone-reporting-tool

```



\### Create a virtual environment



\*\*Windows PowerShell:\*\*



```powershell

python -m venv .venv

.venv\\Scripts\\Activate.ps1

```



\### Install the application and development dependencies



```bash

python -m pip install --upgrade pip

pip install -e ".\[dev]"

```



\## 6. Running the Application



The application is executed as a Python module using the command-line interface.



\### Display available arguments



```bash

python -m report --help

```



\### Generate a Markdown report



```bash

python -m report --input data/orders.csv --output reports/sales.md --format markdown

```



\### Generate a JSON report



```bash

python -m report --input data/orders.csv --output reports/sales.json --format json

```



The output directory must exist before running the application.



\### Command-line arguments



| Argument | Description |

|---|---|

| `--input` | Path to the source CSV file. |

| `--output` | Path where the generated report will be saved. |

| `--format` | Output format: `markdown` or `json`. |



\### Exit codes



| Exit code | Meaning |

|---|---|

| `0` | Successful execution. |

| `1` | Input or CSV validation error. |

| `2` | Output file writing error. |



\## 7. Input Data Requirements



The application expects a CSV file containing the following columns:



| Column | Description |

|---|---|

| `order\_id` | Order identifier. |

| `date` | Order date in `YYYY-MM-DD` format. |

| `customer` | Customer name. |

| `product` | Product name. |

| `category` | Product category. |

| `quantity` | Number of units ordered; must be greater than zero. |

| `price` | Unit price; must be finite and non-negative. |



Each CSV row represents an individual order line. Multiple rows can belong to the same order.



The application validates required fields, converts values into appropriate Python types, and normalizes customer, product, and category names.



Invalid input records result in an error rather than a partially generated report.



\## 8. Reporting Metrics



The reporting layer calculates:



1\. \*\*Total orders:\*\* Number of unique order identifiers.

2\. \*\*Total revenue:\*\* Sum of quantity multiplied by unit price across all order lines.

3\. \*\*Top five products:\*\* Products ranked by total revenue.

4\. \*\*Top five customers:\*\* Customers ranked by total spending.

5\. \*\*Revenue by category:\*\* Total revenue grouped by category.



Revenue rankings use descending order, with alphabetical ordering to resolve ties.



Monetary calculations use Python's `Decimal` type rather than floating-point arithmetic.



JSON monetary values are serialized as strings with two decimal places.



\## 9. Testing and Code Quality



The project includes automated tests covering CSV reading, data validation, reporting calculations, output generation, and command-line behavior.



Run the complete test suite:



```bash

pytest

```



Run tests with coverage:



```bash

pytest --cov=report --cov-report=term-missing

```



Run code quality checks:



```bash

ruff check report tests

ruff format --check report tests

mypy report tests --strict

```



\### Verified results



The latest local verification on the merged `main` branch produced:



\- \*\*19 passing tests\*\*

\- \*\*93% overall test coverage\*\*

\- Ruff linting: passed

\- Ruff formatting: passed

\- mypy strict: passed



\## 10. Design Decisions



Several design decisions were made to keep the application modular and maintainable:



\- \*\*Dataclasses:\*\* Used to represent order lines and the final sales report.

\- \*\*Decimal:\*\* Used for monetary calculations to avoid floating-point precision issues.

\- \*\*Separation of responsibilities:\*\* CSV reading, calculations, formatting, and CLI orchestration are handled by separate modules.

\- \*\*Custom exceptions:\*\* Used to distinguish missing CSV columns from invalid data.

\- \*\*Shared reporting layer:\*\* Both output formats use the same calculated `SalesReport` object, avoiding duplicated business calculations.



\---



\*\*Author:\*\* Mohamed  

\*\*Project:\*\* Brightstone Reporting Tool  

\*\*Language:\*\* Python 3.12+


# Inventory and Reorder Manager

    A beginner-friendly but professional Python product for small businesses.

    ## Business problem solved

    Stockouts and over-ordering cost small businesses sales and cash.

    ## Target customers

    Retail stores, workshops, online sellers, and restaurant suppliers.

    ## Features

    - Validated business records with clear error messages
    - Domain calculations and management KPIs
    - Automatic business alerts
    - CSV, Excel, HTML, and PDF exports
    - Generated dashboard screenshot
    - JSON persistence with atomic writes
    - Automated tests and realistic sample data
    - Fields included: Sku, Product, Stock, Reorder Level, Unit Cost, Supplier

    ## Technology stack

    - Python 3.10+
    - openpyxl for Excel reports
    - ReportLab for PDF reports
    - Pillow for screenshot generation
    - unittest for automated testing

    ## Architecture

    ```text
    src/inventory_manager/
    |-- config.py      # Business schema, calculations, samples, and KPI rules
    |-- storage.py     # Safe JSON persistence
    |-- service.py     # Validation, calculations, KPIs, and alerts
    |-- reports.py     # CSV, Excel, HTML, PDF, and screenshot exports
    |-- features.py    # Project-specific extension
    `-- cli.py         # Command-line interface
    ```

    The configuration layer contains business rules, the service layer performs
    calculations, and reporting is isolated from storage. This makes client
    customizations safer and easier to test.

    ## Installation

    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    pip install -e .
    ```

    ## Usage

    ```bash
    python -m inventory_manager.cli demo
    python -m inventory_manager.cli summary
    python -m inventory_manager.cli alerts
    python -m inventory_manager.cli export
    ```

    Reports are written to `output/`. The sample dashboard is written to
    `screenshots/preview.png`.

    ## Screenshots

    ![Dashboard preview](screenshots/preview.png)

    ## Testing

    ```bash
    python -m unittest discover -s tests -v
    ```

    ## What to understand before selling

    - Confirm the client's required fields, currency, tax rules, and workflow.
    - Never use real private business data in a public repository.
    - Payroll, accounting, HR, and contract tools support decisions but do not
      replace certified legal, tax, or payroll advice.
    - Price customizations based on integrations, UI requirements, and ongoing
      support—not only the number of code files.
    - Demonstrate the sample workflow before promising a delivery date.

    ## Future improvements

    - Barcode scanning
- Purchase orders
- Multi-location stock
- Sales integration

    ## Freelance service

    See [SALES.md](SALES.md) for a ready Fiverr/Upwork offer and price packages.

    ## Author

    Ayoub Tayari - Computer Engineering student at RWTH Aachen University

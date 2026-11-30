
# SpendWise

A simple Python expense tracker for organizing transactions, viewing spending habits, and managing monthly budgets.

## The Problem

College students often struggle to keep track of their spending. Manually reviewing transactions can be time-consuming and makes it difficult to identify unnecessary expenses. SpendWise helps users understand where their money goes and stay within a budget.

## How It Works

Users upload a CSV file containing transaction dates, descriptions, and amounts. The application validates the data, automatically assigns categories using merchant keywords, and allows users to change categories manually.

Transactions are saved locally in a CSV file. Pandas calculates monthly spending totals, and Plotly displays spending charts. Monthly budgets are stored in a JSON file and compared against actual spending.

![System Diagram](docs/system-diagram.png)

## Tech Stack

- Python 3
- Streamlit for the user interface
- Pandas for transaction processing
- Plotly for spending charts
- CSV and JSON for local storage
- unittest for automated testing
- VS Code for development
- Git and GitHub for version control

No external APIs or database are required.

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/RutvikRajesh/SpendWise.git
cd SpendWise
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

macOS or Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 if the browser does not open automatically.

## Example Input and Output

The application accepts CSV files with the following format:

```csv
date,description,amount
2026-11-01,Starbucks,6.50
2026-11-02,Walmart,42.30
2026-11-03,Uber,15.75
```

To try the application:

1. Open the Transactions page.
2. Upload data/sample_transactions.csv.
3. Click Import Transactions.
4. Review the assigned categories or change them manually.
5. Open Dashboard and select November 2026.
6. Open Budget and save a monthly budget of $200.

Expected results using the six sample transactions:

- Total transactions: 6
- Total spending: $127.64
- Food: $18.90
- Shopping: $77.50
- Transportation: $15.75
- Entertainment: $15.49
- Remaining budget: $72.36
- Budget used: 63.8%

The Dashboard also displays a pie chart and bar chart showing spending by category.

## Testing

Run the automated tests from the project folder:

```bash
python -m unittest discover -s tests -v
```

The tests cover CSV validation, monthly spending calculations, duplicate prevention, and automatic categorization.

## Project Structure

- app.py - Main Streamlit application
- src/transactions.py - CSV validation and categorization
- src/storage.py - Transaction and budget storage
- src/analytics.py - Spending calculations
- data/ - Fictional sample transaction files
- tests/ - Automated tests
- docs/ - Project planning documents
- requirements.txt - Python dependencies

Personal transactions and saved budgets are excluded from GitHub using .gitignore.

## Roadmap

### MVP

- [x] Set up the repository and Python environment
- [x] Build the Streamlit interface
- [x] Implement CSV uploads and validation
- [x] Add manual expense categorization
- [x] Implement persistent transaction storage
- [x] Prevent duplicate transaction imports
- [x] Add monthly spending summaries and charts
- [x] Implement monthly budget tracking

### Additional Features

- [x] Automatic expense categorization
- [ ] Recurring expense detection
- [ ] Multi-month spending comparisons
- [ ] Exportable spending reports

## Development Process

The application was built incrementally using Git commits. Automatic expense categorization was developed on the feature/automatic-categorization branch and merged into main after development.

One issue encountered during development was that Pandas lost the datetime format when combining transactions with an empty DataFrame. This was fixed by consistently converting the date column before formatting and analyzing transactions.

## Limitations

- Automatic categorization uses merchant keywords and may not recognize every expense.
- Transactions with identical dates, descriptions, and amounts are treated as duplicates.
- CSV files must follow the required column format.
- Expense amounts must be nonnegative.

## Documentation

- [Eisenhower Matrix](docs/eisenhower-matrix.pdf)
- [System Diagram](docs/system-diagram.png)

## Demo

Video walkthrough will be added before final submission.


# SpendWise

A Python expense tracker that helps users organize transactions, visualize spending, and manage monthly budgets.

## The Problem

College students often struggle to keep track of their spending and understand where their money goes. Manually reviewing transactions can be time-consuming. SpendWise provides a simple way to organize expenses, understand spending patterns, and manage monthly budgets.

## How It Works

Users upload a CSV file containing transaction dates, descriptions, and amounts. The application validates the data and automatically categorizes expenses using merchant keywords. Users can also change categories manually.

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

Install Python 3 and Git before starting.

### 1. Clone the repository

```bash
git clone https://github.com/RutvikRajesh/SpendWise.git
cd SpendWise
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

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

The application accepts CSV files in the following format:

```csv
date,description,amount
2026-11-01,Starbucks,6.50
2026-11-02,Walmart,42.30
2026-11-03,Uber,15.75
2026-11-05,Chipotle,12.40
2026-11-07,Netflix,15.49
2026-11-10,Target,35.20
```

To try SpendWise:

1. Open the Transactions page.
2. Upload `data/sample_transactions.csv`.
3. Click Import Transactions.
4. Review or manually change the assigned categories.
5. Open Dashboard and select November 2026.
6. Open Budget, select November 2026, and save a $200 budget.

Expected results with the sample data:

| Measurement | Result |
|---|---:|
| Total transactions | 6 |
| Total spending | $127.64 |
| Food | $18.90 |
| Shopping | $77.50 |
| Transportation | $15.75 |
| Entertainment | $15.49 |
| Monthly budget | $200.00 |
| Remaining budget | $72.36 |
| Budget used | 63.8% |

The dashboard displays a pie chart and bar chart showing spending by category.

## Testing

Run the automated tests from the project folder:

```bash
python -m unittest discover -s tests -v
```

The tests cover CSV validation, spending calculations, duplicate prevention, automatic categorization, and preservation of manual categories.

## Project Structure

- `app.py`: Main Streamlit application
- `src/transactions.py`: CSV validation and categorization
- `src/storage.py`: Transaction and budget storage
- `src/analytics.py`: Spending calculations
- `data/`: Fictional sample transactions
- `tests/`: Automated tests
- `docs/`: Project planning documents
- `requirements.txt`: Python dependencies

Personal transactions and saved budgets are excluded from GitHub using `.gitignore`.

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

The application was developed incrementally using Git commits. Automatic expense categorization was developed on the `feature/automatic-categorization` branch and merged into `main`.

One issue encountered during development was that Pandas lost the datetime format when combining transactions with an empty DataFrame. This was fixed by handling the empty DataFrame separately and consistently converting the date column.

## Limitations

- Automatic categorization uses merchant keywords and may not recognize every expense.
- Transactions with identical dates, descriptions, and amounts are treated as duplicates.
- CSV files must contain the required columns.
- Expense amounts must be nonnegative.

## Documentation

- [Eisenhower Matrix](docs/eisenhower-matrix.pdf)
- [System Diagram](docs/system-diagram.png)

## Demo

[Watch the SpendWise video walkthrough](https://youtu.be/qzGcux4RPbI)

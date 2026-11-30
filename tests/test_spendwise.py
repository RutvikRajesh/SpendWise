
import unittest
from io import StringIO

from src.transactions import (
    load_transactions,
    add_categories,
    suggest_category
)
from src.storage import add_new_transactions
from src.analytics import (
    get_months,
    filter_by_month,
    total_spending,
    spending_by_category
)


class TestSpendWise(unittest.TestCase):

    def setUp(self):
        # Keep test data separate from saved personal transactions.
        sample = StringIO(
            "date,description,amount\n"
            "2026-11-01,Starbucks,6.50\n"
            "2026-11-02,Walmart,42.30\n"
            "2026-11-03,Uber,15.75\n"
            "2026-11-05,Chipotle,12.40\n"
            "2026-11-07,Netflix,15.49\n"
            "2026-11-10,Target,35.20\n"
        )

        self.transactions = add_categories(
            load_transactions(sample)
        )

    def test_valid_csv(self):
        self.assertEqual(len(self.transactions), 6)

    def test_missing_column(self):
        invalid = StringIO(
            "date,description\n2026-11-01,Starbucks"
        )

        with self.assertRaises(ValueError):
            load_transactions(invalid)

    def test_invalid_amount(self):
        invalid = StringIO(
            "date,description,amount\n"
            "2026-11-01,Starbucks,abc"
        )

        with self.assertRaises(ValueError):
            load_transactions(invalid)

    def test_negative_amount(self):
        invalid = StringIO(
            "date,description,amount\n"
            "2026-11-01,Starbucks,-10"
        )

        with self.assertRaises(ValueError):
            load_transactions(invalid)

    def test_invalid_date(self):
        invalid = StringIO(
            "date,description,amount\n"
            "invalid,Starbucks,6.50"
        )

        with self.assertRaises(ValueError):
            load_transactions(invalid)

    def test_infinite_amount(self):
        invalid = StringIO(
            "date,description,amount\n"
            "2026-11-01,Starbucks,inf"
        )

        with self.assertRaises(ValueError):
            load_transactions(invalid)

    def test_total_spending(self):
        self.assertAlmostEqual(
            total_spending(self.transactions), 127.64
        )

    def test_month_selection(self):
        self.assertEqual(
            get_months(self.transactions), ["2026-11"]
        )

        monthly = filter_by_month(
            self.transactions, "2026-11"
        )

        self.assertEqual(len(monthly), 6)

    def test_empty_month(self):
        monthly = filter_by_month(
            self.transactions, "2026-12"
        )

        self.assertEqual(total_spending(monthly), 0)

    def test_duplicate_prevention(self):
        combined = add_new_transactions(
            self.transactions, self.transactions
        )

        self.assertEqual(len(combined), 6)

    def test_category_totals(self):
        totals = spending_by_category(self.transactions)
        food = totals[totals["category"] == "Food"]

        self.assertAlmostEqual(
            food["amount"].iloc[0], 18.90
        )

    def test_automatic_categorization(self):
        self.assertEqual(suggest_category("Starbucks"), "Food")
        self.assertEqual(suggest_category("UBER"), "Transportation")
        self.assertEqual(suggest_category("Netflix"), "Entertainment")
        self.assertEqual(suggest_category("Amazon"), "Shopping")

    def test_unknown_merchant(self):
        self.assertEqual(
            suggest_category("Unknown Store"), "Other"
        )

    def test_manual_category_preserved(self):
        existing = self.transactions.copy()
        existing.loc[0, "category"] = "Other"

        combined = add_new_transactions(
            existing, self.transactions
        )

        self.assertEqual(
            combined.loc[0, "category"], "Other"
        )


if __name__ == "__main__":
    unittest.main()

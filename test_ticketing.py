# test_ticketing.py

import unittest
from main import calculate_total_revenue


class TestTicketing(unittest.TestCase):

    def test_revenue_with_booked_and_cancelled(self):
        tickets = [
            {
                "price": 500.0,
                "status": "Booked"
            },
            {
                "price": 300.0,
                "status": "Cancelled"
            },
            {
                "price": 500.0,
                "status": "Booked"
            }
        ]

        expected = 1000.0

        result = calculate_total_revenue(
            tickets
        )

        self.assertEqual(
            result,
            expected
        )

    def test_revenue_empty_list(self):
        tickets = []

        expected = 0.0

        result = calculate_total_revenue(
            tickets
        )

        self.assertEqual(
            result,
            expected
        )


if __name__ == "__main__":
    unittest.main()
"""Unit tests for the simple interest calculator."""

import unittest

from calculator import calculate_simple_interest


class TestSimpleInterestCalculator(unittest.TestCase):
    def test_basic_calculation(self):
        self.assertAlmostEqual(calculate_simple_interest(1000, 5, 2), 100)

    def test_decimal_values(self):
        self.assertAlmostEqual(calculate_simple_interest(1500.50, 3.5, 1.5), 78.77625)

    def test_zero_time(self):
        self.assertEqual(calculate_simple_interest(1000, 5, 0), 0)

    def test_negative_input_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_simple_interest(1000, -5, 2)


if __name__ == "__main__":
    unittest.main()

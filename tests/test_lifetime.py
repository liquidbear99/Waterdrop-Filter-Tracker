"""Regression tests for the filter replacement estimate."""

import unittest

from lifetime import estimate_lifetime


class LifetimeTests(unittest.TestCase):
    def test_capacity_limited(self):
        self.assertEqual(estimate_lifetime(180, 550, 5, 0), (110, 110, 100.0))
        self.assertEqual(estimate_lifetime(180, 550, 5, 55), (110, 55, 50.0))

    def test_time_limited(self):
        self.assertEqual(estimate_lifetime(180, 550, 2, 90), (180, 90, 50.0))

    def test_decimal_usage_keeps_countdown_aligned_with_date(self):
        for day in range(126):
            with self.subTest(day=day):
                result = estimate_lifetime(180, 550, 4.4, day)
                self.assertEqual(result.total_days, 125)
                self.assertEqual(result.remaining_days, 125 - day)

    def test_partial_days_are_rounded_down(self):
        self.assertEqual(estimate_lifetime(180, 550, 6, 90), (91, 1, 1.1))
        self.assertEqual(estimate_lifetime(180, 550, 6, 91), (91, 0, 0.0))

    def test_overdue(self):
        self.assertEqual(estimate_lifetime(180, 550, 5, 200), (110, 0, 0.0))

    def test_less_than_one_full_day(self):
        self.assertEqual(estimate_lifetime(180, 1, 2, 0), (0, 0, 0.0))

    def test_zero_usage_uses_time_limit(self):
        self.assertEqual(estimate_lifetime(180, 550, 0, 45), (180, 135, 75.0))

import unittest

from mibian import GK


class TestGKTheta(unittest.TestCase):
    def test_distinct_domestic_and_foreign_rates(self):
        def option(days):
            return GK([100, 105, 5, 1, days], volatility=25)

        days = 5 * 365
        before, today, after = option(days + 1), option(days), option(days - 1)
        for side in ('call', 'put'):
            change = (getattr(after, side + 'Price') -
                      getattr(before, side + 'Price')) / 2
            self.assertAlmostEqual(getattr(today, side + 'Theta'), change, places=8)

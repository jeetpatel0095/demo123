import unittest

from stocksense_ml.optimization import recommended_quantity


class TestReplenishment(unittest.TestCase):
    def test_shortage(self):
        self.assertEqual(recommended_quantity(200, 20, 50, 0), 170)

    def test_covered(self):
        self.assertEqual(recommended_quantity(20, 5, 40, 0), 0)

    def test_receipts(self):
        self.assertEqual(recommended_quantity(100, 10, 30, 40), 40)

    def test_invalid(self):
        for value in (-1, float("inf"), float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                recommended_quantity(200, 20, value, 0)

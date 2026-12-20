import unittest
from datetime import date, timedelta

from stocksense_ml.forecasting import forecast_daily


class TestForecasting(unittest.TestCase):
    def observations(self, n=56, value=lambda i: 20 + i * 2 + (i % 7) * 3):
        return [(date(2025, 1, 1) + timedelta(days=i), value(i)) for i in range(n)]

    def test_forecast_shape_and_nonnegative(self):
        result = forecast_daily(self.observations(), 30)
        self.assertEqual(len(result.daily_predictions), 30)
        self.assertTrue(all(x >= 0 for x in result.daily_predictions))
        self.assertLessEqual(result.validation_mae, result.baseline_mae)
        self.assertEqual(result.as_of_date, self.observations()[-1][0])

    def test_constant_demand_uses_baseline(self):
        result = forecast_daily(self.observations(value=lambda _: 4), 7)
        self.assertEqual(result.total, 28)
        self.assertEqual(result.model_name, "Seven-day mean baseline")

    def test_insufficient_history(self):
        with self.assertRaises(ValueError):
            forecast_daily(self.observations(27))

    def test_gap_and_duplicate_rejected(self):
        observations = self.observations()
        for rows in (observations[:10] + observations[11:], observations + observations[:1]):
            with self.subTest(rows=len(rows)), self.assertRaises(ValueError):
                forecast_daily(rows)

    def test_invalid_values(self):
        for value in (-1, float("nan"), float("inf")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                forecast_daily(self.observations(value=lambda _: value))

    def test_invalid_horizon(self):
        with self.assertRaises(ValueError):
            forecast_daily(self.observations(), 0)


if __name__ == "__main__":
    unittest.main()

"""Daily demand forecast with chronological holdout and naive baseline."""
from dataclasses import dataclass
from datetime import date, timedelta
from math import isfinite
from statistics import mean

from sklearn.linear_model import Ridge


@dataclass(frozen=True)
class ForecastResult:
    as_of_date: date
    daily_predictions: tuple[float, ...]
    validation_mae: float
    baseline_mae: float
    model_name: str

    @property
    def total(self) -> float:
        return sum(self.daily_predictions)


def _features(day: date, start: date) -> list[float]:
    return [(day - start).days / 30, *[float(day.weekday() == i) for i in range(7)]]


def forecast_daily(observations: list[tuple[date, float]], horizon: int = 30) -> ForecastResult:
    """Fit a ridge trend/weekday model, or retain a 7-day mean if it validates better.

    Observations must be contiguous daily demand, including zero-demand days.
    The last 7 observations are an untouched chronological validation window.
    No future demand, sales-order pipeline or stockout censoring is modeled.
    """
    if not isinstance(horizon, int) or not 1 <= horizon <= 90:
        raise ValueError("Horizon must be an integer from 1 to 90.")
    rows = sorted(observations)
    if len(rows) < 28:
        raise ValueError("At least 28 consecutive daily observations are required.")
    dates, demand = zip(*rows)
    if any(not isfinite(value) or value < 0 for value in demand):
        raise ValueError("Demand must be finite and nonnegative.")
    if any(b - a != timedelta(days=1) for a, b in zip(dates, dates[1:])):
        raise ValueError("Dates must be unique and consecutive, including zero-demand days.")
    features = [_features(day, dates[0]) for day in dates]
    train, val = demand[:-7], demand[-7:]
    model = Ridge(alpha=1.0).fit(features[:-7], train)
    validation_predictions = [max(0.0, float(x)) for x in model.predict(features[-7:])]
    ml_mae = mean(abs(a - b) for a, b in zip(val, validation_predictions))
    baseline = mean(train[-7:])
    baseline_mae = mean(abs(a - baseline) for a in val)
    if ml_mae < baseline_mae:
        model.fit(features, demand)
        future = [_features(dates[-1] + timedelta(days=i), dates[0]) for i in range(1, horizon + 1)]
        predictions = tuple(max(0.0, float(x)) for x in model.predict(future))
        name = "Ridge trend + weekday"
        selected_mae = ml_mae
    else:
        predictions = (float(mean(demand[-7:])),) * horizon
        name = "Seven-day mean baseline"
        selected_mae = baseline_mae
    return ForecastResult(dates[-1], predictions, selected_mae, baseline_mae, name)

"""Deterministic inventory arithmetic, separate from ML forecasting."""
from math import isfinite


def recommended_quantity(demand: float, safety_stock: float, on_hand: float, incoming: float) -> float:
    """Compute a planning quantity, without vendor MOQ or pack-size rounding."""
    values = (demand, safety_stock, on_hand, incoming)
    if any(not isfinite(value) or value < 0 for value in values):
        raise ValueError("All quantities must be finite and nonnegative.")
    return max(0.0, demand + safety_stock - on_hand - incoming)

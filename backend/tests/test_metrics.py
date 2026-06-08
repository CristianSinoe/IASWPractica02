import numpy as np

from app.utils.metrics import calculate_regression_metrics


def test_calculate_regression_metrics() -> None:
    metrics = calculate_regression_metrics(
        np.array([100.0, 120.0, 140.0]),
        np.array([110.0, 118.0, 135.0]),
    )

    assert round(metrics["mae"], 2) == 5.67
    assert round(metrics["rmse"], 2) == 6.56
    assert metrics["mape"] is not None


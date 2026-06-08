import math

import numpy as np


def calculate_regression_metrics(
    y_true: np.ndarray,
    y_pred: np.ndarray,
) -> dict[str, float | None]:
    y_true_arr = np.asarray(y_true).reshape(-1)
    y_pred_arr = np.asarray(y_pred).reshape(-1)
    mae = float(np.mean(np.abs(y_true_arr - y_pred_arr)))
    rmse = float(math.sqrt(np.mean(np.square(y_true_arr - y_pred_arr))))

    non_zero_mask = y_true_arr != 0
    if np.any(non_zero_mask):
        mape = float(
            np.mean(
                np.abs(
                    (y_true_arr[non_zero_mask] - y_pred_arr[non_zero_mask])
                    / y_true_arr[non_zero_mask]
                )
            )
            * 100
        )
    else:
        mape = None

    return {
        "mae": mae,
        "rmse": rmse,
        "mape": mape,
    }


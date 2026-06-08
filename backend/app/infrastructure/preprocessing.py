from typing import Any

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

from app.core.constants import DATETIME_COLUMN, TARGET_COLUMN
from app.core.exceptions import DatasetValidationError
from app.domain.interfaces import SequencePreprocessor


class TimeSeriesPreprocessor(SequencePreprocessor):
    def prepare_training_data(
        self,
        dataframe: pd.DataFrame,
        window_size: int,
        train_split: float,
    ) -> dict[str, Any]:
        values = dataframe[[TARGET_COLUMN]].astype("float32").values
        if len(values) <= window_size:
            raise DatasetValidationError(
                "El dataset no tiene suficientes registros para el window_size solicitado."
            )

        scaler = MinMaxScaler()
        scaled_values = scaler.fit_transform(values)
        x_all, y_all = self._create_sequences(scaled_values, window_size)
        split_index = int(len(x_all) * train_split)

        if split_index <= 0 or split_index >= len(x_all):
            raise DatasetValidationError(
                "train_split genera un conjunto de entrenamiento o prueba vacío."
            )

        return {
            "x_train": x_all[:split_index],
            "y_train": y_all[:split_index],
            "x_test": x_all[split_index:],
            "y_test": y_all[split_index:],
            "scaler": scaler,
            "target_index": window_size + split_index,
            "all_scaled": scaled_values,
        }

    def build_prediction_input(
        self,
        dataframe: pd.DataFrame,
        window_size: int,
    ) -> tuple[np.ndarray, MinMaxScaler, pd.Timestamp]:
        values = dataframe[[TARGET_COLUMN]].astype("float32").values
        if len(values) < window_size:
            raise DatasetValidationError(
                "No hay suficientes datos para construir la ventana de predicción."
            )

        scaler = MinMaxScaler()
        scaled_values = scaler.fit_transform(values)
        last_window = scaled_values[-window_size:]
        x_input = last_window.reshape(1, window_size, 1)
        last_timestamp = dataframe[DATETIME_COLUMN].max()
        return x_input, scaler, last_timestamp

    @staticmethod
    def _create_sequences(
        scaled_values: np.ndarray,
        window_size: int,
    ) -> tuple[np.ndarray, np.ndarray]:
        x_data: list[np.ndarray] = []
        y_data: list[float] = []

        for index in range(window_size, len(scaled_values)):
            x_data.append(scaled_values[index - window_size:index])
            y_data.append(scaled_values[index, 0])

        x_array = np.array(x_data, dtype=np.float32).reshape(-1, window_size, 1)
        y_array = np.array(y_data, dtype=np.float32)
        return x_array, y_array


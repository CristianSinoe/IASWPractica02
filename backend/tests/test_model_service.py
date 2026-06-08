from pathlib import Path
from datetime import datetime, timedelta

import numpy as np

from app.application.model_service import ModelService
from app.core.config import Settings
from app.domain.enums import ModelType
from app.schemas.model import TrainModelRequest
from app.schemas.prediction import PredictionRequest


class DateSeries:
    def __init__(self, values):
        self._values = values

    def max(self):
        return max(self._values)


class DummyDataFrame:
    def __init__(self):
        self._data = {
            "Datetime": [datetime(2024, 1, 1) + timedelta(hours=i) for i in range(64)],
            "AEP_MW": np.linspace(100.0, 200.0, num=64),
        }

    def __getitem__(self, key):
        values = self._data[key]
        if key == "Datetime":
            return DateSeries(values)
        return values


class DummyDatasetRepository:
    def load(self):
        return DummyDataFrame()


class DummyScaler:
    def inverse_transform(self, values):
        return np.array(values, dtype=float)


class DummyPreprocessor:
    def prepare_training_data(self, dataframe, window_size, train_split):
        x = np.ones((20, window_size, 1), dtype=np.float32)
        y = np.ones((20,), dtype=np.float32)
        split = int(20 * train_split)
        return {
            "x_train": x[:split],
            "y_train": y[:split],
            "x_test": x[split:],
            "y_test": y[split:],
            "scaler": DummyScaler(),
        }

    def build_prediction_input(self, dataframe, window_size):
        return np.ones((1, window_size, 1), dtype=np.float32), DummyScaler(), dataframe["Datetime"].max()


class DummyHistory:
    history = {"loss": [0.1], "val_loss": [0.2]}


class DummyModel:
    def fit(self, *args, **kwargs):
        return DummyHistory()

    def predict(self, x, verbose=0):
        return np.full((len(x), 1), 0.5, dtype=np.float32)


class DummyModelFactory:
    def create(self, model_type, window_size):
        return DummyModel()


class DummyModelRepository:
    def __init__(self):
        self.saved_metadata = None

    def save(self, model, scaler, metadata):
        self.saved_metadata = metadata
        return type(
            "Artifact",
            (),
            {
                "model_path": Path("models/model.keras"),
                "scaler_path": Path("models/scaler.pkl"),
                "metadata_path": Path("models/model.json"),
            },
        )()

    def load_latest(self, model_type, window_size):
        return DummyModel(), DummyScaler(), {
            "train_split": 0.8,
            "model_path": "models/model.keras",
        }

    def find_matching_artifact(self, model_type, window_size, training_parameters):
        return None


def build_service() -> ModelService:
    settings = Settings(models_dir=Path("models"))
    return ModelService(
        settings=settings,
        dataset_repository=DummyDatasetRepository(),
        model_repository=DummyModelRepository(),
        preprocessor=DummyPreprocessor(),
        model_factory=DummyModelFactory(),
    )


def test_train_model_returns_artifact_paths() -> None:
    service = build_service()

    response = service.train_model(
        TrainModelRequest(
            model_type=ModelType.RNN,
            window_size=24,
            epochs=1,
            batch_size=8,
            train_split=0.8,
        )
    )

    assert response.model_type == ModelType.RNN
    assert response.model_path.endswith("model.keras")


def test_predict_returns_requested_horizon() -> None:
    service = build_service()

    response = service.predict(
        PredictionRequest(model_type=ModelType.LSTM, window_size=24, horizon=3)
    )

    assert len(response.predicted_values) == 3
    assert response.unit == "MW"


def test_train_model_reuses_existing_artifact() -> None:
    repository = DummyModelRepository()

    def matching_artifact(model_type, window_size, training_parameters):
        return (
            type(
                "Artifact",
                (),
                {
                    "model_path": Path("entrenamiento/models/existing.keras"),
                    "scaler_path": Path("entrenamiento/models/existing.pkl"),
                    "metadata_path": Path("entrenamiento/models/existing.json"),
                },
            )(),
            {"training_metrics": {"loss": 0.1, "val_loss": 0.2}},
        )

    repository.find_matching_artifact = matching_artifact
    service = ModelService(
        settings=Settings(models_dir=Path("entrenamiento/models")),
        dataset_repository=DummyDatasetRepository(),
        model_repository=repository,
        preprocessor=DummyPreprocessor(),
        model_factory=DummyModelFactory(),
    )

    response = service.train_model(
        TrainModelRequest(
            model_type=ModelType.LSTM,
            window_size=24,
            epochs=10,
            batch_size=32,
            train_split=0.8,
        )
    )

    assert response.reused_existing is True
    assert response.model_path.endswith("existing.keras")

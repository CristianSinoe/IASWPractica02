import logging
from datetime import timedelta
import numpy as np

from app.core.config import Settings
from app.domain.enums import ModelType
from app.domain.interfaces import DatasetRepository, ModelRepository, SequencePreprocessor
from app.infrastructure.model_factory import KerasModelFactory
from app.schemas.model import EvaluateModelResponse, TrainModelRequest, TrainModelResponse
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.utils.metrics import calculate_regression_metrics

logger = logging.getLogger(__name__)


class ModelService:
    def __init__(
        self,
        settings: Settings,
        dataset_repository: DatasetRepository,
        model_repository: ModelRepository,
        preprocessor: SequencePreprocessor,
        model_factory: KerasModelFactory,
    ) -> None:
        self._settings = settings
        self._dataset_repository = dataset_repository
        self._model_repository = model_repository
        self._preprocessor = preprocessor
        self._model_factory = model_factory

    def train_model(self, request: TrainModelRequest) -> TrainModelResponse:
        training_parameters = {
            "model_type": request.model_type.value,
            "window_size": request.window_size,
            "epochs": request.epochs,
            "batch_size": request.batch_size,
            "train_split": request.train_split,
            "dataset_file": self._settings.dataset_filename,
        }
        existing_artifact = self._model_repository.find_matching_artifact(
            model_type=request.model_type.value,
            window_size=request.window_size,
            training_parameters=training_parameters,
        )
        if existing_artifact is not None:
            artifact, metadata = existing_artifact
            logger.info(
                "Reusing trained model for %s with window_size=%s from %s",
                request.model_type,
                request.window_size,
                artifact.model_path,
            )
            return TrainModelResponse(
                model_type=request.model_type,
                parameters={
                    "window_size": request.window_size,
                    "epochs": request.epochs,
                    "batch_size": request.batch_size,
                    "train_split": request.train_split,
                },
                training_metrics=metadata.get("training_metrics", {}),
                model_path=str(artifact.model_path),
                scaler_path=str(artifact.scaler_path),
                metadata_path=str(artifact.metadata_path),
                reused_existing=True,
            )

        dataframe = self._dataset_repository.load()
        prepared = self._preprocessor.prepare_training_data(
            dataframe=dataframe,
            window_size=request.window_size,
            train_split=request.train_split,
        )

        model = self._model_factory.create(request.model_type, request.window_size)
        history = model.fit(
            prepared["x_train"],
            prepared["y_train"],
            epochs=request.epochs,
            batch_size=request.batch_size,
            validation_data=(prepared["x_test"], prepared["y_test"]),
            verbose=0,
        )

        scaled_predictions = model.predict(prepared["x_test"], verbose=0)
        y_test_inverse = prepared["scaler"].inverse_transform(prepared["y_test"].reshape(-1, 1))
        y_pred_inverse = prepared["scaler"].inverse_transform(scaled_predictions)
        metrics = calculate_regression_metrics(y_test_inverse, y_pred_inverse)
        metrics["loss"] = float(history.history["loss"][-1])
        if "val_loss" in history.history:
            metrics["val_loss"] = float(history.history["val_loss"][-1])

        metadata = {
            **training_parameters,
            "training_metrics": metrics,
        }
        artifact = self._model_repository.save(
            model=model,
            scaler=prepared["scaler"],
            metadata=metadata,
        )

        logger.info("Model %s trained and stored at %s", request.model_type, artifact.model_path)
        return TrainModelResponse(
            model_type=request.model_type,
            parameters={
                "window_size": request.window_size,
                "epochs": request.epochs,
                "batch_size": request.batch_size,
                "train_split": request.train_split,
            },
            training_metrics=metrics,
            model_path=str(artifact.model_path),
            scaler_path=str(artifact.scaler_path),
            metadata_path=str(artifact.metadata_path),
            reused_existing=False,
        )

    def evaluate_model(self, model_type: ModelType, window_size: int) -> EvaluateModelResponse:
        dataframe = self._dataset_repository.load()
        model, scaler, metadata = self._model_repository.load_latest(model_type.value, window_size)
        prepared = self._preprocessor.prepare_training_data(
            dataframe=dataframe,
            window_size=window_size,
            train_split=metadata["train_split"],
        )

        predictions_scaled = model.predict(prepared["x_test"], verbose=0)
        y_test_inverse = scaler.inverse_transform(prepared["y_test"].reshape(-1, 1))
        y_pred_inverse = scaler.inverse_transform(predictions_scaled)
        metrics = calculate_regression_metrics(y_test_inverse, y_pred_inverse)
        return EvaluateModelResponse(
            model_type=model_type,
            window_size=window_size,
            model_path=metadata["model_path"],
            metrics=metrics,
        )

    def predict(self, request: PredictionRequest) -> PredictionResponse:
        dataframe = self._dataset_repository.load()
        model, scaler, _ = self._model_repository.load_latest(
            request.model_type.value,
            request.window_size,
        )
        x_input, fitted_scaler, last_timestamp = self._preprocessor.build_prediction_input(
            dataframe=dataframe,
            window_size=request.window_size,
        )
        scaler_to_use = scaler if scaler is not None else fitted_scaler

        predictions: list[float] = []
        timestamps: list[str] = []
        current_window = np.copy(x_input)

        for step in range(1, request.horizon + 1):
            next_scaled_value = model.predict(current_window, verbose=0)[0][0]
            next_value = float(scaler_to_use.inverse_transform([[next_scaled_value]])[0][0])
            predictions.append(next_value)

            next_timestamp = last_timestamp + timedelta(hours=step)
            timestamps.append(next_timestamp.isoformat())

            rolled_window = np.roll(current_window[0, :, 0], -1)
            rolled_window[-1] = next_scaled_value
            current_window = rolled_window.reshape(1, request.window_size, 1)

        return PredictionResponse(
            model_type=request.model_type,
            window_size=request.window_size,
            horizon=request.horizon,
            unit=self._settings.default_unit,
            future_timestamps=timestamps,
            predicted_values=predictions,
        )

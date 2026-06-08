import json
import logging
import pickle
from datetime import datetime
from pathlib import Path
from typing import Any

from app.core.constants import (
    METADATA_FILENAME_TEMPLATE,
    MODEL_FILENAME_TEMPLATE,
    SCALER_FILENAME_TEMPLATE,
    TIMESTAMP_FORMAT,
)
from app.core.exceptions import ModelArtifactError, ResourceNotFoundError
from app.domain.entities import ModelArtifact
from app.domain.interfaces import ModelRepository

logger = logging.getLogger(__name__)


class FileSystemModelRepository(ModelRepository):
    def __init__(self, models_dir: Path) -> None:
        self._models_dir = models_dir
        self._models_dir.mkdir(parents=True, exist_ok=True)

    def save(
        self,
        model: Any,
        scaler: Any,
        metadata: dict[str, Any],
    ) -> ModelArtifact:
        timestamp = datetime.utcnow().strftime(TIMESTAMP_FORMAT)
        model_type = metadata["model_type"]
        window_size = metadata["window_size"]

        model_path = self._models_dir / MODEL_FILENAME_TEMPLATE.format(
            model_type=model_type,
            window_size=window_size,
            timestamp=timestamp,
        )
        scaler_path = self._models_dir / SCALER_FILENAME_TEMPLATE.format(
            model_type=model_type,
            window_size=window_size,
            timestamp=timestamp,
        )
        metadata_path = self._models_dir / METADATA_FILENAME_TEMPLATE.format(
            model_type=model_type,
            window_size=window_size,
            timestamp=timestamp,
        )

        metadata_to_store = {
            **metadata,
            "model_filename": model_path.name,
            "scaler_filename": scaler_path.name,
            "metadata_filename": metadata_path.name,
        }

        logger.info("Saving model artifact to %s", model_path)
        model.save(model_path)
        with scaler_path.open("wb") as scaler_file:
            pickle.dump(scaler, scaler_file)
        with metadata_path.open("w", encoding="utf-8") as metadata_file:
            json.dump(metadata_to_store, metadata_file, indent=2)

        return ModelArtifact(
            model_type=model_type,
            window_size=window_size,
            model_path=model_path,
            scaler_path=scaler_path,
            metadata_path=metadata_path,
            metrics=metadata_to_store.get("training_metrics", {}),
        )

    def load_latest(self, model_type: str, window_size: int) -> tuple[Any, Any, dict[str, Any]]:
        from tensorflow.keras.models import load_model

        pattern = f"{model_type}_ws{window_size}_*.json"
        metadata_files = sorted(self._models_dir.glob(pattern))
        if not metadata_files:
            raise ResourceNotFoundError(
                f"No se encontró un modelo guardado para type={model_type} y window_size={window_size}"
            )

        metadata_path = metadata_files[-1]
        with metadata_path.open("r", encoding="utf-8") as metadata_file:
            metadata = json.load(metadata_file)

        model_path = self._models_dir / metadata["model_filename"]
        scaler_path = self._models_dir / metadata["scaler_filename"]

        if not model_path.exists() or not scaler_path.exists():
            raise ModelArtifactError("Los artefactos del modelo guardado están incompletos.")

        model = load_model(model_path)
        with scaler_path.open("rb") as scaler_file:
            scaler = pickle.load(scaler_file)

        metadata["model_path"] = str(model_path)
        metadata["scaler_path"] = str(scaler_path)
        metadata["metadata_path"] = str(metadata_path)
        return model, scaler, metadata

    def find_matching_artifact(
        self,
        model_type: str,
        window_size: int,
        training_parameters: dict[str, Any],
    ) -> tuple[ModelArtifact, dict[str, Any]] | None:
        pattern = f"{model_type}_ws{window_size}_*.json"
        metadata_files = sorted(self._models_dir.glob(pattern), reverse=True)

        for metadata_path in metadata_files:
            with metadata_path.open("r", encoding="utf-8") as metadata_file:
                metadata = json.load(metadata_file)

            if not self._matches_training_parameters(metadata, training_parameters):
                continue

            model_path = self._models_dir / metadata["model_filename"]
            scaler_path = self._models_dir / metadata["scaler_filename"]
            if not model_path.exists() or not scaler_path.exists():
                logger.warning("Skipping incomplete model artifact described by %s", metadata_path)
                continue

            metadata["model_path"] = str(model_path)
            metadata["scaler_path"] = str(scaler_path)
            metadata["metadata_path"] = str(metadata_path)
            return (
                ModelArtifact(
                    model_type=model_type,
                    window_size=window_size,
                    model_path=model_path,
                    scaler_path=scaler_path,
                    metadata_path=metadata_path,
                    metrics=metadata.get("training_metrics", {}),
                ),
                metadata,
            )

        return None

    @staticmethod
    def _matches_training_parameters(
        metadata: dict[str, Any],
        training_parameters: dict[str, Any],
    ) -> bool:
        return all(metadata.get(key) == value for key, value in training_parameters.items())

from abc import ABC, abstractmethod
from typing import Any

import numpy as np

from app.domain.entities import DatasetSummary, ModelArtifact


class DatasetRepository(ABC):
    @abstractmethod
    def load(self) -> Any:
        raise NotImplementedError

    @abstractmethod
    def get_summary(self) -> DatasetSummary:
        raise NotImplementedError


class ModelRepository(ABC):
    @abstractmethod
    def save(
        self,
        model: Any,
        scaler: Any,
        metadata: dict[str, Any],
    ) -> ModelArtifact:
        raise NotImplementedError

    @abstractmethod
    def load_latest(self, model_type: str, window_size: int) -> tuple[Any, Any, dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    def find_matching_artifact(
        self,
        model_type: str,
        window_size: int,
        training_parameters: dict[str, Any],
    ) -> tuple[ModelArtifact, dict[str, Any]] | None:
        raise NotImplementedError


class SequencePreprocessor(ABC):
    @abstractmethod
    def prepare_training_data(
        self,
        dataframe: Any,
        window_size: int,
        train_split: float,
    ) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    def build_prediction_input(
        self,
        dataframe: Any,
        window_size: int,
    ) -> tuple[np.ndarray, Any, Any]:
        raise NotImplementedError

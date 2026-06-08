from functools import lru_cache

from app.application.dataset_service import DatasetService
from app.application.model_service import ModelService
from app.core.config import get_settings
from app.domain.interfaces import DatasetRepository, ModelRepository, SequencePreprocessor
from app.infrastructure.dataset_repository import CsvDatasetRepository
from app.infrastructure.model_factory import KerasModelFactory
from app.infrastructure.model_repository import FileSystemModelRepository
from app.infrastructure.preprocessing import TimeSeriesPreprocessor


@lru_cache
def get_dataset_repository() -> DatasetRepository:
    return CsvDatasetRepository(get_settings())


@lru_cache
def get_model_repository() -> ModelRepository:
    settings = get_settings()
    return FileSystemModelRepository(settings.models_dir)


@lru_cache
def get_preprocessor() -> SequencePreprocessor:
    return TimeSeriesPreprocessor()


@lru_cache
def get_model_factory() -> KerasModelFactory:
    return KerasModelFactory(get_settings())


def get_dataset_service() -> DatasetService:
    return DatasetService(get_dataset_repository())


def get_model_service() -> ModelService:
    return ModelService(
        settings=get_settings(),
        dataset_repository=get_dataset_repository(),
        model_repository=get_model_repository(),
        preprocessor=get_preprocessor(),
        model_factory=get_model_factory(),
    )

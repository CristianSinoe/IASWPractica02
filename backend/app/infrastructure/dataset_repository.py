import logging

import pandas as pd

from app.core.config import Settings
from app.core.constants import DATETIME_COLUMN, TARGET_COLUMN
from app.core.exceptions import DatasetValidationError, ResourceNotFoundError
from app.domain.entities import DatasetSummary
from app.domain.interfaces import DatasetRepository

logger = logging.getLogger(__name__)


class CsvDatasetRepository(DatasetRepository):
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def load(self) -> pd.DataFrame:
        dataset_path = self._settings.dataset_path
        if not dataset_path.exists():
            raise ResourceNotFoundError(f"No se encontró el dataset en {dataset_path}")

        logger.info("Loading dataset from %s", dataset_path)
        dataframe = pd.read_csv(dataset_path)
        self._validate_columns(dataframe)
        dataframe[DATETIME_COLUMN] = pd.to_datetime(dataframe[DATETIME_COLUMN], errors="coerce")
        if dataframe[DATETIME_COLUMN].isnull().any():
            raise DatasetValidationError(
                "La columna Datetime contiene valores inválidos o no convertibles a fecha."
            )
        dataframe = dataframe.sort_values(DATETIME_COLUMN).reset_index(drop=True)
        return dataframe

    def get_summary(self) -> DatasetSummary:
        dataframe = self.load()
        return DatasetSummary(
            file_name=self._settings.dataset_filename,
            rows=len(dataframe),
            columns=list(dataframe.columns),
            min_datetime=dataframe[DATETIME_COLUMN].min().isoformat(),
            max_datetime=dataframe[DATETIME_COLUMN].max().isoformat(),
            null_values=dataframe.isnull().sum().astype(int).to_dict(),
            sample_rows=dataframe.head(self._settings.sample_rows).assign(
                **{DATETIME_COLUMN: lambda df: df[DATETIME_COLUMN].astype(str)}
            ).to_dict(orient="records"),
        )

    @staticmethod
    def _validate_columns(dataframe: pd.DataFrame) -> None:
        required_columns = {DATETIME_COLUMN, TARGET_COLUMN}
        missing_columns = required_columns.difference(dataframe.columns)
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise DatasetValidationError(
                f"El dataset debe contener las columnas requeridas: {missing}"
            )

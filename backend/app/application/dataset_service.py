from app.domain.interfaces import DatasetRepository
from app.schemas.dataset import DatasetSummaryResponse


class DatasetService:
    def __init__(self, dataset_repository: DatasetRepository) -> None:
        self._dataset_repository = dataset_repository

    def get_summary(self) -> DatasetSummaryResponse:
        summary = self._dataset_repository.get_summary()
        return DatasetSummaryResponse(
            file_name=summary.file_name,
            rows=summary.rows,
            columns=summary.columns,
            min_datetime=summary.min_datetime,
            max_datetime=summary.max_datetime,
            null_values=summary.null_values,
            sample_rows=summary.sample_rows,
        )


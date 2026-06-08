from app.application.dataset_service import DatasetService
from app.domain.entities import DatasetSummary


class DummyDatasetRepository:
    def get_summary(self) -> DatasetSummary:
        return DatasetSummary(
            file_name="AEP_hourly.csv",
            rows=10,
            columns=["Datetime", "AEP_MW"],
            min_datetime="2024-01-01T00:00:00",
            max_datetime="2024-01-01T09:00:00",
            null_values={"Datetime": 0, "AEP_MW": 0},
            sample_rows=[{"Datetime": "2024-01-01 00:00:00", "AEP_MW": 100.0}],
        )


def test_dataset_service_returns_summary_response() -> None:
    service = DatasetService(DummyDatasetRepository())

    response = service.get_summary()

    assert response.file_name == "AEP_hourly.csv"
    assert response.rows == 10
    assert response.columns == ["Datetime", "AEP_MW"]


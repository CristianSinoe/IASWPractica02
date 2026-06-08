from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class DatasetSummary:
    file_name: str
    rows: int
    columns: list[str]
    min_datetime: str
    max_datetime: str
    null_values: dict[str, int]
    sample_rows: list[dict[str, Any]]


@dataclass(frozen=True)
class TrainingMetrics:
    loss: float
    mae: float
    rmse: float
    mape: float | None


@dataclass(frozen=True)
class ModelArtifact:
    model_type: str
    window_size: int
    model_path: Path
    scaler_path: Path
    metadata_path: Path
    metrics: dict[str, float | int | str | None]


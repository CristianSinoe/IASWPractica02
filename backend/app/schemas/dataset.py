from typing import Any

from pydantic import BaseModel


class DatasetSummaryResponse(BaseModel):
    file_name: str
    rows: int
    columns: list[str]
    min_datetime: str
    max_datetime: str
    null_values: dict[str, int]
    sample_rows: list[dict[str, Any]]


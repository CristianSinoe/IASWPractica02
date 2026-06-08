from pydantic import BaseModel, Field, field_validator

from app.domain.enums import ModelType


class TrainModelRequest(BaseModel):
    model_type: ModelType
    window_size: int = Field(..., gt=0)
    epochs: int = Field(..., gt=0)
    batch_size: int = Field(..., gt=0)
    train_split: float = Field(..., gt=0, lt=1)


class TrainModelResponse(BaseModel):
    model_type: ModelType
    parameters: dict[str, int | float | str]
    training_metrics: dict[str, float | None]
    model_path: str
    scaler_path: str
    metadata_path: str
    reused_existing: bool = False


class EvaluateModelResponse(BaseModel):
    model_type: ModelType
    window_size: int
    model_path: str
    metrics: dict[str, float | None]


class EvaluateModelQuery(BaseModel):
    model_type: ModelType
    window_size: int = Field(..., gt=0)

    @field_validator("window_size")
    @classmethod
    def validate_window_size(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("window_size must be greater than 0")
        return value

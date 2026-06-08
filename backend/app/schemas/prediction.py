from pydantic import BaseModel, Field

from app.domain.enums import ModelType


class PredictionRequest(BaseModel):
    model_type: ModelType
    window_size: int = Field(..., gt=0)
    horizon: int = Field(..., gt=0, le=168)


class PredictionResponse(BaseModel):
    model_type: ModelType
    window_size: int
    horizon: int
    unit: str
    future_timestamps: list[str]
    predicted_values: list[float]


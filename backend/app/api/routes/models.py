from fastapi import APIRouter, Depends, Query

from app.api.dependencies import get_model_service
from app.application.model_service import ModelService
from app.domain.enums import ModelType
from app.schemas.model import EvaluateModelResponse, TrainModelRequest, TrainModelResponse

router = APIRouter(prefix="/models", tags=["Models"])


@router.post("/train", response_model=TrainModelResponse)
def train_model(
    request: TrainModelRequest,
    service: ModelService = Depends(get_model_service),
) -> TrainModelResponse:
    return service.train_model(request)


@router.get("/evaluate", response_model=EvaluateModelResponse)
def evaluate_model(
    model_type: ModelType = Query(...),
    window_size: int = Query(..., gt=0),
    service: ModelService = Depends(get_model_service),
) -> EvaluateModelResponse:
    return service.evaluate_model(model_type=model_type, window_size=window_size)


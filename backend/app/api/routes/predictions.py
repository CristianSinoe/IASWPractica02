from fastapi import APIRouter, Depends

from app.api.dependencies import get_model_service
from app.application.model_service import ModelService
from app.schemas.prediction import PredictionRequest, PredictionResponse

router = APIRouter(tags=["Predictions"])


@router.post("/predictions", response_model=PredictionResponse)
def predict(
    request: PredictionRequest,
    service: ModelService = Depends(get_model_service),
) -> PredictionResponse:
    return service.predict(request)


from fastapi import APIRouter, Depends

from app.api.dependencies import get_dataset_service
from app.application.dataset_service import DatasetService
from app.schemas.dataset import DatasetSummaryResponse

router = APIRouter(prefix="/dataset", tags=["Dataset"])


@router.get("/summary", response_model=DatasetSummaryResponse)
def dataset_summary(
    service: DatasetService = Depends(get_dataset_service),
) -> DatasetSummaryResponse:
    return service.get_summary()


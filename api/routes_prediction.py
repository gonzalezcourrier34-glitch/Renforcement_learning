from fastapi import APIRouter

from services.schemas_pydantic import Observation, Prediction
from services.prediction_services import prediction_service

router = APIRouter(
    prefix="/prediction",
    tags=["Prediction"]
)

@router.post("/", response_model=Prediction)
def predict(data: Observation):
    return prediction_service.predict(data)
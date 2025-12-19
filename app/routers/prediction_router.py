from fastapi import APIRouter
from app.models.schemas import TicketRequest, TicketResponse
from app.services.ml_model_service import predict_ticket

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"]
)

@router.post("/", response_model=TicketResponse)
def predict(ticket: TicketRequest):
    team, confidence = predict_ticket(ticket)
    return {
        "predicted_team": team,
        "confidence": confidence
    }

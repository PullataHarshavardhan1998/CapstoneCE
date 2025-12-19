from pydantic import BaseModel

class TicketRequest(BaseModel):
    ticket_subject: str
    ticket_body: str
    product_module: str
    customer_tier: str
    priority: str

class TicketResponse(BaseModel):
    predicted_team: str
    confidence: float

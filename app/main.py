from fastapi import FastAPI
from app.routers import prediction_router, data_router

app = FastAPI(title="Customer Ticket Routing API")

@app.get("/health")
def health_check():
    return {"status": "ok"}

app.include_router(prediction_router.router)
app.include_router(data_router.router)


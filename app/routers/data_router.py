from fastapi import APIRouter
import pandas as pd

router = APIRouter(
    prefix="/data",
    tags=["Dataset"]
)

@router.get("/sample")
def get_sample_data():
    df = pd.read_csv("data/customer_tickets.csv")
    return df.head(10).to_dict(orient="records")


import joblib
import pandas as pd
import re

MODEL_PATH = "models/ticket_classifier.pkl"

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z0-9 ]", "", text)
    return text

def predict_ticket(ticket):
    model = joblib.load(MODEL_PATH)

    df = pd.DataFrame([ticket.dict()])
    df["text"] = (
        df["ticket_subject"].apply(clean_text)
        + " "
        + df["ticket_body"].apply(clean_text)
    )

    prediction = model.predict(df)[0]
    confidence = max(model.predict_proba(df)[0])

    return prediction, round(confidence, 2)
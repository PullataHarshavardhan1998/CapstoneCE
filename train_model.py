import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("data/customer_tickets.csv")

df["text"] = df["ticket_subject"] + " " + df["ticket_body"]

X = df[["text", "product_module", "customer_tier", "priority"]]
y = df["assigned_team"]

preprocessor = ColumnTransformer(
    transformers=[
        ("text", TfidfVectorizer(max_features=3000), "text"),
        ("cat", OneHotEncoder(handle_unknown="ignore"),
         ["product_module", "customer_tier", "priority"])
    ]
)

pipeline = Pipeline(
    steps=[
        ("features", preprocessor),
        ("model", LogisticRegression(max_iter=1000))
    ]
)

pipeline.fit(X, y)

joblib.dump(pipeline, "models/ticket_classifier.pkl")

print("Model Train Completed")

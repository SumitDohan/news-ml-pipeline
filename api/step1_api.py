from fastapi import FastAPI
from pydantic import BaseModel

from api.step2_model_loader import load_model
from api.step3_predictor import predict_news


app = FastAPI(title="News ML API")

# Load model once at startup
model = load_model()


class News(BaseModel):
    title: str


@app.get("/")
def home():
    return {"status": "Sumit API Running"}


@app.post("/predict")
def predict(data: News):

    result = predict_news(model, data.title)

    return result

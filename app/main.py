from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI(title="Multilingual NLP API", version="0.1.0")

# Lazy init (small models to keep footprint modest)
translator = pipeline("translation", model="Helsinki-NLP/opus-mt-mul-en")
sentiment = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")

class TextIn(BaseModel):
    text: str

@app.post("/translate/en")
def translate_to_en(payload: TextIn):
    out = translator(payload.text)
    return {"translation": out[0]["translation_text"]}

@app.post("/sentiment")
def analyze_sentiment(payload: TextIn):
    out = sentiment(payload.text)
    return {"label": out[0]["label"], "score": float(out[0]["score"])}

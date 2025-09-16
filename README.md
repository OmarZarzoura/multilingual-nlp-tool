# Multilingual NLP Tool

**Features:** Translation and sentiment across Arabic, English, French, German, Spanish.  
**Stack:** FastAPI + HuggingFace Transformers + Docker + CI

> Models are configured to use small defaults; you can swap in larger models later.

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Test
```bash
pytest -q
```

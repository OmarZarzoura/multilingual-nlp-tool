from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_translation():
    r = client.post("/translate/en", json={"text":"Bonjour"})
    assert r.status_code == 200
    assert "translation" in r.json()

def test_sentiment():
    r = client.post("/sentiment", json={"text":"C'est super!"})
    assert r.status_code == 200
    assert "label" in r.json()

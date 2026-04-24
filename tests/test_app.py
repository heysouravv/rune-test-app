from fastapi.testclient import TestClient
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from app import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200


def test_add():
    r = client.post("/add?a=2&b=3")
    assert r.json()["result"] == 5


def test_divide():
    r = client.post("/divide?a=10&b=2")
    assert r.json()["result"] == 5


def test_divide_by_zero():
    r = client.post("/divide?a=10&b=0")
    assert r.status_code == 400


def test_multiply():
    r = client.post("/multiply?a=3&b=4")
    assert r.json()["result"] == 12

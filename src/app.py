"""Simple calculator API — has bugs for the daemon to find."""
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/add")
def add(a: float, b: float):
    return {"result": a + b}


@app.post("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Division by zero")
    return {"result": a / b}


@app.post("/multiply")
def multiply(a: float, b: float):
    return {"result": a * b}

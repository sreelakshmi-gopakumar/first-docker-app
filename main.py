from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(title="Hello DevOps API")

@app.get("/")
def root():
    return {"message": "Hello! Your API is running."}

@app.get("/health")
def health():
    return {"status": "ok", "time_utc": datetime.now(timezone.utc).isoformat()}

@app.get("/hello")
def hello(name: str = "there"):
    return {"message": f"Hello, {name}!"}

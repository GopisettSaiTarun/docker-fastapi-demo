@app.get("/about")
def about():
    return {
        "project": "Docker Demo API",
        "version": "1.0.0",
        "author": "Gopisetti Sai Tarun"
    }
from fastapi import FastAPI

app = FastAPI(
    title="Docker Demo API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Docker Demo API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
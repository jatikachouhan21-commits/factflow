from fastapi import FastAPI

app = FastAPI(
    title="FactFlow API",
    description="Backend API for FactFlow",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "project": "FactFlow",
        "status": "Running",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }
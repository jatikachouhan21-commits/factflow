from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="FactFlow API",
    description="AI-powered Fact Checking API",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Welcome to FactFlow API"
    } 
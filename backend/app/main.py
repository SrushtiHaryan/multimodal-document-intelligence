from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Multimodal Document Intelligence API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods="*",
    allow_headers=["*"]
)

@app.get("/")
async def root():
    return {
        "message": "Multimodal Document Intelligence API",
        "version": settings.APP_VERSION,
        "status": "running"

    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }

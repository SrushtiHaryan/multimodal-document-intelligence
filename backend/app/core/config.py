from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "Multimodal Document Intelligence"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    
    OLLAMA_BASE_URL: str = "http://localhost:11434/"
    DEFAULT_LLM_MODEL: str = "llama3.1:8b"
    DEFAULT_VISION_MODEL: str = "llava:latest"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    CHROMA_PERSIST_DIR: str = "./chroma_db"
    
    MAX_UPLOAD_SIZE_MB: int = 50
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings() 
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "Multimodal Document Intelligence"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    
    OLLAMA_BASE_URL: str = ""
    DEFAULT_LLM_MODEL: str = ""
    DEFAULT_VISION_MODEL: str = ""
    EMBEDDING_MODEL: str = ""
    
    CHROMA_PERSIST_DIR: str = ""
    
    MAX_UPLOAD_SIZE_MB: int = 0
    CHUNK_SIZE: int = 0
    CHUNK_OVERLAP: int = 0
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings() 
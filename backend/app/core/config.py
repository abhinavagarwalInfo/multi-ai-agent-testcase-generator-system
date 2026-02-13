"""
Core configuration settings for the QA Test Case Generator
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "QA Test Case Generator"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Ollama Configuration
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama2"
    EMBEDDING_MODEL: str = "nomic-embed-text"
    OLLAMA_TIMEOUT: int = 300
    
    # ChromaDB Configuration
    CHROMADB_PATH: str = "./data/chromadb"
    CHROMADB_COLLECTION: str = "qa_documents"
    
    # RAG Configuration
    CHUNK_SIZE: int = 800  # Reduced for faster processing
    CHUNK_OVERLAP: int = 150  # Reduced overlap
    TOP_K_RETRIEVAL: int = 3  # Reduced from 5 for speed
    
    # File Upload
    UPLOAD_DIR: str = "./data/uploads"
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS: set = {".pdf", ".docx", ".txt", ".png", ".jpg", ".jpeg"}
    
    # Export Configuration
    EXPORT_DIR: str = "./data/exports"
    
    # Figma
    FIGMA_ACCESS_TOKEN: Optional[str] = None
    
    # Agent Configuration
    MAX_WORKERS: int = 4
    AGENT_TIMEOUT: int = 300
    
    # Test Case Generation
    MAX_TEST_CASES_PER_FEATURE: int = 10
    MIN_TEST_CASES_PER_FEATURE: int = 3
    
    # Priority Thresholds
    HIGH_PRIORITY_KEYWORDS: list = [
        "critical", "security", "authentication", "payment", "data loss",
        "user safety", "compliance", "login", "signup"
    ]
    MEDIUM_PRIORITY_KEYWORDS: list = [
        "important", "user experience", "performance", "validation",
        "notification", "search", "filter"
    ]
    
    # OCR Configuration (if needed)
    TESSERACT_CMD: Optional[str] = None  # Set path if not in PATH
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "./logs/app.log"
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"  # Ignore extra fields in .env


# Create global settings instance
settings = Settings()

# Create necessary directories
os.makedirs(settings.CHROMADB_PATH, exist_ok=True)
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.EXPORT_DIR, exist_ok=True)
os.makedirs("./logs", exist_ok=True)

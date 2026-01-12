"""Configuration management for the support chatbot."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration."""
    
    # Local LLM Settings (Ollama)
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")  # or mistral, phi, etc.
    
    # Local Embedding Model (sentence-transformers)
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    
    # Paths
    BASE_DIR = Path(__file__).parent
    DATA_DIR = BASE_DIR / "data"
    KB_STORAGE_DIR = DATA_DIR / "kb_articles"
    CHROMA_PERSIST_DIR = DATA_DIR / "chroma_db"
    MODELS_DIR = DATA_DIR / "models"  # Cache for downloaded models
    
    # Application Settings
    MAX_RESULTS = int(os.getenv("MAX_RESULTS", "5"))
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    LLM_TEMPERATURE = 0.7
    LLM_MAX_TOKENS = 500
    
    @classmethod
    def ensure_directories(cls):
        """Create necessary directories if they don't exist."""
        cls.DATA_DIR.mkdir(exist_ok=True)
        cls.KB_STORAGE_DIR.mkdir(exist_ok=True)
        cls.CHROMA_PERSIST_DIR.mkdir(exist_ok=True)
        cls.MODELS_DIR.mkdir(exist_ok=True)

# Initialize directories
Config.ensure_directories()

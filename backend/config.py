import os
from pathlib import Path
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    USE_OLLAMA_FALLBACK: bool = os.getenv("USE_OLLAMA_FALLBACK", "True").lower() == "true"
    OLLAMA_URL: str = os.getenv("OLLAMA_URL", "http://localhost:11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3")
    EMBEDDINGS_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    FAISS_INDEX_PATH: str = str(BASE_DIR / "embeddings" / "faiss_index")
    DATA_DIR: str = str(BASE_DIR / "data")
    SAMPLE_DATA_FILE: str = str(BASE_DIR / "data" / "sample_data.json")

settings = Settings()

if not settings.GROQ_API_KEY:
    print("Warning: GROQ_API_KEY is not set. The chatbot will rely on Ollama fallback.")

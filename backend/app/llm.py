import logging
from langchain_groq import ChatGroq
from langchain_ollama import OllamaLLM
from backend.config import settings

logger = logging.getLogger(__name__)

def get_llm():
    """
    Returns the LLM instance. Defaults to Groq, falls back to Ollama if specified.
    """
    if settings.GROQ_API_KEY:
        logger.info("Using Groq LLM.")
        return ChatGroq(
            groq_api_key=settings.GROQ_API_KEY,
            model_name="llama3-8b-8192",
            temperature=0.3
        )
    elif settings.USE_OLLAMA_FALLBACK:
        logger.info(f"Using Ollama Fallback LLM (Model: {settings.OLLAMA_MODEL}) at {settings.OLLAMA_URL}")
        try:
            return OllamaLLM(
                base_url=settings.OLLAMA_URL,
                model=settings.OLLAMA_MODEL
            )
        except Exception as e:
            logger.error(f"Failed to connect to Ollama: {e}. Ensure Ollama is running.")
            raise
    else:
        logger.error("No LLM configured. Please set GROQ_API_KEY or configure Ollama.")
        # Defaulting to an unconfigured Groq instance, which will fail later if not handled.
        raise ValueError("No LLM configured. Please set GROQ_API_KEY.")

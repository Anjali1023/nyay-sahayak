import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware
from backend.app.chat import generate_chat_response
from backend.app.ingest import build_vector_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Nyay Sahayak API",
    description="Backend AI Legal Aid Chatbot for India",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    query: str
    language: str = "en"

class SourceModel(BaseModel):
    title: Optional[str] = None
    source: Optional[str] = None

class ChatResponse(BaseModel):
    answer: str
    sources: List[SourceModel]
    response_time: float

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    try:
        response = generate_chat_response(req.query, req.language)
        return response
    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(status_code=500, detail="An internal error occurred during the legal query processing.")

@app.get("/health")
async def health_check():
    import os
    from backend.config import settings
    vector_db_exists = os.path.exists(settings.FAISS_INDEX_PATH)
    llm_configured = bool(settings.GROQ_API_KEY or settings.USE_OLLAMA_FALLBACK)
    return {
        "status": "up",
        "vector_db": vector_db_exists,
        "llm": llm_configured
    }

@app.post("/ingest")
async def ingest_endpoint():
    try:
        success = build_vector_db()
        if success:
            return {"message": "Knowledge base ingested successfully."}
        else:
            raise HTTPException(status_code=500, detail="No data available or ingest failed.")
    except Exception as e:
        logger.error(f"Ingest error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

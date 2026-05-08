import logging
import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from backend.config import settings

logger = logging.getLogger(__name__)

_vectorstore = None

def get_vectorstore():
    """Lazy loader for the FAISS vectorstore."""
    global _vectorstore
    if _vectorstore is None:
        logger.info("Loading FAISS index...")
        embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDINGS_MODEL)
        if not os.path.exists(settings.FAISS_INDEX_PATH):
            logger.warning("FAISS index not found. Initiating build process.")
            from backend.app.ingest import build_vector_db
            success = build_vector_db()
            if not success:
                raise RuntimeError("Failed to build vector db.")
        _vectorstore = FAISS.load_local(
            settings.FAISS_INDEX_PATH, 
            embeddings,
            allow_dangerous_deserialization=True
        )
    return _vectorstore

def retrieve_documents(query: str, k: int = 3):
    """Retrieves top k relevant documents for the query."""
    vectorstore = get_vectorstore()
    docs = vectorstore.similarity_search(query, k=k)
    return docs

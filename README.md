# Nyay Sahayak — AI Legal Aid Chatbot for India ⚖️

A complete, production-ready full-stack AI web application designed to democratize legal aid in India. It accepts natural language queries, retrieves exact sections of Indian Law using a built-in RAG pipeline connected to HuggingFace, and provides simple, actionable advice in multiple Indian languages.

---

## 🌟 Key Features
- **Multilingual Support**: Supports English, Hindi, Bengali, Tamil, Telugu, and more using `googletrans`.
- **RAG System via Hugging Face Datasets**: Auto-ingests the `ShreyasP123/Legal-Dataset-for-india` (1400+ legal chunks) directly from the Hugging Face Hub into a local FAISS vector store.
- **Accurate Citations**: Grounds generated LLM output on Indian laws with precise section numbers ensuring minimal hallucination.
- **Microservice Architecture**: Fully decoupled FastAPI backend and Streamlit frontend.

---

## 🤖 LLM Strategy & Alternatives to Groq

The project uses LangChain to connect to Large Language Models (LLMs). By default, it is configured for **Groq** (using Llama 3) because it provides blistering fast inference speeds. 

**Groq API Limits:**
Yes, the free tier of the Groq API has strict rate limits (typically requests per minute and tokens per day). If you hit these limits, or if you prefer completely offline/free alternatives, the system natively supports fallbacks.

### Alternative 1: Ollama (100% Free & Local)
If you have a strong machine (minimum 8GB RAM, ideally a dedicated GPU), you can run models entirely locally without any internet or API limits.
1. Download and install [Ollama](https://ollama.com/).
2. Open terminal and run to download the model: `ollama run llama3`
3. In your `.env` file, change the settings:
   ```env
   GROQ_API_KEY=
   USE_OLLAMA_FALLBACK=True
   OLLAMA_URL=http://localhost:11434
   ```

### Alternative 2: Together AI / OpenAI / Google Gemini
The architecture is completely modular. Inside `backend/app/llm.py`, you can smoothly swap `ChatGroq` with `ChatOpenAI` or `ChatGoogleGenerativeAI` by replacing the import and configuring the respective API key.

---

## 🚀 Complete Implementation Guide (Running Locally)

### 1. Pre-requisites
- Python 3.10+
- [Groq API Key](https://console.groq.com/) OR a local installation of Ollama.
- Git

### 2. Environment Setup
```bash
# Clone repository
git clone <your-repo-link>
cd nyay-sahayak

# Ensure your .env file is populated
# Using Groq:
GROQ_API_KEY=gsk_your_actual_key
USE_OLLAMA_FALLBACK=False
```

### 3. Start the Backend API (FastAPI)
The backend manages the HuggingFace datasets download, FAISS embeddings, the RAG logic, generation, and translations.
```bash
# Install backend dependencies explicitly
pip install fastapi uvicorn langchain langchain-core langchain-community langchain-groq sentence-transformers faiss-cpu groq python-dotenv pydantic-settings datasets>=2.14.0 googletrans==4.0.0-rc1

# Start the FastAPI server
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```
*(On first run, the backend will silently reach out to HuggingFace, download the ~1400 document dataset, embed them locally, and save the dataset to your `embeddings` folder).*

### 4. Start the Frontend UI (Streamlit)
Open a totally new terminal window.
```bash
# Install frontend dependencies
pip install streamlit requests

# Run the Streamlit UI
streamlit run frontend/app.py --server.port 8501
```
*(Visit `http://localhost:8501` in your browser. The frontend will ping `http://localhost:8000` waiting for the backend to arrive).*

---

## 🌐 Deployment Architectures

### Option A: Render Microservices 
We've included a `render.yaml` blueprint.
1. Add this code to a fresh GitHub repo.
2. Sign in to [Render](https://render.com/), choose "New Blueprint".
3. Point to your GitHub repo.
4. Render spins up a fast backend API and the frontend Web interface in parallel.

### Option B: Containerization (Docker)
We provide a unified `Dockerfile` to build everything locally or push to platforms like Railway/Fly.io.
```bash
docker build -t nyay-sahayak .
```

---

## 📁 System Architecture
- `backend/app/chat.py` - Core RAG Translation Logic (query -> translate -> fetch -> generate -> translate -> respond)
- `backend/app/ingest.py` - Connects to HuggingFace Datasets and auto-compiles the FAISS vector database.
- `backend/app/llm.py` - LLM Factory gracefully choosing between Groq or Local Ollama limits.
- `frontend/app.py` - The intuitive, responsive Streamlit conversational UI mapped with Indian local helplines.

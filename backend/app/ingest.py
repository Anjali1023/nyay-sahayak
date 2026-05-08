import os
import json
import glob
import csv
import logging
import kagglehub
from kagglehub import KaggleDatasetAdapter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datasets import load_dataset
from backend.config import settings

logger = logging.getLogger(__name__)

# Easily expandable list of Hugging Face datasets
HUGGINGFACE_DATASETS = [
    {"repo": "ShreyasP123/Legal-Dataset-for-india", "split": "train", "name": "General Indian Laws"},
    {"repo": "jatinmehra/RTI-CASE-DATASET", "split": "train", "name": "RTI Case Dataset"},
    {"repo": "123Divyansh/Constitution.-of-India-TXT_File", "split": "train", "name": "Constitution of India"}
    # You can add more HuggingFace datasets here!
]

def load_huggingface_datasets():
    """Combines documents from multiple Hugging Face legal datasets."""
    docs = []
    for info in HUGGINGFACE_DATASETS:
        logger.info(f"Loading HF dataset '{info['repo']}'...")
        try:
            ds = load_dataset(info['repo'], split=info['split'])
            for idx, item in enumerate(ds):
                # Dynamically extract content based on dataset schema
                content = ""
                if 'text' in item:
                    content = str(item['text'])
                elif 'instruction' in item and 'response' in item:
                    content = f"Information: {item['instruction']}\nDetails: {item['response']}"
                elif 'content' in item:
                    content = str(item['content'])
                else: 
                    content = json.dumps(item)
                    
                if not content.strip(): continue
                docs.append(Document(
                    page_content=content,
                    metadata={"title": f"Extract from {info['name']}", "source": f"hf_{info['repo']}"}
                ))
            logger.info(f"Successfully loaded records from {info['repo']}.")
        except Exception as e:
            logger.error(f"Failed to load dataset {info['repo']}: {e}")
    return docs

def load_local_datasets(data_dir: str = "data/raw_laws"):
    """Loads all local text and JSON files containing acts like RTI, Constitution, etc."""
    docs = []
    if not os.path.exists(data_dir):
        logger.warning(f"Local data directory '{data_dir}' not found. Creating it...")
        os.makedirs(data_dir)
        return docs
    
    # Text Splitter for large local legal PDFs/Texts
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    
    # Process text files
    for filepath in glob.glob(os.path.join(data_dir, "**/*.txt"), recursive=True):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            filename = os.path.basename(filepath)
            chunks = text_splitter.split_text(content)
            for chunk in chunks:
                docs.append(Document(page_content=chunk, metadata={"title": f"Act File: {filename}", "source": f"local_{filename}"}))
            logger.info(f"Loaded and chunked local document: {filename}")
        except Exception as e:
            logger.error(f"Failed to read {filepath}: {e}")
            
    # Process JSON files
    for filepath in glob.glob(os.path.join(data_dir, "**/*.json"), recursive=True):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            filename = os.path.basename(filepath)
            if isinstance(data, list):
                for row in data:
                    content = json.dumps(row) if isinstance(row, dict) else str(row)
                    docs.append(Document(page_content=content, metadata={"title": f"Data: {filename}", "source": f"local_{filename}"}))
            logger.info(f"Loaded local JSON: {filename}")
        except Exception as e:
            logger.error(f"Failed to read {filepath}: {e}")
            
    # Process CSV files (Perfect for Kaggle datasets like the IPC)
    for filepath in glob.glob(os.path.join(data_dir, "**/*.csv"), recursive=True):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                filename = os.path.basename(filepath)
                for row in reader:
                    content = "\n".join([f"{k}: {v}" for k, v in row.items() if v])
                    docs.append(Document(page_content=content, metadata={"title": f"Data: {filename}", "source": f"local_{filename}"}))
            logger.info(f"Loaded local CSV: {filename}")
        except Exception as e:
            logger.error(f"Failed to read CSV {filepath}: {e}")
            
    return docs

# List of Kaggle Datasets to query directly
KAGGLE_DATASETS = [
    {"repo": "nandr39/the-code-of-criminal-procedure-dataset-crpc", "file": "crpc_sections.csv"},
    {"repo": "kausthubkannan/laws-and-acts-of-india", "file": "indian_laws_and_acts_v2.csv"}
]

def load_kaggle_datasets():
    """Loads datasets from Kaggle using kagglehub download and pandas read."""
    import pandas as pd
    docs = []
    for info in KAGGLE_DATASETS:
        repo = info["repo"]
        filename = info["file"]
        logger.info(f"Downloading Kaggle dataset '{repo}'...")
        try:
            # First, just download the dataset path
            dataset_path = kagglehub.dataset_download(repo)
            file_path = os.path.join(dataset_path, filename)
            
            if not os.path.exists(file_path):
                # Search for the file if direct join fails (nested versions)
                for root, dirs, files in os.walk(dataset_path):
                    if filename in files:
                        file_path = os.path.join(root, filename)
                        break
            
            logger.info(f"Loading file from {file_path}...")
            
            # Try loading with different encodings
            df = None
            for encoding in ['utf-8', 'latin-1', 'cp1252']:
                try:
                    df = pd.read_csv(file_path, encoding=encoding)
                    logger.info(f"Successfully read CSV with {encoding} encoding.")
                    break
                except Exception:
                    continue
            
            if df is not None:
                for index, row in df.iterrows():
                    content = "\n".join([f"{k}: {v}" for k, v in row.items() if str(v).strip() and str(v).lower() != "nan"])
                    if not content.strip(): continue
                    docs.append(Document(
                        page_content=content,
                        metadata={"title": f"Extract from Kaggle {repo.split('/')[-1]}", "source": f"kaggle_{repo}"}
                    ))
                logger.info(f"Successfully loaded {len(df)} records from {repo}.")
            else:
                logger.error(f"Could not read CSV {filename} with any common encoding.")
                
        except Exception as e:
            logger.error(f"Failed to load Kaggle dataset {repo}: {e}")
    return docs

def build_vector_db():
    """Builds and saves the FAISS vector database combining all datasets."""
    logger.info("Initializing HuggingFace embeddings...")
    embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDINGS_MODEL)
    
    docs = []
    # 1. Load from Hugging Face
    docs.extend(load_huggingface_datasets())
    
    # 2. Load from Kaggle Programmatically 
    try:
        docs.extend(load_kaggle_datasets())
    except Exception as e:
        logger.error(f"Kaggle fetching error: {e}")
        
    # 3. Load from Local Files (RTI, CrPC, IPC, Constitution etc.)
    docs.extend(load_local_datasets(os.path.join(os.getcwd(), "data", "raw_laws")))
    
    if not docs:
        logger.error("No data available to ingest. Vector DB not built.")
        return False
        
    logger.info(f"Building FAISS index with a massively combined {len(docs)} documents...")
    os.makedirs(os.path.dirname(settings.FAISS_INDEX_PATH), exist_ok=True)
    
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local(settings.FAISS_INDEX_PATH)
    logger.info(f"FAISS index successfully saved at {settings.FAISS_INDEX_PATH}.")
    return True

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    build_vector_db()

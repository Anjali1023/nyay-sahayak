import logging
import time
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.app.llm import get_llm
from backend.app.retriever import retrieve_documents
from backend.app.translate import translate_text

logger = logging.getLogger(__name__)

PROMPT_TEMPLATE = """
You are an expert AI Legal Assistant for India, named "Nyay Sahayak".
Your goal is to provide helpful, plain-language legal information based on the provided legal contexts.

Context from Indian Law:
{context}

User Query: {query}

Instructions:
1. Answer the user's query clearly and concisely based ONLY on the provided context. If the context does not contain the answer, say so, but offer general legal advice based on Indian Law if safely possible.
2. Cite the exact Act and Section mentioned in the context.
3. Provide Actionable Steps the user should take.
4. Keep the tone empathetic, objective, and strictly professional.

Answer Format:
- **Plain Language Explanation:** [Explain what the law says]
- **Relevant Laws (Act/Section):** [E.g., IPC Section 498A]
- **Actionable Steps:** [1, 2, 3...]
"""

def generate_chat_response(query: str, language: str = 'en'):
    """
    Executes the full RAG pipeline:
    1. Translate query to English
    2. Retrieve relevant documents
    3. Generate LLM response
    4. Translate response to target language
    """
    start_time = time.time()
    logger.info(f"Received query in language '{language}'")
    
    # 1. Translate Query
    en_query = translate_text(query, dest_language='en') if language != 'en' else query
    
    # 2. Retrieve
    docs = retrieve_documents(en_query)
    if not docs:
        context_text = "No specific legal context found for this query in the provided database."
    else:
        context_text = "\n\n".join([f"Source: {d.metadata.get('title')}\nContent: {d.page_content}" for d in docs])
    
    # 3. Generate Answer
    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    llm = get_llm()
    chain = prompt | llm | StrOutputParser()
    
    en_response = chain.invoke({
        "context": context_text,
        "query": en_query
    })
    
    # 4. Translate Answer
    final_response = translate_text(en_response, dest_language=language) if language != 'en' else en_response
    
    # Extract sources and translate titles
    sources = []
    for d in docs:
        raw_title = d.metadata.get("title", "Legal Extract")
        translated_title = translate_text(raw_title, dest_language=language) if language != 'en' else raw_title
        sources.append({
            "title": translated_title,
            "source": d.page_content[:150].replace("\n", " ") + "..."
        })
    
    response_time = round(time.time() - start_time, 2)
    return {
        "answer": final_response,
        "sources": sources,
        "response_time": response_time
    }

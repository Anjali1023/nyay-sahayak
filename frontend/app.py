from translations import LANGUAGES, UI_TRANSLATIONS
import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="Nyay Sahayak - Legal AI", page_icon="⚖️", layout="wide")

import os.path
if os.path.exists("frontend/styles.css"):
    with open("frontend/styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def get_ui_text(key, lang_code):
    return UI_TRANSLATIONS.get(lang_code, UI_TRANSLATIONS["en"]).get(key, UI_TRANSLATIONS["en"][key])

def check_backend_health():
    try:
        res = requests.get(f"{BACKEND_URL}/health", timeout=3)
        return res.status_code == 200
    except:
        return False

with st.sidebar:
    # Initialize language from session state or default to English
    if "selected_lang" not in st.session_state:
        st.session_state.selected_lang = "English"
    
    # 1. Language selection
    selected_lang_name = st.selectbox(
        "🌐 Select Language / भाषा चुनें", 
        options=list(LANGUAGES.keys()),
        index=list(LANGUAGES.keys()).index(st.session_state.selected_lang)
    )
    st.session_state.selected_lang = selected_lang_name
    selected_lang_code = LANGUAGES[selected_lang_name]
    
    st.markdown("---")
    
    # 2. Sidebar Header
    st.title(f"⚖️ {get_ui_text('title', selected_lang_code)}")
    st.subheader(get_ui_text('subtitle', selected_lang_code))
    
    st.markdown("---")
    st.markdown(f"### {get_ui_text('emergency', selected_lang_code)}")
    
    # 3. Dynamic Helplines
    helplines = UI_TRANSLATIONS.get(selected_lang_code, UI_TRANSLATIONS["en"]).get("helplines", UI_TRANSLATIONS["en"]["helplines"])
    for number, label in helplines.items():
        st.markdown(f"- **{number}** - {label}")
    
    st.markdown("---")
    if check_backend_health():
        st.success(get_ui_text('online', selected_lang_code))
    else:
        st.error(get_ui_text('offline', selected_lang_code))
        st.warning(f"Ensure the FastAPI backend is running at {BACKEND_URL}")

st.title(get_ui_text('welcome', selected_lang_code))
st.markdown(get_ui_text('tagline', selected_lang_code))

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "sources" in msg and msg["sources"]:
            with st.expander(get_ui_text('sources', selected_lang_code)):
                for s in msg["sources"]:
                    st.markdown(f"- **{s.get('title', 'Unknown')}** ({s.get('source', '')})")

query = st.chat_input(get_ui_text('input_placeholder', selected_lang_code))

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)
    
    with st.chat_message("assistant"):
        with st.spinner(get_ui_text('spinner', selected_lang_code)):
            try:
                payload = {"query": query, "language": selected_lang_code}
                res = requests.post(f"{BACKEND_URL}/chat", json=payload)
                if res.status_code == 200:
                    data = res.json()
                    answer = data.get("answer", "No answer provided.")
                    sources = data.get("sources", [])
                    st.markdown(answer)
                    if sources:
                        with st.expander(get_ui_text('sources', selected_lang_code)):
                            for s in sources:
                                st.markdown(f"- **{s.get('title', 'Unknown')}** ({s.get('source', '')})")
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": answer,
                        "sources": sources
                    })
                else:
                    st.error(f"Error from backend: {res.text}")
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to the backend server. Please make sure it is running.")
            except Exception as e:
                st.error(f"An error occurred: {e}")

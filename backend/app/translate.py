import logging
from deep_translator import GoogleTranslator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def translate_text(text: str, dest_language: str) -> str:
    """
    Translates text to the specified destination language.
    If dest_language is 'en', returns original text to save API calls.
    """
    if dest_language == 'en' or not text or text.strip() == "":
        return text
    try:
        translated = GoogleTranslator(source='auto', target=dest_language).translate(text)
        return translated if translated else text
    except Exception as e:
        logger.error(f"Translation to {dest_language} failed: {e}. Returning original text.")
        return text

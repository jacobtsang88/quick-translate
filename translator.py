from deep_translator import GoogleTranslator

SOURCE_LANGUAGE = "auto"
TARGET_LANGUAGE = "en"


def translate(text: str) -> str:
    """Translates text using Google Translate (free, no API key)."""
    translator = GoogleTranslator(source=SOURCE_LANGUAGE, target=TARGET_LANGUAGE)

    # Google Translate has a ~5000 char limit — chunk if needed
    if len(text) <= 4500:
        return translator.translate(text)

    chunks = [text[i:i+4500] for i in range(0, len(text), 4500)]
    return " ".join(translator.translate(c) for c in chunks)
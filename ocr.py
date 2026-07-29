from functools import lru_cache

from manga_ocr import MangaOcr


@lru_cache(maxsize=1)
def _get_ocr() -> MangaOcr:
    """Lazily loads the manga-ocr model (only on first use)."""
    return MangaOcr()


def extract_text(image_path: str) -> str:
    """Uses manga-ocr to extract Japanese text from an image file."""
    return _get_ocr()(image_path).strip()

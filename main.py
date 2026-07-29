#!/usr/bin/env python3
"""
Screen Translator — entry point
Shortcut: Cmd + Shift + O
"""

import os
from screenshot import take_screenshot
from ocr import extract_text
from translator import translate, TARGET_LANGUAGE
from ui import show_popup, show_error, show_notification
from hotkey import HotkeyListener


def run_translation():
    """Full pipeline: screenshot → OCR → translate → popup."""
    image_path = None
    try:
        show_notification("Taking screenshot...")
        image_path = take_screenshot()

        show_notification("Extracting text (OCR)...")
        text = extract_text(image_path)

        if not text:
            show_error("No text detected on screen.")
            return

        show_notification("Translating...")
        translated = translate(text)

        display_original   = text[:400]       + ("..." if len(text) > 400 else "")
        display_translated = translated[:600] + ("..." if len(translated) > 600 else "")

        title   = f"Translation → {TARGET_LANGUAGE.upper()}"
        message = f"ORIGINAL:\n{display_original}\n\n──────────────\n\nTRANSLATED:\n{display_translated}"
        show_popup(title, message)

    except Exception as e:
        show_error(f"Error:\n{str(e)}")
    finally:
        if image_path and os.path.exists(image_path):
            os.unlink(image_path)


if __name__ == "__main__":
    try:
        from deep_translator import GoogleTranslator
    except ImportError:
        print("❌ Missing dependency. Run:\n  pip3 install deep-translator pynput Pillow manga-ocr")
        exit(1)

    listener = HotkeyListener(on_trigger=run_translation)
    listener.start()
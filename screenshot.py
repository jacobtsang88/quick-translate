import subprocess
import tempfile


def take_screenshot() -> str:
    """Takes a full screenshot and returns the temp file path."""
    tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    tmp.close()
    subprocess.run(["screencapture", "-x", "-S", tmp.name], check=True)
    return tmp.name
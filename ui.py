import subprocess


def _escape(text: str) -> str:
    return text.replace('\\', '\\\\').replace('"', '\\"')


def show_popup(title: str, message: str):
    """Shows a native macOS dialog with Copy and OK buttons."""
    script = f'''
    tell application "System Events"
        activate
    end tell
    set result to display dialog "{_escape(message)}" with title "{_escape(title)}" buttons {{"Copy", "OK"}} default button "OK"
    if button returned of result is "Copy" then
        set the clipboard to "{_escape(message)}"
    end if
    '''
    subprocess.run(["osascript", "-e", script], capture_output=True)


def show_error(message: str):
    """Shows a native macOS error alert."""
    script = f'display alert "Screen Translator Error" message "{_escape(message)}" as critical'
    subprocess.run(["osascript", "-e", script], capture_output=True)


def show_notification(message: str):
    """Shows a macOS notification center banner."""
    script = f'display notification "{_escape(message)}" with title "Screen Translator"'
    subprocess.run(["osascript", "-e", script], capture_output=True)
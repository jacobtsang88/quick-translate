import threading
from pynput import keyboard


class HotkeyListener:
    """
    Listens for Cmd + Shift + O and runs a callback in a background thread.
    Modifier keys are tracked with explicit booleans to handle
    left/right variants (cmd_l, cmd_r, etc.) reliably on macOS.
    """

    def __init__(self, on_trigger):
        self.on_trigger = on_trigger
        self.cmd_held = False
        self.shift_held = False
        self._triggered = False

    def _get_char(self, key) -> str | None:
        try:
            return key.char.lower() if key.char else None
        except AttributeError:
            return None

    def on_press(self, key):
        if key in (keyboard.Key.cmd, keyboard.Key.cmd_l, keyboard.Key.cmd_r):
            self.cmd_held = True
        elif key in (keyboard.Key.shift, keyboard.Key.shift_l, keyboard.Key.shift_r):
            self.shift_held = True

        if self._get_char(key) == 'o' and self.cmd_held and self.shift_held and not self._triggered:
            self._triggered = True
            print("[DEBUG] Hotkey triggered!")
            threading.Thread(target=self.on_trigger, daemon=True).start()

    def on_release(self, key):
        if key in (keyboard.Key.cmd, keyboard.Key.cmd_l, keyboard.Key.cmd_r):
            self.cmd_held = False
        elif key in (keyboard.Key.shift, keyboard.Key.shift_l, keyboard.Key.shift_r):
            self.shift_held = False

        if self._get_char(key) == 'o':
            self._triggered = False

    def start(self):
        print("✅ Screen Translator running.")
        print("   Shortcut: Cmd + Shift + O")
        print("   Press Ctrl+C to quit.\n")
        with keyboard.Listener(on_press=self.on_press, on_release=self.on_release) as listener:
            listener.join()
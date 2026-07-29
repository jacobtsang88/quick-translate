class HotkeyListener:
    def __init__(self):
        self.current_keys = set()
        # Shortcut: ctrl + Shift + u
        self.hotkey = {keyboard.Key.ctrl_l, keyboard.Key.shift, keyboard.KeyCode.from_char('y')}
        self._triggered = False  # prevent double-fire

    def on_press(self, key):
        self.current_keys.add(key)
        if all(k in self.current_keys for k in self.hotkey) and not self._triggered:
            self._triggered = True
            threading.Thread(target=run_translation, daemon=True).start()

    def on_release(self, key):
        self.current_keys.discard(key)
        self._triggered = False

    def start(self):
        print("   press ctrl + Shift + Y while this is running to transl.")
        with keyboard.Listener(on_press=self.on_press, on_release=self.on_release) as listener:
            listener.join()
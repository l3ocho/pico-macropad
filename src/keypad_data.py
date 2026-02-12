class KeypadManager:

    _PROFILE_KEYS = {(3, 0): 1, (3, 1): 2, (3, 2): 3, (3, 3): 4}

    def __init__(self, data: dict, shortcut_group: int = 1):
        self._shortcut_group = shortcut_group
        self.keys_data = data

    def _apply(self, category, my_key, profile=None):
        data = self.keys_data[category]
        if profile is not None:
            data = data[profile]
        key_data = data.get((my_key.y, my_key.x))
        if key_data:
            my_key.brightness = key_data["brightness"]
            my_key.color = key_data["color"]
            my_key.code = key_data["code"]
            my_key.key_type = key_data.get("type", "keyboard")

    def launcher(self, my_key):
        self._apply("launcher", my_key, self._shortcut_group)

    def system(self, my_key):
        self._apply("system", my_key)

    def switcher(self, my_key):
        self._apply("switcher", my_key, self._shortcut_group)

    def is_switcher(self, my_key):
        return (my_key.y, my_key.x) in self._PROFILE_KEYS

    def switch_profile(self, pressed_key):
        pos = (pressed_key.y, pressed_key.x)
        if pos in self._PROFILE_KEYS:
            self._shortcut_group = self._PROFILE_KEYS[pos]

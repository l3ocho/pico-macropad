import json
from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control_code import ConsumerControlCode
from src.color import KeyPadColors as COLORS

_COLOR_MAP = {
    "blue": COLORS.blue,
    "green": COLORS.green,
    "yellow": COLORS.yellow,
    "red": COLORS.red,
    "orange": COLORS.orange,
    "white": COLORS.white,
    "purple": COLORS.purple,
}

# Load launcher config from JSON
with open("config.json", "r") as _f:
    _config = json.load(_f)

_PROFILE_COLORS = {}
_launcher = {}

for _id, _profile in _config["profiles"].items():
    _num = int(_id)
    _color = _COLOR_MAP[_profile["color"]]
    _PROFILE_COLORS[_num] = _color
    _keys = {}
    for _row, _row_data in enumerate(_profile["keys"]):
        for _col, _codes in enumerate(_row_data):
            _keys[(_row, _col)] = {
                "code": tuple(getattr(Keycode, name) for name in _codes),
                "color": _color,
                "brightness": 0.5,
            }
    _launcher[_num] = _keys

_system = {}
for _row, _entry in enumerate(_config.get("system", [])):
    _key_type = _entry.get("type", "keyboard")
    _color = _COLOR_MAP.get(_entry.get("color", "white"), COLORS.white)
    if _key_type == "consumer":
        _code = getattr(ConsumerControlCode, _entry["keys"][0])
    else:
        _code = tuple(getattr(Keycode, name) for name in _entry["keys"])
    _system[(_row, 3)] = {
        "code": _code,
        "type": _key_type,
        "color": _color,
        "brightness": 0.5,
    }

del _config

_SWITCHER_POSITIONS = {(3, 0): 1, (3, 1): 2, (3, 2): 3, (3, 3): 4}

MY_KEYS = {
    "launcher": _launcher,

    "system": _system,

    "switcher": {
        profile: {
            pos: {
                "code": (),
                "color": _PROFILE_COLORS[pos_profile] if pos_profile == profile else COLORS.none,
                "brightness": 0.5,
            }
            for pos, pos_profile in _SWITCHER_POSITIONS.items()
        }
        for profile in _PROFILE_COLORS
    },
}

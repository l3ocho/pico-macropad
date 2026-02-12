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

del _config

_SWITCHER_POSITIONS = {(3, 0): 1, (3, 1): 2, (3, 2): 3, (3, 3): 4}

MY_KEYS = {
    "launcher": _launcher,

    "system": {
        (0, 3): {"code": ConsumerControlCode.VOLUME_INCREMENT, "type": "consumer", "color": COLORS.white, "brightness": 0.5},
        (1, 3): {"code": ConsumerControlCode.VOLUME_DECREMENT, "type": "consumer", "color": COLORS.white, "brightness": 0.5},
        (2, 3): {"code": ConsumerControlCode.MUTE, "type": "consumer", "color": COLORS.white, "brightness": 0.5},
    },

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

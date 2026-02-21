import usb_hid
import time
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.consumer_control import ConsumerControl
import rgbkeypad
import data.keypro_a as VAR
from src.keypad_data import KeypadManager

keypad = rgbkeypad.RGBKeypad()
kbd = Keyboard(usb_hid.devices)
cc = ConsumerControl(usb_hid.devices)
profiles = KeypadManager(VAR.MY_KEYS)

while True:
    keypad.update()
    for key in keypad.keys:
        profiles.system(key)

        if key.is_pressed():
            profiles.switch_profile(key)
            if not profiles.is_switcher(key):
                if getattr(key, "key_type", "keyboard") == "consumer":
                    cc.send(key.code)
                else:
                    kbd.send(*key.code)
            time.sleep(0.2)

        profiles.launcher(key)
        profiles.switcher(key)

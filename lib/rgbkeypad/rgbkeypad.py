import board
import busio
import digitalio
import adafruit_dotstar

NUM_KEYS = 16
COLS = 4
ROWS = 4
TCA_ADDR = 0x20


class RGBKey:
    def __init__(self, x, y, index, keypad):
        self.x = x
        self.y = y
        self._index = index
        self._keypad = keypad
        self._brightness = 0.5
        self._color = (0, 0, 0)

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value
        self._update_led()

    @property
    def brightness(self):
        return self._brightness

    @brightness.setter
    def brightness(self, value):
        self._brightness = max(0.0, min(1.0, value))
        self._update_led()

    def _update_led(self):
        r = int(self._color[0] * self._brightness)
        g = int(self._color[1] * self._brightness)
        b = int(self._color[2] * self._brightness)
        self._keypad._leds[self._index] = (r, g, b)

    def is_pressed(self):
        return bool(self._keypad._button_states & (1 << self._index))


class RGBKeypad:
    def __init__(self):
        cs = digitalio.DigitalInOut(board.GP17)
        cs.direction = digitalio.Direction.OUTPUT
        cs.value = 0
        self._leds = adafruit_dotstar.DotStar(
            board.GP18, board.GP19, NUM_KEYS, brightness=1.0, auto_write=True
        )
        self._i2c = busio.I2C(scl=board.GP5, sda=board.GP4)
        self._button_states = 0
        self.keys = []
        for i in range(NUM_KEYS):
            y = i // COLS
            x = i % COLS
            self.keys.append(RGBKey(x, y, i, self))
        self._read_buttons()

    def _read_buttons(self):
        while not self._i2c.try_lock():
            pass
        try:
            data = bytearray(2)
            self._i2c.writeto_then_readfrom(TCA_ADDR, bytes([0x00]), data)
            self._button_states = (~(data[0] | (data[1] << 8))) & 0xFFFF
        finally:
            self._i2c.unlock()

    def update(self):
        self._read_buttons()

    def get_keys_pressed(self):
        self._read_buttons()
        return [key for key in self.keys if key.is_pressed()]

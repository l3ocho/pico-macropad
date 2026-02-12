# Pico Macropad

CircuitPython firmware for a **Pimoroni RGB Keypad** connected to a **Raspberry Pi Pico** (RP2040). A 16-key RGB macro pad with 4 switchable profiles, volume controls, and user-configurable keybindings via JSON.

## Hardware

- Raspberry Pi Pico (RP2040)
- Pimoroni RGB Keypad (4x4, I2C + SPI)
- CircuitPython 9.0.5

## Keypad Layout

```
 Col 0        Col 1        Col 2        Col 3
+------------+------------+------------+------------+
| Launcher 1 | Launcher 2 | Launcher 3 |  Vol Up    |  Row 0
+------------+------------+------------+------------+
| Launcher 4 | Launcher 5 | Launcher 6 |  Vol Down  |  Row 1
+------------+------------+------------+------------+
| Launcher 7 | Launcher 8 | Launcher 9 |  Mute      |  Row 2
+------------+------------+------------+------------+
| Profile 1  | Profile 2  | Profile 3  | Profile 4  |  Row 3
+------------+------------+------------+------------+
```

- **Launcher keys** (3x3 grid) — Send keyboard shortcuts to the host. Keybindings and colors change per profile. Configured via `config.json`.
- **System keys** (right column) — Volume Up, Volume Down, and Mute toggle. Fixed across all profiles.
- **Profile switcher** (bottom row) — Switches the active profile. The active profile's key lights up in its color; the rest turn off. No keypress is sent to the host.

## Profiles

| Profile | Button | Color  |
|---------|--------|--------|
| 1       | (3, 0) | Blue   |
| 2       | (3, 1) | Green  |
| 3       | (3, 2) | Yellow |
| 4       | (3, 3) | Orange |

## Customizing Keybindings

Edit `config.json` to change what the 3x3 launcher keys send. Each profile has its own independent key mappings. The layout in the JSON mirrors the physical keypad:

```json
{
  "profiles": {
    "1": {
      "color": "blue",
      "keys": [
        [["WINDOWS", "ONE"],   ["WINDOWS", "TWO"],   ["WINDOWS", "THREE"]],
        [["WINDOWS", "FOUR"],  ["WINDOWS", "FIVE"],  ["WINDOWS", "SIX"]],
        [["WINDOWS", "SEVEN"], ["WINDOWS", "EIGHT"], ["WINDOWS", "NINE"]]
      ]
    }
  }
}
```

Each key is a list of keycode names that are pressed together. For example:

| Key definition          | Action             |
|-------------------------|--------------------|
| `["WINDOWS", "ONE"]`   | Win + 1            |
| `["CONTROL", "C"]`     | Ctrl + C           |
| `["CONTROL", "SHIFT", "T"]` | Ctrl + Shift + T |
| `["ALT", "F4"]`        | Alt + F4           |
| `["A"]`                | Types "a"          |

### Valid keycode names

These are the attribute names from `adafruit_hid.keycode.Keycode`. Use exactly these strings in `config.json`.

| Category | Names |
|---|---|
| Letters | `A` – `Z` |
| Numbers | `ONE`, `TWO`, `THREE`, `FOUR`, `FIVE`, `SIX`, `SEVEN`, `EIGHT`, `NINE`, `ZERO` |
| Function keys | `F1` – `F24` |
| Modifiers | `CONTROL`, `SHIFT`, `ALT`, `WINDOWS`, `GUI`, `COMMAND`, `OPTION` |
| Modifier (sided) | `LEFT_CONTROL`, `RIGHT_CONTROL`, `LEFT_SHIFT`, `RIGHT_SHIFT`, `LEFT_ALT`, `RIGHT_ALT`, `LEFT_GUI`, `RIGHT_GUI` |
| Navigation | `UP_ARROW`, `DOWN_ARROW`, `LEFT_ARROW`, `RIGHT_ARROW`, `HOME`, `END`, `PAGE_UP`, `PAGE_DOWN` |
| Editing | `ENTER`, `RETURN`, `ESCAPE`, `BACKSPACE`, `DELETE`, `INSERT`, `TAB`, `SPACEBAR`, `SPACE` |
| Punctuation | `MINUS`, `EQUALS`, `LEFT_BRACKET`, `RIGHT_BRACKET`, `BACKSLASH`, `SEMICOLON`, `QUOTE`, `GRAVE_ACCENT`, `COMMA`, `PERIOD`, `FORWARD_SLASH` |
| Locks | `CAPS_LOCK`, `SCROLL_LOCK`, `KEYPAD_NUMLOCK` |
| Keypad | `KEYPAD_ZERO` – `KEYPAD_NINE`, `KEYPAD_PLUS`, `KEYPAD_MINUS`, `KEYPAD_ASTERISK`, `KEYPAD_FORWARD_SLASH`, `KEYPAD_ENTER`, `KEYPAD_PERIOD`, `KEYPAD_EQUALS` |
| System | `PRINT_SCREEN`, `PAUSE`, `APPLICATION`, `POWER` |

> **Common pitfall:** Arrow keys are `UP_ARROW`, `DOWN_ARROW`, etc. — not `UP`, `DOWN`. Using an invalid name will crash the firmware on boot.

### Available colors

`blue`, `green`, `yellow`, `orange`, `red`, `white`, `purple`

## Project Structure

```
.
├── code.py                  # Entry point (runs on boot)
├── config.json              # User-editable launcher key mappings
├── settings.toml            # CircuitPython settings
├── data/
│   └── keypro_a.py          # Loads config.json and builds key data
├── src/
│   ├── keypad_data.py       # KeypadManager (key logic + profile switching)
│   └── color.py             # RGB color definitions
└── lib/
    ├── rgbkeypad/            # Pimoroni RGB Keypad driver (I2C/SPI)
    ├── adafruit_hid/         # HID library (keyboard, mouse, consumer control) [.mpy]
    └── neopixel.mpy          # NeoPixel library [.mpy]
```

## Installation

1. Flash CircuitPython 9.x onto the Raspberry Pi Pico ([download](https://circuitpython.org/board/raspberry_pi_pico/))
2. The Pico will appear as a USB drive named `CIRCUITPY`
3. Copy the contents of this repository to the `CIRCUITPY` drive
4. Install the required Adafruit libraries to `lib/` — either manually from the [Adafruit CircuitPython Bundle](https://circuitpython.org/libraries) or using [circup](https://github.com/adafruit/circup):
   ```
   circup install adafruit_hid neopixel
   ```
5. The keypad will start running automatically

## Development

- **IDE**: VSCode with the [CircuitPython extension](https://marketplace.visualstudio.com/items?itemName=joedevivo.vscode-circuitpython)
- **No build step** — files saved to the CIRCUITPY drive are deployed instantly. Saving any `.py` or `.json` file triggers a soft reboot on the Pico.
- **Serial console**: Connect via `screen /dev/ttyACM0 115200` (Linux) or use the VSCode serial monitor to see debug output.
- `.mpy` files in `lib/` are pre-compiled bytecode and are not version-controlled. Install them via circup or the Adafruit bundle.

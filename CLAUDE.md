# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

CircuitPython firmware for a **Pimoroni RGB Keypad** connected to a **Raspberry Pi Pico** (rp2040, CircuitPython 9.0.5). This is a macro keypad with 16 RGB-backlit keys arranged in a 4x4 grid, supporting multiple switchable shortcut profiles.

## Development Environment

- This is a **live CircuitPython drive** (`/media/leomiranda/CIRCUITPY`). Files saved here are immediately deployed to the Pico — there is no build step, no test runner, no linting.
- The Pico auto-runs `code.py` on save/reset. Saving any `.py` file triggers a soft reboot.
- VSCode with the CircuitPython extension is used for development. Pylance is configured with board stubs for type hints.
- Formatter: Black (via `ms-python.black-formatter`).

## Architecture

**Entry point:** `code.py` — initializes the keypad, keyboard HID device, and runs the main loop polling all 16 keys each cycle.

**Key layout (4x4 grid, addressed as `(y, x)`):**
- Rows 0-2, Cols 0-2 (9 keys): **Launcher keys** — send `Win+Number` shortcuts, color changes per profile
- Rows 0-2, Col 3 (3 keys): **System keys** — fixed shortcuts (currently all `Win+L` for lock screen)
- Row 3, Cols 0-3 (4 keys): **Switcher keys** — profile selectors, the active profile's key is lit in its color

**Modules:**
- `src/keypad_data.py` — `KeypadManager` class: applies key configs (color, brightness, keycode) per category (`launcher`, `system`, `switcher`) and handles profile switching via bottom-row key presses at positions `(3,0)` through `(3,3)`
- `src/color.py` — `KeyPadColors` class: named RGB tuples (blue, yellow, green, red, white, purple, none)
- `src/lcd_screen.py` — ST7789 LCD display setup over SPI (GP10-GP15), currently initialized but unused in `code.py`
- `data/keypro_a.py` — Key mapping configuration dict (`MY_KEYS`) defining all keycodes, colors, and brightness per key per profile
- `lib/rgbkeypad/` — Driver for the Pimoroni RGB Keypad (I2C for key reads, SPI for LED writes). Supports both MicroPython and CircuitPython. Each key is an `RGBKey` with `.color`, `.brightness`, `.code`, `.is_pressed()`.
- `lib/adafruit_hid/` — Pre-compiled `.mpy` HID library (keyboard, mouse, consumer control)

## Key Data Format

Key mappings in `data/keypro_a.py` use `(y, x)` tuples as dict keys:
```python
(row, col): {'code': (Keycode.WINDOWS, Keycode.ONE,), 'color': COLORS.blue, 'brightness': 0.5}
```
- `code` is a tuple of `Keycode` values unpacked with `*` in `kbd.send()`
- `launcher` and `switcher` categories are nested by profile number (1-4)
- `system` category is flat (not profile-dependent)

## Important Constraints

- **RAM is extremely limited** on the rp2040. Avoid large imports, unnecessary variables, or complex data structures.
- **No pip/package manager** — libraries in `lib/` are manually copied. `.mpy` files are pre-compiled bytecode and cannot be edited.
- The `rgbkeypad` driver's `RGBKey.code` attribute is dynamically assigned by `KeypadManager` (not part of the original driver class) — it stores the keycode tuple for the current key mapping.
- Profile switching only affects `launcher` keys. `system` keys remain constant across all profiles.

"""
colorak.colors
~~~~~~~~~~~~~~

Defines all color presets used by colorak.
"""

from dataclasses import dataclass


RESET = "\033[0m"


@dataclass(frozen=True)
class Preset:
    """Represents a terminal color preset."""

    code: str
    name: str
    foreground: str
    background: str
    ansi: str


COLOR_PRESETS = {
    "a": Preset("a", "Black on Green", "Black", "Green", "\033[30;42m"),
    "b": Preset("b", "Black on Cyan", "Black", "Cyan", "\033[30;46m"),
    "c": Preset("c", "Black on Red", "Black", "Red", "\033[30;41m"),
    "d": Preset("d", "Black on Magenta", "Black", "Magenta", "\033[30;45m"),
    "e": Preset("e", "Black on Yellow", "Black", "Yellow", "\033[30;43m"),
    "f": Preset("f", "Black on White", "Black", "White", "\033[30;47m"),

    "g": Preset("g", "Green on Black", "Green", "Black", "\033[32;40m"),
    "h": Preset("h", "Cyan on Black", "Cyan", "Black", "\033[36;40m"),
    "i": Preset("i", "Red on Black", "Red", "Black", "\033[31;40m"),
    "j": Preset("j", "Yellow on Black", "Yellow", "Black", "\033[33;40m"),
    "k": Preset("k", "Magenta on Black", "Magenta", "Black", "\033[35;40m"),
    "l": Preset("l", "White on Black", "White", "Black", "\033[37;40m"),

    "m": Preset("m", "Green on White", "Green", "White", "\033[32;47m"),
    "n": Preset("n", "Cyan on White", "Cyan", "White", "\033[36;47m"),
    "o": Preset("o", "Red on White", "Red", "White", "\033[31;47m"),
    "p": Preset("p", "Yellow on White", "Yellow", "White", "\033[33;47m"),
    "q": Preset("q", "Magenta on White", "Magenta", "White", "\033[35;47m"),

    "r": Preset("r", "White on Blue", "White", "Blue", "\033[37;44m"),
    "s": Preset("s", "Black on Blue", "Black", "Blue", "\033[30;44m"),
    "t": Preset("t", "Blue on White", "Blue", "White", "\033[34;47m"),
    "u": Preset("u", "White on Red", "White", "Red", "\033[37;41m"),
    "v": Preset("v", "White on Green", "White", "Green", "\033[37;42m"),
    "w": Preset("w", "White on Cyan", "White", "Cyan", "\033[37;46m"),
    "x": Preset("x", "White on Magenta", "White", "Magenta", "\033[37;45m"),
    "y": Preset("y", "White on Yellow", "White", "Yellow", "\033[37;43m"),

    "z": Preset("z", "Bright White on Black", "Bright White", "Black", "\033[97;40m"),
}
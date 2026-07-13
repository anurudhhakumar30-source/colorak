"""
colorak.utils
~~~~~~~~~~~~~

Utility functions used throughout the colorak package.
"""

from colorak.colors import COLOR_PRESETS, RESET, Preset


def get_preset(code: str) -> Preset | None:
    """
    Return a preset object for the given color code.

    Parameters
    ----------
    code : str
        Color preset code (a-z).

    Returns
    -------
    Preset | None
        Preset object if found, otherwise None.
    """
    return COLOR_PRESETS.get(code.lower())


def print_color_preview(code: str) -> bool:
    """
    Print a preview of the selected color preset.

    Returns
    -------
    bool
        True if the preset exists, otherwise False.
    """
    preset = get_preset(code)

    if preset is None:
        return False

    print(f"{preset.ansi} {preset.code.upper()} : {preset.name} {RESET}")
    return True


def print_all_presets() -> None:
    """
    Print all available color presets.
    """
    print("\nAvailable Color Presets\n")
    print("-" * 50)

    for preset in COLOR_PRESETS.values():
        print(
            f"{preset.ansi}"
            f"{preset.code.upper()}  "
            f"{preset.name:<24} "
            f"({preset.foreground} → {preset.background})"
            f"{RESET}"
        )

    print("-" * 50)

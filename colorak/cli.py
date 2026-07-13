"""
colorak.cli
~~~~~~~~~~~

Command-line interface for the colorak package.
"""

import argparse

from colorak.colors import RESET
from colorak.utils import print_all_presets, print_color_preview
from colorak.version import __version__


def main() -> None:
    """Run the colorak command-line interface."""

    parser = argparse.ArgumentParser(
        prog="colorak",
        description=(
            "A cross-platform terminal color utility "
            "inspired by the Windows CMD color command."
        ),
    )

    parser.add_argument(
        "command",
        nargs="?",
        default="help",
        metavar="COMMAND",
        help="Preset (a-z) or command (list, version, help, reset)",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"colorak {__version__}",
    )

    args = parser.parse_args()
    command = args.command.lower().strip()

    # ---------------------------
    # Built-in Commands
    # ---------------------------

    if command == "help":
        parser.print_help()
        return

    if command == "version":
        print(f"colorak {__version__}")
        return

    if command == "list":
        print_all_presets()
        return

    if command == "reset":
        print(RESET, end="")
        return

    # ---------------------------
    # Color Presets (a-z)
    # ---------------------------

    if len(command) == 1 and command.isalpha():
        if not print_color_preview(command):
            print(
                f"Unknown preset '{command}'.\n"
                "Run 'colorak list' to see available presets."
            )
        return

    # ---------------------------
    # Invalid Command
    # ---------------------------

    print(f"Unknown command '{command}'.\n" "Run 'colorak help' for usage.")


if __name__ == "__main__":
    main()

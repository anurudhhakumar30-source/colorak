"""
Unit tests for the colorak package.
"""

import unittest

from colorak.colors import COLOR_PRESETS, Preset
from colorak.utils import get_preset


class TestColorPresets(unittest.TestCase):
    """Tests for color presets."""

    def test_total_presets(self):
        """There should be exactly 26 presets."""
        self.assertEqual(len(COLOR_PRESETS), 26)

    def test_first_preset(self):
        """Preset 'a' should exist."""
        preset = get_preset("a")

        self.assertIsNotNone(preset)
        self.assertEqual(preset.code, "a")
        self.assertEqual(preset.foreground, "Black")
        self.assertEqual(preset.background, "Green")

    def test_last_preset(self):
        """Preset 'z' should exist."""
        preset = get_preset("z")

        self.assertIsNotNone(preset)
        self.assertEqual(preset.code, "z")

    def test_uppercase_lookup(self):
        """Uppercase letters should also work."""
        preset = get_preset("A")

        self.assertIsNotNone(preset)
        self.assertEqual(preset.code, "a")

    def test_invalid_number(self):
        """Numbers should return None."""
        self.assertIsNone(get_preset("1"))

    def test_invalid_symbol(self):
        """Symbols should return None."""
        self.assertIsNone(get_preset("@"))

    def test_empty_string(self):
        """Empty string should return None."""
        self.assertIsNone(get_preset(""))

    def test_returns_preset_object(self):
        """Returned object must be a Preset."""
        preset = get_preset("c")

        self.assertIsInstance(preset, Preset)


if __name__ == "__main__":
    unittest.main()

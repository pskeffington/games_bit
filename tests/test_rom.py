"""Deterministic tooling tests; emulator behavior is independently reviewed."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from make_chr import generate  # noqa: E402
from check_rom import validate, EXPECTED_SIZE  # noqa: E402


class CHRTests(unittest.TestCase):
    def test_chr_shape_and_original_tile(self):
        data = generate()
        self.assertEqual(len(data), 8192)
        self.assertEqual(data[:16], bytes(16))
        self.assertNotEqual(data[16:24], bytes(8))
        self.assertEqual(data[24:32], bytes(8))
        self.assertEqual(data[32:], bytes(8192 - 32))

    def test_reproducible(self):
        self.assertEqual(generate(), generate())

    def test_invalid_rom_rejected(self):
        with self.assertRaises(AssertionError):
            validate(bytes(EXPECTED_SIZE))


if __name__ == "__main__":
    unittest.main()

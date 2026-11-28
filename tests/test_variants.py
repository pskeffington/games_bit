"""Static test of game-mode packaging contracts (not an emulator)."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_variants import validate_variants


class VariantPackagingTests(unittest.TestCase):
    def test_rejects_same_game_for_every_mode(self):
        with TemporaryDirectory() as tmp:
            paths = [Path(tmp, f"mode{i}.nes") for i in range(4)]
            for path in paths:
                path.write_bytes(b"identical")
            with self.assertRaises(ValueError):
                validate_variants(paths)

    def test_rejects_missing_variant(self):
        with self.assertRaises(ValueError):
            validate_variants([])


if __name__ == "__main__":
    unittest.main()

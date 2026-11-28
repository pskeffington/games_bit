"""Validate the authored game-type registry without pretending to run emulator tests."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT / "games/catalog.json").read_text())

    def test_unique_game_ids_and_mode_selectors(self):
        games = self.catalog["games"]
        self.assertEqual({g["id"] for g in games}, {"collect", "chase", "survival"})
        self.assertEqual(sorted(g["mode"] for g in games), [0, 1, 2])
        self.assertEqual(len({g["rom"] for g in games}), len(games))

    def test_game_manifests_have_implementation_and_docs(self):
        for game in self.catalog["games"]:
            with self.subTest(game=game["id"]):
                self.assertTrue(game["mechanics"])
                self.assertTrue((ROOT / "games" / game["id"] / "README.md").is_file())
                self.assertEqual(game["rom"], f"build/nes_{game['id']}.nes")

    def test_hardware_contract(self):
        self.assertEqual(self.catalog["mapper"], 0)
        self.assertEqual(self.catalog["cartridge"], "NROM-256")


if __name__ == "__main__":
    unittest.main()

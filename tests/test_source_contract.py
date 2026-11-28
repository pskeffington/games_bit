"""Static NES safety-contract checks; no runtime/emulation claims."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class EngineSourceContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (ROOT / "src/nes/main.s").read_text()
        cls.rules = (ROOT / "src/nes/engine/rules.inc").read_text()

    def test_oam_commit_gate_precedes_shadow_edits(self):
        body = self.source.split("update_player:", 1)[1].split('.include "engine/rules.inc"', 1)[0]
        self.assertLess(body.index("sta oam_ready"), body.index("sta $0200"))
        self.assertLess(body.index("sta $0209"), body.rindex("sta oam_ready"))
        nmi = self.source.split("\nnmi:", 1)[1].split("\nirq:", 1)[0]
        self.assertLess(nmi.index("lda oam_ready"), nmi.index("sta OAMDMA"))
        self.assertIn("beq @skip_dma", nmi)

    def test_controller_edge_state_contract(self):
        self.assertIn("old_buttons:  .res 1", self.source)
        self.assertIn("lda old_buttons", self.source)
        self.assertIn("and #$10", self.source)
        self.assertIn("jsr reset_round", self.source)

    def test_frame_serial_and_hardware_init(self):
        self.assertIn("inc frame_serial", self.source)
        self.assertIn("sta $4015", self.source)
        self.assertEqual(self.source.count("sta PPUSCROLL"), 2)
        self.assertIn("bit PPUSTATUS", self.source)

    def test_collisions_return_carry(self):
        self.assertIn("detect_overlap:", self.rules)
        self.assertIn("sec\n    rts", self.rules)
        self.assertIn("clc\n    rts", self.rules)


if __name__ == "__main__":
    unittest.main()

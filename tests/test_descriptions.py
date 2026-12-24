"""Regression tests for the symbol description conventions."""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from validate_library import description_errors


class DescriptionTests(unittest.TestCase):
    def test_adjustable_shunt(self):
        valid = "Adjustable Shunt Regulator 2.495–36V 100mA 1%, TO-92"
        for desc in (valid, valid.replace(" 1%", ""), valid.replace("–", "-")):
            with self.subTest(description=desc):
                errors = description_errors("rayslib-analog-tht", "TL431ACLP", desc)
                self.assertEqual(bool(errors), desc != valid)

    def test_mosfet_mode(self):
        for mode in ("Enhancement", "Depletion", "E-MOSFET", "D-MOSFET", "MOSFET"):
            with self.subTest(mode=mode):
                description = f"N-Channel {mode} 60V 200mA, TO-92"
                errors = description_errors("rayslib-mosfet-tht", "Q1", description)
                self.assertEqual(bool(errors), mode not in ("Enhancement", "Depletion"))

    def test_opamp_family_name(self):
        library = "rayslib-opamp-tht"
        valid = "Dual Low-Noise JFET-Input 5.25MHz, PDIP-8"
        self.assertEqual(description_errors(library, "TL072CP", valid), [])
        for label in ("Op-Amp", "Opamp", "Op Amp", "Operational Amplifier"):
            with self.subTest(label=label):
                description = valid.replace("5.25MHz", f"{label} 5.25MHz")
                self.assertTrue(description_errors(library, "TL072CP", description))

    def test_documented_diode_arrays(self):
        guide = (ROOT / "docs/SYMBOL_CONVENTIONS.md").read_text(encoding="utf-8")
        section = guide.split("### Multi-diode packages")[1].split("###")[0]
        examples = re.findall(r"^\| (\w+) \| `([^`]+)` \|$", section, re.M)
        self.assertTrue(examples)
        for name, description in examples:
            with self.subTest(name=name):
                self.assertEqual(description_errors("rayslib-diode-smd", name, description), [])

    def test_diode_format(self):
        for body in (
            "Fast Switching Diode 100V 150mA",
            "Dual Schottky 30V 200mA",
            "Schottky Common Cathode 30V 200mA",
            "Triple Schottky Independent 200mA 30V",
            "Quad Fast Switching 100V 200mA",
            "Dual Low-Leakage 85V 160mA",
            "Zener 12V 400mW",
        ):
            with self.subTest(body=body):
                self.assertTrue(description_errors("rayslib-diode-smd", "D1", body + ", SOT-23"))

    def test_general_format(self):
        library = "rayslib-jfet-tht"
        body = "N-Channel Depletion VDS 25V ID 100mA max IDSS 2–20mA VGS(off) -8V max"
        valid = body + ", TO-92 (onsemi S-G-D)"
        self.assertEqual(description_errors(library, "2N3819", valid), [])
        for description in (
            body, body + ", ", body + ",TO-92", "2N3819 " + valid,
            "SPICE Model " + valid, valid.replace("25V", "25 V"),
            valid.replace(" ID ", "  ID "), valid.replace(" ID ", "\nID "),
        ):
            with self.subTest(description=description):
                self.assertTrue(description_errors(library, "2N3819", description))

    def test_redundant_transistor_name(self):
        description = "NPN General Purpose Transistor 40V 200mA hFE 100–300, TO-92"
        self.assertTrue(description_errors("rayslib-bjt-tht", "2N3904", description))

    def test_gain_range_needs_en_dash(self):
        description = "NPN General Purpose 40V 200mA hFE 100-300, TO-92"
        self.assertTrue(description_errors("rayslib-bjt-tht", "2N3904", description))

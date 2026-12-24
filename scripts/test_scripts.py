"""Unit tests for init_family_workspace.py and indian_calendar.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from indian_calendar import ce_to_era, check_gap, era_to_ce, generation_table
from init_family_workspace import scaffold


class CalendarTests(unittest.TestCase):
    def test_kollam_era(self) -> None:
        lo, hi, _ = era_to_ce("me", 1012)
        self.assertEqual((lo, hi), (1836, 1837))
        lo, hi, _ = era_to_ce("me", 1100)
        self.assertEqual((lo, hi), (1924, 1925))

    def test_vikram_samvat(self) -> None:
        lo, hi, _ = era_to_ce("vs", 1957)
        self.assertEqual((lo, hi), (1900, 1901))

    def test_saka_and_bengali_and_fasli(self) -> None:
        self.assertEqual(era_to_ce("saka", 1822)[:2], (1900, 1901))
        self.assertEqual(era_to_ce("bs", 1307)[:2], (1900, 1901))
        self.assertEqual(era_to_ce("fasli-north", 1308)[:2], (1900, 1901))
        self.assertEqual(era_to_ce("fasli-south", 1310)[:2], (1900, 1901))

    def test_hijri_and_reverse(self) -> None:
        lo, hi, _ = era_to_ce("ah", 1318)
        self.assertTrue(lo <= 1900 <= hi)
        rev_lo, rev_hi, _ = ce_to_era("me", 1925)
        self.assertEqual((rev_lo, rev_hi), (1100, 1101))

    def test_gap_and_generations(self) -> None:
        self.assertIn("UNLIKELY", check_gap(43, 37))
        self.assertIn("IMPOSSIBLE", check_gap(30, 45))
        self.assertIn("PLAUSIBLE", check_gap(65, 35))
        tbl = generation_table(1995, depth=8)
        self.assertIn("| 8 | 5x Great-grandparents |", tbl)
        self.assertIn("| 254 |", tbl)


class WorkspaceTests(unittest.TestCase):
    def test_scaffold_and_no_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "my-family"
            created = scaffold(root, "Sharma - Verma", "Uttar Pradesh")
            self.assertEqual(len(created), 7)
            self.assertTrue((root / "FAMILY_TREE.md").exists())
            self.assertTrue((root / "SOURCES.md").exists())
            self.assertTrue((root / "research" / "INDEX.md").exists())
            # Second call without --force should not overwrite
            second = scaffold(root, "Other", "Kerala", force=False)
            self.assertEqual(second, [])
            self.assertIn("Sharma - Verma", (root / "FAMILY_TREE.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

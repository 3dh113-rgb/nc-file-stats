#!/usr/bin/env python3
"""Tests for nc_file_stats."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from nc_file_stats import analyze_file, analyze_text, main


SAMPLE = """(synthetic example NC — not a real part program)
O0001
G90 G54
T01 M06
G0 X0 Y0
G1 Z-1.0 F100
T02 M06
G00 X10
G01 Y10
; end comment
M30
"""


class TestAnalyze(unittest.TestCase):
    def test_counts(self):
        s = analyze_text(SAMPLE, "sample")
        self.assertGreater(s.line_count, 5)
        self.assertGreaterEqual(s.comment_lines, 1)
        self.assertEqual(s.tool_numbers, {1, 2})
        self.assertGreaterEqual(s.g0_count, 2)  # G0 and G00
        self.assertGreaterEqual(s.g1_count, 2)  # G1 and G01

    def test_file(self):
        with tempfile.NamedTemporaryFile("w", suffix=".nc", delete=False) as f:
            f.write(SAMPLE)
            path = f.name
        try:
            s = analyze_file(Path(path))
            self.assertEqual(s.tool_numbers, {1, 2})
        finally:
            os.unlink(path)


class TestCLI(unittest.TestCase):
    def test_example_file(self):
        root = Path(__file__).resolve().parents[1]
        example = root / "examples" / "synthetic_demo.nc"
        self.assertTrue(example.is_file())
        self.assertEqual(main([str(example)]), 0)


if __name__ == "__main__":
    unittest.main()

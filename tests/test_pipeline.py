import unittest

from netlog.pipeline import parse


class ParseTest(unittest.TestCase):
    def test_valid_line(self):
        row = parse("2026-01-01T00:00:00 R1 %SYS-5-CONFIG_I: Configured from console")
        self.assertEqual(row[1:5], ("R1", "SYS", 5, "CONFIG_I"))

    def test_malformed_line(self):
        self.assertIsNone(parse("garbage"))

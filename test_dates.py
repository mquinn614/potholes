from datetime import date
import unittest
from nyc_dates import parse_date


class Dates(unittest.TestCase):
    def test_formats(self):
        for value in ("03/04/2026", "2026/03/04 00:00:00", "2026-03-04T00:00:00"):
            self.assertEqual(parse_date(value), date(2026, 3, 4))

    def test_invalid(self):
        for value in (None, "", "03/04/26", "2026/02/30 00:00:00"):
            with self.assertRaises(ValueError):
                parse_date(value)

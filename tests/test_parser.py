"""Свои тесты чтения чеков."""
import os
import tempfile
import unittest
from decimal import Decimal, InvalidOperation

from trip.parser import parse_number, read_receipts
from trip.volume import Volume

CSV_TEXT = """01.11.2026; Владивосток; Приморский край; АИ-95; 100; 29,60; 2 422,46
02.11.2026; Уссурийск; Приморский край; АИ-95; 145; 19.71; 1620.36
01.11.2026; Владивосток; Приморский край; АИ-92; 200; 10,00; 500,00
заметка про шиномонтаж; 500
03.11.2026; Никольск; Приморский край; АИ-95; 145; 19.71; 1620.36
04.11.2026; Дальнереченск; Приморский край; АИ-95; abc; def; ghi
"""


class ParseNumberTest(unittest.TestCase):
    def test_three_formats(self):
        self.assertEqual(parse_number("1 405,32"), Decimal("1405.32"))
        self.assertEqual(parse_number("84 312"), Decimal("84312"))
        self.assertEqual(parse_number("1620.36"), Decimal("1620.36"))

    def test_invalid_raises(self):
        with self.assertRaises(InvalidOperation):
            parse_number("кофе")


class ReadReceiptsTest(unittest.TestCase):
    def test_bad_lines_skipped_and_logged(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "receipts.csv")
            with open(path, "w", encoding="utf-8") as file:
                file.write(CSV_TEXT)
            with self.assertLogs("trip.parser", level="WARNING") as logs:
                receipts = read_receipts(path)
        self.assertEqual(len(receipts), 2)
        self.assertEqual(receipts[0]["odometer"], 100)
        self.assertEqual(receipts[0]["liters"], Volume(29, 600))
        self.assertEqual(receipts[0]["cost"], Decimal("2422.46"))
        self.assertGreaterEqual(len(logs.output), 3)

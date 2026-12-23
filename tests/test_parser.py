"""Тесты чтения и разбора чеков."""
import os
import tempfile
import unittest
from decimal import Decimal, InvalidOperation

from trip.parser import parse_number, read_receipts
from trip.volume import Volume


class ParseNumberTest(unittest.TestCase):
    def test_spaces_and_comma(self):
        self.assertEqual(parse_number("1 405,32"), Decimal("1405.32"))

    def test_nbsp(self):
        self.assertEqual(parse_number("1\u00a0405,32"), Decimal("1405.32"))

    def test_plain(self):
        self.assertEqual(parse_number("84312"), Decimal("84312"))

    def test_invalid_raises(self):
        with self.assertRaises(InvalidOperation):
            parse_number("кофе")


def read_text(text):
    """Пишет текст в CSV во временной папке и читает его через read_receipts."""
    tmp = tempfile.TemporaryDirectory()
    try:
        path = os.path.join(tmp.name, "receipts.csv")
        with open(path, "w", encoding="utf-8", newline="") as file:
            file.write(text)
        return read_receipts(path)
    finally:
        tmp.cleanup()


class ReadReceiptsTest(unittest.TestCase):
    def read_with_logs(self, text):
        """То же, но с перехватом предупреждений журнала."""
        tmp = tempfile.TemporaryDirectory()
        try:
            path = os.path.join(tmp.name, "receipts.csv")
            with open(path, "w", encoding="utf-8", newline="") as file:
                file.write(text)
            with self.assertLogs("trip.parser", level="WARNING") as logs:
                receipts = read_receipts(path)
            return receipts, logs.output
        finally:
            tmp.cleanup()

    def test_row_parsed(self):
        receipts = read_text("01.11.2026; Новосибирск; Новосибирская обл.; АИ-95; 84 312; 18,97; 1 405,32\n")
        self.assertEqual(len(receipts), 1)
        receipt = receipts[0]
        self.assertEqual(receipt["date"], "01.11.2026")
        self.assertEqual(receipt["city"], "Новосибирск")
        self.assertEqual(receipt["region"], "Новосибирская обл.")
        self.assertEqual(receipt["odometer"], 84312)
        self.assertEqual(receipt["liters"], Volume(18, 970))
        self.assertEqual(receipt["cost"], Decimal("1405.32"))

    def test_blank_and_comment_lines_skipped(self):
        receipts = read_text("\n   \n# комментарий\n01.11.2026; A; Б; АИ-95; 10; 5; 250,00\n\n")
        self.assertEqual(len(receipts), 1)
        self.assertEqual(receipts[0]["odometer"], 10)

    def test_wrong_field_count_warns(self):
        receipts, logs = self.read_with_logs("01.11.2026; А; Б; АИ-95; 10; 5\n")
        self.assertEqual(receipts, [])
        self.assertIn("не из 7 полей", logs[0])

    def test_wrong_fuel_warns(self):
        receipts, logs = self.read_with_logs("01.11.2026; А; Б; АИ-92; 10; 5; 250\n")
        self.assertEqual(receipts, [])
        self.assertIn("не АИ-95", logs[0])

    def test_bad_number_warns(self):
        receipts, logs = self.read_with_logs("01.11.2026; А; Б; АИ-95; 10; x,y; 250\n")
        self.assertEqual(receipts, [])
        self.assertIn("нечитаемое число", logs[0])

    def test_duplicate_odometer_warns(self):
        receipts, logs = self.read_with_logs(
            "01.11.2026; А; Б; АИ-95; 100; 10; 500\n"
            "02.11.2026; В; Г; АИ-95; 100; 10; 500\n"
            "03.11.2026; Д; Е; АИ-95; 90; 10; 500\n"
        )
        self.assertEqual(len(receipts), 1)
        self.assertIn("дубль", logs[0])
        self.assertIn("дубль", logs[1])

"""Стартовые тесты от преподавателя. Не меняйте этот файл.

Свои тесты (не меньше 6) пишите в test_volume.py, test_parser.py, test_fuel.py, test_storage.py —
стартовые в эти 6 не входят.
"""
import unittest
from decimal import Decimal

from trip.fuel import avg_consumption, price_per_liter, total_cost
from trip.parser import parse_number, read_receipts
from trip.volume import Volume

DATA = "data/receipts.csv"


class StarterTestCase(unittest.TestCase):
    def test_volume(self):
        v = Volume.from_text("18,97")
        self.assertEqual((v.liters, v.milliliters), (18, 970))
        self.assertEqual(Volume(1, 500) + Volume(milliliters=600), Volume(2, 100))
        self.assertEqual(str(Volume(26, 90)), "26 л 90 мл")

    def test_parse_number(self):
        self.assertEqual(parse_number("1 405,32"), Decimal("1405.32"))
        self.assertEqual(parse_number("84 312"), Decimal("84312"))

    def test_read_receipts(self):
        receipts = read_receipts(DATA)
        self.assertEqual(len(receipts), 26)
        self.assertEqual(sum(r["liters"] for r in receipts), Volume(563, 330))
        self.assertEqual(receipts[0]["city"], "Владивосток")
        self.assertEqual(receipts[-1]["odometer"] - receipts[0]["odometer"], 5925)

    def test_price_per_liter(self):
        self.assertEqual(price_per_liter(read_receipts(DATA)[0]), Decimal("81.84"))

    def test_consumption_and_cost(self):
        receipts = read_receipts(DATA)
        self.assertEqual(avg_consumption(receipts), Decimal("9.01"))
        self.assertEqual(total_cost(receipts), Decimal("45584.89"))


if __name__ == "__main__":
    unittest.main()

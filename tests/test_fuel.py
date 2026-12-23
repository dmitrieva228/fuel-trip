"""Тесты расчётов по чекам."""
import unittest
from decimal import Decimal

from trip.fuel import avg_consumption, by_region, cost_per_100km, price_per_liter, total_cost
from trip.volume import Volume


def make_receipts():
    """Три чека: 0 км, 100 км, 300 км."""
    return [
        {
            "date": "01.11.2026",
            "city": "Новосибирск",
            "region": "Регион 1",
            "odometer": 0,
            "liters": Volume(20),
            "cost": Decimal("1000.00"),
        },
        {
            "date": "02.11.2026",
            "city": "Барнаул",
            "region": "Регион 2",
            "odometer": 100,
            "liters": Volume(10),
            "cost": Decimal("490.00"),
        },
        {
            "date": "03.11.2026",
            "city": "Кемерово",
            "region": "Регион 1",
            "odometer": 300,
            "liters": Volume(15),
            "cost": Decimal("600.00"),
        },
    ]


class PricePerLiterTest(unittest.TestCase):
    def test_price_per_liter(self):
        self.assertEqual(price_per_liter(make_receipts()[0]), Decimal("50.00"))

    def test_price_per_liter_half_up(self):
        # 10.00 / 80 л = 0.125 -> по ROUND_HALF_UP это 0.13, а не 0.12
        receipt = {"liters": Volume(80), "cost": Decimal("10.00")}
        self.assertEqual(price_per_liter(receipt), Decimal("0.13"))


class ConsumptionTest(unittest.TestCase):
    def test_avg_consumption_three_receipts(self):
        # литры без первого: 10 + 15 = 25 л; 25 / 300 км * 100 = 8.33 л/100 км
        self.assertEqual(avg_consumption(make_receipts()), Decimal("8.33"))

    def test_avg_consumption_two_receipts(self):
        # 10 л на участке 0–100 км = ровно 10.00 л/100 км
        self.assertEqual(avg_consumption(make_receipts()[:2]), Decimal("10.00"))


class CostTest(unittest.TestCase):
    def test_total_cost(self):
        self.assertEqual(total_cost(make_receipts()), Decimal("2090.00"))

    def test_cost_per_100km(self):
        # без первого чека: 490 + 600 = 1090 руб.; 1090 / 300 км * 100 = 363.33
        self.assertEqual(cost_per_100km(make_receipts()), Decimal("363.33"))


class ByRegionTest(unittest.TestCase):
    def test_by_region_sorted_and_accumulated(self):
        regions = by_region(make_receipts())
        # Регион 1 набрал 20 + 15 = 35 л и 1600 руб. (45.71 руб/л), Регион 2 — 10 л и 490 руб. (49.00 руб/л)
        self.assertEqual(list(regions), ["Регион 2", "Регион 1"])
        self.assertEqual(regions["Регион 1"]["liters"], Volume(35))
        self.assertEqual(regions["Регион 1"]["cost"], Decimal("1600.00"))
        self.assertEqual(regions["Регион 1"]["price"], Decimal("45.71"))
        self.assertEqual(regions["Регион 2"]["price"], Decimal("49.00"))

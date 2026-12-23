"""Свои тесты расчётов."""
import unittest
from decimal import Decimal

from trip.fuel import avg_consumption, by_region, cost_per_100km, price_per_liter, total_cost
from trip.volume import Volume


def as_liters(value):
    """Volume -> Decimal, остальные значения — как есть."""
    if isinstance(value, Volume):
        return value.to_decimal()
    return value


def make_receipts():
    first = {
        "date": "01.11.2026",
        "city": "А",
        "region": "Регион 1",
        "odometer": 0,
        "liters": Volume(20),
        "cost": Decimal("1000.00"),
    }
    second = {
        "date": "02.11.2026",
        "city": "Б",
        "region": "Регион 2",
        "odometer": 100,
        "liters": Volume(10),
        "cost": Decimal("490.00"),
    }
    return [first, second]


class FuelTest(unittest.TestCase):
    def test_price_per_liter(self):
        receipt = {"liters": Volume(30), "cost": Decimal("899.10")}
        self.assertEqual(price_per_liter(receipt), Decimal("29.97"))

    def test_avg_consumption_without_first(self):
        value = as_liters(avg_consumption(make_receipts()))
        self.assertAlmostEqual(float(value), 10.0, places=2)

    def test_total_cost_includes_first(self):
        self.assertEqual(total_cost(make_receipts()), Decimal("1490.00"))

    def test_cost_per_100km(self):
        value = as_liters(cost_per_100km(make_receipts()))
        self.assertAlmostEqual(float(value), 490.0, places=2)

    def test_by_region_sorted_by_price(self):
        regions = by_region(make_receipts())
        self.assertEqual(list(regions.keys()), ["Регион 1", "Регион 2"])
        self.assertEqual(regions["Регион 1"]["liters"], Volume(20))

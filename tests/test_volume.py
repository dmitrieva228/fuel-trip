"""Тесты класса Volume."""
import unittest
from decimal import Decimal

from trip.volume import Volume


class VolumeConstructorTest(unittest.TestCase):
    def test_liters_and_milliliters(self):
        volume = Volume(18, 970)
        self.assertEqual(volume.liters, 18)
        self.assertEqual(volume.milliliters, 970)
        self.assertEqual(volume.total_ml, 18970)

    def test_defaults_zero(self):
        volume = Volume()
        self.assertEqual((volume.liters, volume.milliliters, volume.total_ml), (0, 0, 0))

    def test_milliliters_overflow_carries(self):
        volume = Volume(0, 1500)
        self.assertEqual(volume.liters, 1)
        self.assertEqual(volume.milliliters, 500)

    def test_not_int_raises_type_error(self):
        for args in (("1", 0), (1.5, 0), (1, "0"), (1, 1.0)):
            with self.assertRaises(TypeError):
                Volume(*args)

    def test_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            Volume(-1)
        with self.assertRaises(ValueError):
            Volume(0, -5)
        with self.assertRaises(ValueError):
            Volume(1, -2000)


class VolumeFromTextTest(unittest.TestCase):
    def test_from_text_comma(self):
        self.assertEqual(Volume.from_text("18,97"), Volume(18, 970))

    def test_from_text_dot(self):
        self.assertEqual(Volume.from_text("25.4"), Volume(25, 400))

    def test_from_text_integer(self):
        self.assertEqual(Volume.from_text("30"), Volume(30, 0))

    def test_from_text_strips_spaces(self):
        self.assertEqual(Volume.from_text(" 18,97 "), Volume(18, 970))

    def test_from_text_too_many_digits_raises(self):
        for text in ("0,1234", "1.2345"):
            with self.assertRaises(ValueError):
                Volume.from_text(text)

    def test_from_text_not_a_number_raises(self):
        for text in ("abc", "", ",", ".", "1,2,3", "1e5"):
            with self.assertRaises(ValueError):
                Volume.from_text(text)


class VolumeToDecimalTest(unittest.TestCase):
    def test_to_decimal(self):
        self.assertEqual(Volume(18, 970).to_decimal(), Decimal("18.97"))
        self.assertEqual(Volume(25, 400).to_decimal(), Decimal("25.40"))
        self.assertEqual(Volume(30).to_decimal(), Decimal("30.000"))


class VolumeArithmeticTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(Volume(18, 970) + Volume(7, 360), Volume(26, 330))

    def test_add_not_implemented(self):
        self.assertIs(Volume(1).__add__("5"), NotImplemented)

    def test_sum_uses_radd(self):
        self.assertEqual(sum([Volume(1, 100), Volume(2, 900)]), Volume(4))

    def test_radd_not_implemented(self):
        self.assertIs(Volume(1).__radd__(5), NotImplemented)

    def test_exact_sum_three_receipts(self):
        total = sum([Volume(21, 660), Volume.from_text("18,97"), Volume.from_text("29,6")])
        self.assertEqual(total, Volume(70, 230))

    def test_sub(self):
        self.assertEqual(Volume(2, 500) - Volume(0, 500), Volume(2, 0))

    def test_sub_to_zero(self):
        self.assertEqual(Volume(1) - Volume(1), Volume())

    def test_sub_negative_raises(self):
        with self.assertRaises(ValueError):
            Volume(1) - Volume(2)

    def test_sub_not_implemented(self):
        self.assertIs(Volume(1).__sub__("5"), NotImplemented)


class VolumeComparisonTest(unittest.TestCase):
    def test_eq(self):
        self.assertEqual(Volume(1, 5), Volume(0, 1005))
        self.assertNotEqual(Volume(1), Volume(2))

    def test_eq_not_implemented(self):
        self.assertIs(Volume(1).__eq__("1"), NotImplemented)

    def test_ordering(self):
        self.assertTrue(Volume(1) < Volume(2))
        self.assertTrue(Volume(2) > Volume(1))
        self.assertTrue(Volume(1) <= Volume(1))
        self.assertTrue(Volume(1) >= Volume(1))
        self.assertTrue(Volume(1) <= Volume(2))
        self.assertTrue(Volume(2) >= Volume(1))

    def test_lt_not_implemented(self):
        self.assertIs(Volume(1).__lt__("1"), NotImplemented)

    def test_hash_same_ml_same_hash(self):
        self.assertEqual(hash(Volume(1, 5)), hash(Volume(0, 1005)))

    def test_repr(self):
        self.assertEqual(repr(Volume(1, 2)), "Volume(1, 2)")

    def test_str(self):
        self.assertEqual(str(Volume(26, 90)), "26 л 90 мл")

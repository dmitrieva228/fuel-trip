"""Свои тесты класса Volume."""
import unittest

from trip.volume import Volume


class VolumeFromTextTest(unittest.TestCase):
    def test_from_text_comma(self):
        self.assertEqual(Volume.from_text("18,97"), Volume(18, 970))

    def test_from_text_dot(self):
        self.assertEqual(Volume.from_text("25.4"), Volume(25, 400))

    def test_from_text_integer(self):
        self.assertEqual(Volume.from_text("30"), Volume(30, 0))

    def test_from_text_word_raises(self):
        with self.assertRaises(ValueError):
            Volume.from_text("двадцать")

    def test_from_text_too_many_decimals_raises(self):
        with self.assertRaises(ValueError):
            Volume.from_text("1,2345")


class VolumeSumTest(unittest.TestCase):
    def test_tenth_three_times(self):
        tenth = Volume.from_text("0,1")
        self.assertEqual(tenth + tenth + tenth, Volume.from_text("0,3"))

    def test_sum_function(self):
        liters = [Volume.from_text("18,97"), Volume.from_text("25,4"), Volume.from_text("30")]
        self.assertEqual(sum(liters, Volume()), Volume(74, 370))

    def test_properties(self):
        v = Volume.from_text("18,97")
        self.assertEqual(v.liters, 18)
        self.assertEqual(v.milliliters, 970)
        self.assertEqual(v.total_ml, 18970)

    def test_str(self):
        self.assertEqual(str(Volume(26, 90)), "26 л 90 мл")

    def test_compare(self):
        self.assertLess(Volume(1, 0), Volume(1, 1))
        self.assertGreaterEqual(Volume(2, 0), Volume(1, 999))

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            Volume(liters=-1)

    def test_not_int_raises(self):
        with self.assertRaises(TypeError):
            Volume(liters=1.5)

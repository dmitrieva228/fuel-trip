"""Свои тесты сохранения отчёта."""
import json
import os
import tempfile
import unittest
from decimal import Decimal

from trip.storage import save_json
from trip.volume import Volume


class StorageTest(unittest.TestCase):
    def test_save_json_in_temp_dir(self):
        report = {
            "маршрут": "Владивосток → Новосибирск",
            "залито_всего": str(Volume(563, 330)),
            "стоимость": Decimal("45584.89"),
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "report.json")
            save_json(path, report)
            with open(path, encoding="utf-8") as file:
                data = json.load(file)
            with open(path, encoding="utf-8") as file:
                text = file.read()
        self.assertEqual(data["стоимость"], "45584.89")
        self.assertEqual(data["залито_всего"], "563 л 330 мл")
        self.assertIn("Владивосток", text)
        self.assertNotIn("\\u04", text)

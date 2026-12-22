"""Запись отчёта."""
import json


def save_json(path: str, report: dict) -> None:
    """Сохраняет отчёт в JSON.

    Параметры:
        path — куда сохранить, например "output/report.json".
        report — dict с результатами (маршрут, расход, стоимость, регионы).
    Decimal JSON не умеет: передайте json.dump параметр default=str.
    Кириллица — как есть (ensure_ascii=False), indent=2. Файл — только через with.
    """
    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, ensure_ascii=False, indent=2, default=str)

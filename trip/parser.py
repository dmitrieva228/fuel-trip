"""Чтение и разбор файла с чеками АЗС."""
import csv
import logging
from decimal import Decimal, InvalidOperation

from .volume import Volume

FIELDS_COUNT = 7
FUEL = "АИ-95"

logger = logging.getLogger(__name__)


def parse_number(text: str) -> Decimal:
    """Превращает число из чека в Decimal.

    Параметры:
        text — число как текст из файла: сумма «1 405,32» или пробег «84 312».
               Пробелы между разрядами убрать, запятую заменить точкой.
    Возвращает:
        Decimal: «1 405,32» -> Decimal('1405.32').
        Если текст не число, выбрасывает InvalidOperation.
    """
    cleaned = text.replace(" ", "").replace("\u00a0", "").replace(",", ".")
    return Decimal(cleaned)


def read_receipts(path: str) -> list:
    """Читает файл с чеками.

    Параметры:
        path — путь к CSV-файлу, например "data/receipts.csv".
               Разделитель полей «;», кодировка utf8. Формат строки:
               «дата; населённый пункт; регион; топливо; одометр, км; литры; сумма, руб.»
    Возвращает:
        list чеков по порядку пробега; чек — dict с ключами
        "date", "city", "region" (str), "odometer" (int, км),
        "liters" (Volume — через Volume.from_text), "cost" (Decimal, руб.).
    Пустые строки и строки с «#» пропускаются.
    Пропустить и записать в журнал logger.warning с номером строки:
        строку не из 7 полей; чек не на АИ-95 (например, кофе);
        строку с нечитаемым числом (InvalidOperation или ValueError от Volume);
        чек, где пробег не больше, чем у предыдущего принятого (дубль).
    Программа при этом не падает.
    """
    receipts = []
    last_odometer = None
    with open(path, encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")
        for line_number, row in enumerate(reader, start=1):
            fields = [field.strip() for field in row]
            if not any(fields):
                continue
            if fields[0].startswith("#"):
                continue
            if len(fields) != FIELDS_COUNT:
                logger.warning("Строка %s: не из %s полей, пропущена", line_number, FIELDS_COUNT)
                continue
            date, city, region, fuel, odometer_text, liters_text, cost_text = fields
            if fuel != FUEL:
                logger.warning("Строка %s: топливо '%s' — не %s, пропущена", line_number, fuel, FUEL)
                continue
            try:
                odometer = int(parse_number(odometer_text))
                liters = Volume.from_text(liters_text)
                cost = parse_number(cost_text)
            except (InvalidOperation, ValueError):
                logger.warning("Строка %s: нечитаемое число, пропущена", line_number)
                continue
            if last_odometer is not None and odometer <= last_odometer:
                logger.warning("Строка %s: пробег %s не больше предыдущего %s, дубль", line_number, odometer, last_odometer)
                continue
            last_odometer = odometer
            receipts.append({
                "date": date,
                "city": city,
                "region": region,
                "odometer": odometer,
                "liters": liters,
                "cost": cost,
            })
    return receipts

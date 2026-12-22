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
    # TODO: replace + Decimal из СТРОКИ
    raise NotImplementedError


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
    # TODO: with open(...), csv.reader(..., delimiter=";"), enumerate(..., start=1),
    #       strip() каждого поля, проверки, try/except (InvalidOperation, ValueError)
    raise NotImplementedError

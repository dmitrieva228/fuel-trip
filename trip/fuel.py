"""Расход бензина и стоимость."""
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

from .volume import ML_IN_LITER, Volume

KOPECK = Decimal("0.01")


def to_decimal(value: Fraction) -> Decimal:
    """Fraction -> Decimal с двумя знаками после точки (готовая функция-помощник)."""
    return (Decimal(value.numerator) / Decimal(value.denominator)).quantize(KOPECK, ROUND_HALF_UP)


def price_per_liter(receipt: dict) -> Decimal:
    """Цена литра по одному чеку.

    Параметры:
        receipt — один чек из read_receipts.
    Возвращает:
        Decimal: сумма / литры.to_decimal(), до копеек (quantize(KOPECK, ROUND_HALF_UP)).
    """
    raise NotImplementedError


def avg_consumption(receipts: list) -> Decimal:
    """Средний расход бензина, л/100 км.

    Параметры:
        receipts — все чеки из read_receipts по порядку пробега.
    Возвращает:
        Decimal с двумя знаками. Метод «от полного бака до полного»:
        литры всех чеков, КРОМЕ ПЕРВОГО (он только наполнил бак после покупки),
        делятся на пройденные км (пробег последнего чека минус пробег первого) и умножаются на 100.
        Литры складывайте как Volume (sum), затем
        to_decimal(Fraction(итог.total_ml * 100, км * ML_IN_LITER)).
    """
    raise NotImplementedError


def total_cost(receipts: list) -> Decimal:
    """Итоговая стоимость бензина за весь маршрут.

    Параметры:
        receipts — все чеки из read_receipts.
    Возвращает:
        Decimal: сумма всех чеков, руб. (первый чек тоже входит).
    """
    raise NotImplementedError


def cost_per_100km(receipts: list) -> Decimal:
    """Сколько стоили 100 км пути.

    Параметры:
        receipts — все чеки из read_receipts.
    Возвращает:
        Decimal с двумя знаками: сумма чеков без первого / пройденные км * 100, руб.
    """
    raise NotImplementedError


def by_region(receipts: list) -> dict:
    """Литры, рубли и средняя цена по регионам.

    Параметры:
        receipts — все чеки из read_receipts.
    Возвращает:
        dict {регион: {"liters": Volume, "cost": Decimal, "price": Decimal}},
        где price = cost / liters.to_decimal() до копеек; регионы — от самой высокой цены к самой низкой.
    """
    # TODO: dict.setdefault или dict.get, затем sorted(..., key=..., reverse=True)
    raise NotImplementedError

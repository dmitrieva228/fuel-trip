"""Класс Volume — объём топлива в литрах и миллилитрах без ошибок округления."""
from decimal import Decimal
from functools import total_ordering

ML_IN_LITER = 1000


@total_ordering                      # по __eq__ и __lt__ достроит <=, >, >=
class Volume:
    """Объём топлива. Внутри хранится ОДНО целое число — миллилитры (self._ml).

    Целые числа складываются точно, поэтому сумма 26 чеков будет ровно
    563 л 330 мл, а не 563.3299999999999, как во float.
    """

    def __init__(self, liters: int = 0, milliliters: int = 0):
        """Создаёт объём.

        Параметры:
            liters — целые литры (int), по умолчанию 0.
            milliliters — миллилитры (int), по умолчанию 0; можно больше 999:
                          Volume(milliliters=1500) — это 1 л 500 мл.
        Сохраняет self._ml = liters * 1000 + milliliters.
        Не int — TypeError; отрицательный итог — ValueError.
        """
        if not isinstance(liters, int) or not isinstance(milliliters, int):
            raise TypeError("liters и milliliters должны быть int")
        total = liters * ML_IN_LITER + milliliters
        if total < 0:
            raise ValueError("объём не может быть отрицательным")
        self._ml = total

    @classmethod
    def from_text(cls, text: str) -> "Volume":
        """Создаёт объём из текста чека.

        Параметры:
            text — литры как текст: «18,97», «25.4», «30».
        Возвращает:
            Volume: «18,97» -> 18 л 970 мл, «25.4» -> 25 л 400 мл.
        Больше трёх знаков после запятой или не число — ValueError.
        Подсказка: replace, partition("."), isdigit(), ljust(3, "0").
        """
        text = text.strip().replace(",", ".")
        whole, _, frac = text.partition(".")
        if not whole.isdigit() or (frac and not frac.isdigit()):
            raise ValueError(f"не похоже на литры: {text!r}")
        if len(frac) > 3:
            raise ValueError(f"слишком много знаков после запятой: {text!r}")
        frac = frac.ljust(3, "0")          # «4» -> «400», «» -> «000»
        return cls(int(whole), int(frac))

    @property
    def liters(self) -> int:
        """Целые литры: 18 л 970 мл -> 18."""
        return self._ml // ML_IN_LITER

    @property
    def milliliters(self) -> int:
        """Миллилитры сверх целых литров (0–999): 18 л 970 мл -> 970."""
        return self._ml % ML_IN_LITER

    @property
    def total_ml(self) -> int:
        """Весь объём в миллилитрах: 18 л 970 мл -> 18970."""
        return self._ml

    def to_decimal(self) -> Decimal:
        """Объём в литрах как Decimal: 18 л 970 мл -> Decimal('18.97')."""
        return Decimal(f"{self.liters}.{self.milliliters:03d}")

    def __add__(self, other):
        """self + other. Параметр other — другой Volume; иначе вернуть NotImplemented."""
        if not isinstance(other, Volume):
            return NotImplemented
        return Volume(0, self._ml + other._ml)

    def __radd__(self, other):
        """0 + self — нужен для sum(), который начинает с 0. other == 0 -> вернуть self."""
        if other == 0:
            return self
        return NotImplemented

    def __sub__(self, other):
        """self - other. Результат не может быть отрицательным (это проверит __init__)."""
        if not isinstance(other, Volume):
            return NotImplemented
        return Volume(0, self._ml - other._ml)

    def __eq__(self, other):
        """self == other: сравнить миллилитры. other не Volume -> NotImplemented."""
        if not isinstance(other, Volume):
            return NotImplemented
        return self._ml == other._ml

    def __lt__(self, other):
        """self < other: сравнить миллилитры. other не Volume -> NotImplemented."""
        if not isinstance(other, Volume):
            return NotImplemented
        return self._ml < other._ml

    def __hash__(self):
        return hash(self._ml)

    def __str__(self) -> str:
        """Для print и f-строк: Volume(26, 90) -> «26 л 90 мл»."""
        return f"{self.liters} л {self.milliliters} мл"

    def __repr__(self) -> str:
        return f"Volume({self.liters}, {self.milliliters})"

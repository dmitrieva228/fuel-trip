"""Эксперименты. Результаты и выводы перенесите в README.md."""
import copy
import os
from decimal import Decimal

from dotenv import load_dotenv

from trip.parser import read_receipts
from trip.volume import Volume


def experiment_float(receipts):
    """TODO 1: float против Volume."""
    print("=== TODO 1: float против Volume ===")
    float_total = sum(float(r["liters"].to_decimal()) for r in receipts)
    volume_total = sum((r["liters"] for r in receipts), Volume())
    print("Сумма литров как float:", repr(float_total))
    print("Сумма литров как Volume:", volume_total)
    print("float_total == 563.33 ?", float_total == 563.33)
    print("volume_total == Volume(563, 330) ?", volume_total == Volume(563, 330))
    print()
    print("0.1 + 0.2 =", 0.1 + 0.2)
    print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)
    print()
    print("Decimal(0.1) =", Decimal(0.1))
    print('Decimal("0.1") =', Decimal("0.1"))
    print("Decimal(0.1) == Decimal('0.1') ?", Decimal(0.1) == Decimal("0.1"))
    print("Вывод: float хранит число приближённо в двоичном виде, поэтому у суммы")
    print("может появиться хвост вроде 0.30000000000000004. Decimal('0.1') — точная")
    print("десятичная дробь. Decimal(0.1) неточен, потому что сам float 0.1 уже неточен.")
    print()


def experiment_copies(receipts):
    """TODO 2: три способа скопировать список чеков."""
    print("=== TODO 2: копирование списка чеков ===")
    a = receipts
    b_assignment = a
    b_copy = copy.copy(a)
    b_deep = copy.deepcopy(a)

    print("id(a)        =", id(a))
    print("id(b_assign) =", id(b_assignment))
    print("id(b_copy)   =", id(b_copy))
    print("id(b_deep)   =", id(b_deep))
    print("b_assign is a ?", b_assignment is a, "— это не копия, а то же самое")
    print("b_copy is a ?", b_copy is a, "  b_copy == a ?", b_copy == a)
    print("b_deep is a ?", b_deep is a, "  b_deep == a ?", b_deep == a)
    print()
    print("id первого чека: в a        =", id(a[0]))
    print("                 в b_assign =", id(b_assignment[0]))
    print("                 в b_copy   =", id(b_copy[0]))
    print("                 в b_deep   =", id(b_deep[0]))
    print()

    b_assignment[0]["liters"] = Volume(30)
    print('Меняем литры первого чека в b_assignment на Volume(30):')
    print("оригинал a[0]['liters'] =", a[0]["liters"], "← изменился: тот же список")
    print("b_copy[0]['liters']     =", b_copy[0]["liters"], "← тоже изменился: чек не копировался")
    print("b_deep[0]['liters']     =", b_deep[0]["liters"], "← не изменился: deepcopy скопировал всё")
    print()

    a[0]["liters"] = Volume.from_text("29,60")
    print("Оригинал восстановлен:", a[0]["liters"])
    print("Вывод: присваивание не копирует вовсе; copy.copy копирует только сам")
    print("список, а его элементы остаются общими; deepcopy копирует всё глубоко.")
    print()


def main():
    load_dotenv()
    data_file = os.getenv("DATA_FILE", "data/receipts.csv")
    receipts = read_receipts(data_file)
    experiment_float(receipts)
    experiment_copies(receipts)


if __name__ == "__main__":
    main()

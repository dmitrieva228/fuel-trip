"""Точка входа: python main.py"""
import logging
import os
from decimal import ROUND_HALF_UP

from dotenv import load_dotenv

from trip.fuel import KOPECK, avg_consumption, by_region, cost_per_100km, total_cost
from trip.parser import read_receipts
from trip.storage import save_json
from trip.volume import Volume


def as_decimal(value):
    """Volume -> Decimal, остальные значения — как есть."""
    if isinstance(value, Volume):
        return value.to_decimal()
    return value


def main():
    load_dotenv()
    data_file = os.getenv("DATA_FILE", "data/receipts.csv")
    output_dir = os.getenv("OUTPUT_DIR", "output")
    log_file = os.getenv("LOG_FILE", "trip.log")
    logging.basicConfig(
        filename=log_file,
        filemode="a",
        encoding="utf-8",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    os.makedirs(output_dir, exist_ok=True)

    receipts = read_receipts(data_file)
    logging.getLogger("trip.parser").info("Принято чеков: %s", len(receipts))

    km = receipts[-1]["odometer"] - receipts[0]["odometer"]
    liters_total = sum((receipt["liters"] for receipt in receipts), Volume())
    cost_total = total_cost(receipts)
    consumption = as_decimal(avg_consumption(receipts))
    cost_100 = as_decimal(cost_per_100km(receipts))
    price_avg = (cost_total / liters_total.to_decimal()).quantize(KOPECK, rounding=ROUND_HALF_UP)
    regions = by_region(receipts)

    print(f"Маршрут: {receipts[0]['city']} → {receipts[-1]['city']}, {km} км, чеков: {len(receipts)}")
    print(f"Залито всего: {liters_total}")
    print(f"Средний расход: {consumption:.2f} л/100 км")
    print(f"Стоимость бензина за весь маршрут: {cost_total} руб.")
    print(f"Стоимость 100 км: {cost_100:.2f} руб.")
    print(f"Средняя цена литра: {price_avg:.2f} руб.")
    print()
    print(f"{'Регион':<24}{'залито':<15}{'рубли':<8}{'руб./л'}")
    for region, info in regions.items():
        print(f"{region:<22}{str(info['liters']):>12}{info['cost']:>11}{info['price']:>9}")
    print()

    report = {
        "маршрут": f"{receipts[0]['city']} → {receipts[-1]['city']}",
        "пробег_км": km,
        "чеков": len(receipts),
        "залито_всего": str(liters_total),
        "средний_расход_л_на_100_км": f"{consumption:.2f}",
        "стоимость_маршрута_руб": str(cost_total),
        "стоимость_100_км_руб": f"{cost_100:.2f}",
        "цена_литра_руб": f"{price_avg:.2f}",
        "регионы": {
            region: {
                "залито": str(info["liters"]),
                "рубли": str(info["cost"]),
                "руб_за_литр": str(info["price"]),
            }
            for region, info in regions.items()
        },
    }
    report_path = os.path.join(output_dir, "report.json")
    save_json(report_path, report)
    print(f"Отчёт сохранён в {report_path}")


if __name__ == "__main__":
    main()

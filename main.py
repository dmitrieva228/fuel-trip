"""Точка входа: python main.py"""

# TODO: функция main() и запуск через if __name__ == "__main__":
#
# Что делает main() по шагам:
#   1. load_dotenv(); прочитать DATA_FILE, OUTPUT_DIR, LOG_FILE через os.getenv
#      (значения по умолчанию — вторым аргументом getenv).
#   2. logging.basicConfig(filename=..., filemode="a", encoding="utf8", level=logging.INFO, format=...)
#   3. os.makedirs(OUTPUT_DIR, exist_ok=True)
#   4. receipts = trip.read_receipts(DATA_FILE)
#   5. Вывести отчёт f-строками (образец — expected_output.txt): маршрут и км, литры,
#      средний расход, стоимость бензина за весь маршрут, стоимость 100 км,
#      средняя цена литра, таблица по регионам.
#   6. storage.save_json(os.path.join(OUTPUT_DIR, "report.json"), report)

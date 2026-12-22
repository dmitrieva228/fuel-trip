# С чего начать

Полный текст задания и критерии — в файле Zadanie.pdf.

## Что лежит в этой папке

| Файл | Что это | Что с ним делать |
| --- | --- | --- |
| `data/receipts.csv` | Чеки АЗС за поездку | Не менять |
| `.env.example` | Образец настроек | Скопировать в `.env` |
| `trip/volume.py` | Заготовка класса `Volume` (литры и миллилитры) | Написать методы вместо `raise NotImplementedError` — начните с него |
| `trip/parser.py`, `fuel.py`, `storage.py` | Заготовки: названия функций и описание каждого параметра | Написать тела функций вместо `raise NotImplementedError` |
| `trip/__init__.py` | Заготовка пакета | Добавить импорты и `__all__` |
| `main.py` | План функции `main()` в комментариях | Написать `main()` и запуск |
| `experiments.py` | Два эксперимента | Написать эксперименты |
| `tests/test_starter.py` | 5 стартовых тестов | Не менять; добиться, чтобы прошли |
| `expected_output.txt` | Каким должен быть вывод программы | Сверять свой вывод |
| `README.md` | Шаблон отчёта | Заполнить |

Имена функций и их параметры менять нельзя: на них опираются тесты.

## Первые шаги

1. Создайте на GitHub репозиторий `fuel-trip` (README и `.gitignore: Python`) и клонируйте его.
2. Скопируйте в него содержимое этой папки. Первый коммит: «Стартовый набор».
3. Создайте окружение и поставьте пакеты:
   ```
   python -m venv venv
   venv\Scripts\activate            (Windows)   |   source venv/bin/activate   (Linux, macOS)
   pip install python-dotenv coverage
   pip freeze > requirements.txt
   ```
4. Допишите в `.gitignore`: `venv/`, `.env`, `output/`, `*.log`, `.coverage`.
5. Скопируйте `.env.example` в `.env`.
6. Запустите стартовые тесты — сначала все упадут с `NotImplementedError`, это нормально:
   ```
   python -m unittest discover -s tests
   ```
7. Пишите части по порядку и после каждой делайте коммит.

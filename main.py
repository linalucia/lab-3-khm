"""Запуск: python main.py. Вхід із JSON-файлів, вихід у JSON-файл."""
import json
import logging
from pathlib import Path
from cinema import Cinema, JSONStorage


def main():
    folder = Path(__file__).resolve().parent
    logging.basicConfig(
        filename=folder / "cinema.log", level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
    )
    logger = logging.getLogger("cinema")

    # Тут відбувається Dependency Injection: передаємо готові об'єкти.
    storage = JSONStorage(folder / "catalog.json", folder / "results.json")
    cinema = Cinema(storage, logger)
    try:
        cinema.load_data()
        with (folder / "commands.json").open("r", encoding="utf-8") as file:
            commands = json.load(file)
        if not isinstance(commands, list):
            raise ValueError("commands.json повинен містити список команд")
        cinema.run_commands(commands)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
        logger.exception("Не вдалося виконати програму")
        raise


if __name__ == "__main__":
    main()

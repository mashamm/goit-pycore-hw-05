"""
Завдання 3: Аналізатор файлів логів.

Скрипт читає лог-файл, аналізує записи за рівнями логування
(INFO, ERROR, DEBUG, WARNING) та виводить статистику.
"""

import sys
from pathlib import Path


def parse_log_line(line: str) -> dict:
    """
    Парсить рядок логу та повертає словник з компонентами.

    Очікуваний формат: "YYYY-MM-DD HH:MM:SS LEVEL Message text"

    Args:
        line: Рядок з лог-файлу.

    Returns:
        Словник з ключами: date, time, level, message.
    """
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        return {"date": "", "time": "", "level": "", "message": line.strip()}
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": parts[3],
    }


def load_logs(file_path: str) -> list:
    """
    Завантажує лог-файл та повертає список розпарсених записів.

    Args:
        file_path: Шлях до файлу логів.

    Returns:
        Список словників з розпарсеними записами логу.

    Raises:
        FileNotFoundError: Якщо файл не знайдено.
        OSError: При помилках читання файлу.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Файл не знайдено: {file_path}")

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        logs = [parse_log_line(line) for line in f if line.strip()]
    # Пропускаємо невалідні рядки (без коректного рівня логування)
    return [log for log in logs if log.get("level") in ("INFO", "DEBUG", "ERROR", "WARNING")]


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Фільтрує записи логу за вказаним рівнем.

    Args:
        logs: Список записів логу.
        level: Рівень логування (info, error, debug, warning).

    Returns:
        Список записів відповідного рівня.
    """
    level_upper = level.upper()
    return list(filter(lambda log: log["level"].upper() == level_upper, logs))


def count_logs_by_level(logs: list) -> dict:
    """
    Підраховує кількість записів для кожного рівня логування.

    Args:
        logs: Список записів логу.

    Returns:
        Словник {рівень: кількість}. Порядок: INFO, DEBUG, ERROR, WARNING.
    """
    level_order = ("INFO", "DEBUG", "ERROR", "WARNING")
    counts = {level: 0 for level in level_order}
    for log in logs:
        level = log["level"].upper()
        if level in counts:
            counts[level] += 1
    return counts


def display_log_counts(counts: dict) -> None:
    """
    Виводить таблицю з кількістю записів за рівнями логування.

    Args:
        counts: Словник {рівень: кількість}.
    """
    header = "Рівень логування | Кількість"
    separator = "-----------------|----------"
    print(header)
    print(separator)
    for level in ("INFO", "DEBUG", "ERROR", "WARNING"):
        if level in counts:
            print(f"{level:<16} | {counts[level]}")


def display_log_details(logs: list, level: str) -> None:
    """
    Виводить деталі записів для вказаного рівня.

    Args:
        logs: Список відфільтрованих записів.
        level: Рівень логування.
    """
    print(f"\nДеталі логів для рівня '{level.upper()}':")
    for log in logs:
        print(f"{log['date']} {log['time']} - {log['message']}")


def main() -> int:
    """
    Головна функція: обробка аргументів, завантаження логів, вивід статистики.

    Returns:
        Код виходу (0 — успіх, 1 — помилка).
    """
    if len(sys.argv) < 2:
        print("Використання: python task3.py <шлях_до_лог_файлу> [рівень]")
        return 1

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError as e:
        print(f"Помилка: {e}")
        return 1
    except OSError as e:
        print(f"Помилка читання файлу: {e}")
        return 1

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_filter:
        filtered = filter_logs_by_level(logs, level_filter)
        display_log_details(filtered, level_filter)

    return 0


if __name__ == "__main__":
    sys.exit(main())

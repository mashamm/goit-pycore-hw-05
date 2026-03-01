"""
Тести для аналізатора логів (Завдання 3).
"""

import tempfile
import unittest
from pathlib import Path

from task3 import (
    count_logs_by_level,
    display_log_counts,
    filter_logs_by_level,
    load_logs,
    parse_log_line,
)


class TestParseLogLine(unittest.TestCase):
    """Тести для parse_log_line."""

    def test_standard_line(self):
        """Стандартний рядок логу."""
        line = "2024-01-22 08:30:01 INFO User logged in successfully."
        result = parse_log_line(line)
        self.assertEqual(result["date"], "2024-01-22")
        self.assertEqual(result["time"], "08:30:01")
        self.assertEqual(result["level"], "INFO")
        self.assertEqual(result["message"], "User logged in successfully.")

    def test_message_with_spaces(self):
        """Повідомлення з кількома пробілами."""
        line = "2024-01-22 09:00:45 ERROR Database connection failed."
        result = parse_log_line(line)
        self.assertEqual(result["message"], "Database connection failed.")


class TestLoadLogs(unittest.TestCase):
    """Тести для load_logs."""

    def test_load_valid_file(self):
        """Завантаження валідного лог-файлу."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".log", delete=False) as f:
            f.write("2024-01-22 08:30:01 INFO Test message.\n")
            f.write("2024-01-22 09:00:00 ERROR Another error.\n")
            path = f.name
        try:
            logs = load_logs(path)
            self.assertEqual(len(logs), 2)
            self.assertEqual(logs[0]["level"], "INFO")
            self.assertEqual(logs[1]["level"], "ERROR")
        finally:
            Path(path).unlink(missing_ok=True)

    def test_file_not_found(self):
        """Файл не знайдено."""
        with self.assertRaises(FileNotFoundError):
            load_logs("/nonexistent/path/log.log")

    def test_load_logfile(self):
        """Завантаження прикладу logfile.log з проекту."""
        log_path = Path(__file__).parent / "logfile.log"
        if not log_path.exists():
            self.skipTest("logfile.log не знайдено")
        logs = load_logs(str(log_path))
        self.assertEqual(len(logs), 10)
        counts = count_logs_by_level(logs)
        self.assertEqual(counts["INFO"], 4)
        self.assertEqual(counts["DEBUG"], 3)
        self.assertEqual(counts["ERROR"], 2)
        self.assertEqual(counts["WARNING"], 1)


class TestFilterLogsByLevel(unittest.TestCase):
    """Тести для filter_logs_by_level."""

    def setUp(self):
        """Тестові дані."""
        self.logs = [
            {"date": "2024-01-22", "time": "08:30:01", "level": "INFO", "message": "A"},
            {"date": "2024-01-22", "time": "09:00:00", "level": "ERROR", "message": "B"},
            {"date": "2024-01-22", "time": "10:00:00", "level": "INFO", "message": "C"},
        ]

    def test_filter_error(self):
        """Фільтр за рівнем ERROR."""
        result = filter_logs_by_level(self.logs, "error")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["level"], "ERROR")

    def test_filter_info(self):
        """Фільтр за рівнем INFO."""
        result = filter_logs_by_level(self.logs, "INFO")
        self.assertEqual(len(result), 2)

    def test_filter_case_insensitive(self):
        """Регістр не має значення."""
        result = filter_logs_by_level(self.logs, "ERROR")
        self.assertEqual(len(result), 1)
        result2 = filter_logs_by_level(self.logs, "error")
        self.assertEqual(result, result2)


class TestCountLogsByLevel(unittest.TestCase):
    """Тести для count_logs_by_level."""

    def test_counts(self):
        """Підрахунок за рівнями."""
        logs = [
            {"level": "INFO"},
            {"level": "INFO"},
            {"level": "ERROR"},
        ]
        result = count_logs_by_level(logs)
        self.assertEqual(result["INFO"], 2)
        self.assertEqual(result["ERROR"], 1)
        self.assertEqual(result["DEBUG"], 0)
        self.assertEqual(result["WARNING"], 0)


class TestDisplayLogCounts(unittest.TestCase):
    """Тести для display_log_counts (перевірка, що не падає)."""

    def test_display(self):
        """Вивід не викликає помилок."""
        counts = {"INFO": 4, "DEBUG": 3, "ERROR": 2, "WARNING": 1}
        try:
            display_log_counts(counts)
        except Exception as e:
            self.fail(f"display_log_counts викликав {e}")

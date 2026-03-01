"""
Тести для функцій generator_numbers та sum_profit (Завдання 2).
"""

import unittest

from task2 import generator_numbers, sum_profit


class TestGeneratorNumbers(unittest.TestCase):
    """Тести для generator_numbers."""

    def test_example_text(self):
        """Приклад з завдання: 1000.01, 27.45, 324.00."""
        text = (
            "Загальний дохід працівника складається з декількох частин: "
            "1000.01 як основний дохід, доповнений додатковими надходженнями "
            "27.45 і 324.00 доларів."
        )
        result = list(generator_numbers(text))
        self.assertEqual(result, [1000.01, 27.45, 324.00])

    def test_returns_generator(self):
        """Функція повертає генератор, а не список."""
        gen = generator_numbers("дохід 100 доларів")
        self.assertTrue(hasattr(gen, "__iter__"))
        self.assertTrue(hasattr(gen, "__next__"))

    def test_empty_string(self):
        """Порожній рядок — жодних чисел."""
        self.assertEqual(list(generator_numbers("")), [])

    def test_no_numbers(self):
        """Текст без чисел."""
        text = "Тут немає жодного числа."
        self.assertEqual(list(generator_numbers(text)), [])

    def test_single_number(self):
        """Одне число в тексті."""
        self.assertEqual(list(generator_numbers("Сума 42 гривень")), [42])

    def test_integer_numbers(self):
        """Цілі числа без дробової частини."""
        text = "Отримав 100 та 200"
        self.assertEqual(list(generator_numbers(text)), [100, 200])

    def test_decimal_numbers(self):
        """Дробові числа."""
        text = "Ціна 10.5 і 20.25"
        self.assertEqual(list(generator_numbers(text)), [10.5, 20.25])

    def test_number_at_start(self):
        """Число на початку рядка."""
        text = "1000 це початкова сума"
        self.assertEqual(list(generator_numbers(text)), [1000])

    def test_number_at_end(self):
        """Число в кінці рядка."""
        text = "Підсумок становить 999"
        self.assertEqual(list(generator_numbers(text)), [999])

    def test_numbers_not_separated_by_spaces(self):
        """Числа без пробілів не матчаться (наприклад, частина слова)."""
        text = "Версія2.0 оновлення"  # 2.0 не відокремлено пробілами зліва
        result = list(generator_numbers(text))
        self.assertEqual(result, [])


class TestSumProfit(unittest.TestCase):
    """Тести для sum_profit."""

    def test_example_from_task(self):
        """Приклад з завдання: сума 1351.46."""
        text = (
            "Загальний дохід працівника складається з декількох частин: "
            "1000.01 як основний дохід, доповнений додатковими надходженнями "
            "27.45 і 324.00 доларів."
        )
        total = sum_profit(text, generator_numbers)
        self.assertEqual(total, 1351.46)

    def test_empty_string(self):
        """Порожній рядок — сума 0."""
        self.assertEqual(sum_profit("", generator_numbers), 0)

    def test_no_numbers(self):
        """Текст без чисел — сума 0."""
        self.assertEqual(sum_profit("Немає доходів.", generator_numbers), 0)

    def test_single_number(self):
        """Одне число."""
        self.assertEqual(sum_profit("Дохід 500", generator_numbers), 500)

    def test_multiple_numbers(self):
        """Кілька чисел."""
        text = "10 20 30"
        self.assertEqual(sum_profit(text, generator_numbers), 60)

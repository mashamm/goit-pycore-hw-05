"""
Тести для функції caching_fibonacci (Завдання 1).
"""

import unittest

from task1 import caching_fibonacci


class TestCachingFibonacci(unittest.TestCase):
    """Тести для caching_fibonacci та внутрішньої функції fibonacci."""

    def setUp(self):
        """Створює екземпляр fibonacci перед кожним тестом."""
        self.fib = caching_fibonacci()

    def test_base_cases(self):
        """Базові випадки: F(0) = 0, F(1) = 1."""
        self.assertEqual(self.fib(0), 0)
        self.assertEqual(self.fib(1), 1)

    def test_small_values(self):
        """Малі значення послідовності Фібоначчі."""
        self.assertEqual(self.fib(2), 1)
        self.assertEqual(self.fib(3), 2)
        self.assertEqual(self.fib(4), 3)
        self.assertEqual(self.fib(5), 5)

    def test_example_values(self):
        """Значення з прикладу використання."""
        self.assertEqual(self.fib(10), 55)
        self.assertEqual(self.fib(15), 610)

    def test_negative_returns_zero(self):
        """Від'ємні n повертають 0."""
        self.assertEqual(self.fib(-1), 0)
        self.assertEqual(self.fib(-10), 0)

    def test_cache_returns_same_result(self):
        """Повторні виклики повертають значення з кешу."""
        result1 = self.fib(20)
        result2 = self.fib(20)
        self.assertEqual(result1, result2)
        self.assertEqual(result1, 6765)

    def test_cache_persists_between_calls(self):
        """Кеш зберігається між викликами (замикання)."""
        self.assertEqual(self.fib(10), 55)
        self.assertEqual(self.fib(11), 89)  # 55 + 34, використовує кешований fib(10)
        self.assertEqual(self.fib(12), 144)  # 89 + 55


if __name__ == "__main__":
    unittest.main()

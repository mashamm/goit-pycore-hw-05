"""
Завдання 2: Генератор для аналізу доходів у тексті.

Функції generator_numbers та sum_profit для ідентифікації та підсумовування
дійсних чисел (доходів) у тексті.
"""

import re
from typing import Callable, Generator, Iterable, Union


def generator_numbers(text: str) -> Generator[Union[int, float], None, None]:
    """
    Аналізує текст та повертає генератор дійсних чисел.

    Дійсні числа вважаються записаними без помилок і чітко відокремлені
    пробілами з обох боків.

    Args:
        text: Вхідний рядок для аналізу.

    Yields:
        Дійсні числа, знайдені в тексті (int або float).
    """
    # Числа, відокремлені пробілами з обох боків (або початком/кінцем рядка)
    pattern = r"(?:^|\s)(\d+\.?\d*|\d*\.\d+)(?=\s|$)"
    for match in re.finditer(pattern, text):
        try:
            num_str = match.group(1)
            yield float(num_str) if "." in num_str else int(num_str)
        except (ValueError, TypeError):
            continue  # пропускаємо невалідні рядки замість припинення


def sum_profit(text: str, func: Callable[[str], Iterable[Union[int, float]]]) -> float:
    """
    Підсумовує всі дійсні числа (доходи) у тексті за допомогою генератора.

    Args:
        text: Вхідний рядок для аналізу.
        func: Функція-генератор для витягування чисел (наприклад, generator_numbers).

    Returns:
        Загальна сума знайдених чисел.
    """
    return sum(func(text))

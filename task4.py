"""
Завдання 4: Консольний бот-помічник з обробкою помилок через декоратори.

Доробка бота з попереднього ДЗ: додано декоратор input_error для обробки
KeyError, ValueError, IndexError у функціях-обробниках команд.

Покращення за коментарем викладача:
- Порожні команди пропускаються (не припиняють роботу, не виводять помилку).
- Головний цикл використовує диспетчеризацію через словник замість if-else.
"""

from typing import Callable, Union

# Сентинель для виходу з циклу (замість перевірки команди через if-else)
_EXIT_SENTINEL = object()


def input_error(func: Callable) -> Callable:
    """
    Декоратор для обробки помилок введення користувача.

    Обробляє KeyError, ValueError, IndexError та повертає відповідне
    повідомлення замість завершення програми.

    Returns:
        Обгорнута функція, що повертає повідомлення про помилку при винятку.
    """

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter the argument for the command"

    return inner


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Розбирає введений рядок на команду та аргументи.

    Args:
        user_input: Рядок, введений користувачем.

    Returns:
        Кортеж (команда, список_аргументів).
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].lower()
    args = parts[1:] if len(parts) > 1 else []
    return cmd, args


@input_error
def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Додає новий контакт. Потрібні: ім'я та номер телефону."""
    if len(args) < 2:
        raise IndexError
    name, phone = args[0], args[1]
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Змінює номер існуючого контакту. Потрібні: ім'я та новий номер."""
    if len(args) < 2:
        raise IndexError
    name, phone = args[0], args[1]
    _ = contacts[name]  # KeyError якщо контакт не існує
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """Показує номер за ім'ям. Потрібен: ім'я."""
    name = args[0]
    return contacts[name]


def show_all(contacts: dict[str, str]) -> str:
    """Повертає всі контакти. Не потребує аргументів."""
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def _cmd_exit(*args, **kwargs) -> object:
    """Обробник виходу. Повертає сентинель для завершення циклу."""
    print("Good bye!")
    return _EXIT_SENTINEL


# Диспетчеризація команд через словник (замість ланцюжка if-else)
COMMAND_HANDLERS: dict[str, Callable[..., Union[str, object]]] = {
    "hello": lambda args, contacts: "How can I help you?",
    "add": add_contact,
    "change": change_contact,
    "phone": show_phone,
    "all": lambda args, contacts: show_all(contacts),
    "close": _cmd_exit,
    "exit": _cmd_exit,
}


def main() -> None:
    """Головний цикл бота. Використовує диспетчеризацію замість if-else."""
    contacts: dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        # Пропускаємо порожні команди (не припиняємо роботу програми)
        if not command:
            continue

        handler = COMMAND_HANDLERS.get(command)
        if handler is None:
            print("Invalid command.")
            continue

        result = handler(args, contacts)
        if result is _EXIT_SENTINEL:
            break
        print(result)

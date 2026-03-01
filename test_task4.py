"""
Тести для консольного бота з декоратором input_error (Завдання 4).
"""

import unittest

from task4 import (
    add_contact,
    change_contact,
    input_error,
    parse_input,
    show_all,
    show_phone,
)


class TestParseInput(unittest.TestCase):
    """Тести для parse_input."""

    def test_empty(self):
        self.assertEqual(parse_input(""), ("", []))
        self.assertEqual(parse_input("   "), ("", []))

    def test_command_only(self):
        self.assertEqual(parse_input("hello"), ("hello", []))
        self.assertEqual(parse_input("all"), ("all", []))

    def test_command_with_args(self):
        self.assertEqual(parse_input("add John 123"), ("add", ["John", "123"]))


class TestAddContact(unittest.TestCase):
    """Тести для add_contact з input_error."""

    def setUp(self):
        self.contacts = {}

    def test_success(self):
        result = add_contact(["John", "123"], self.contacts)
        self.assertEqual(result, "Contact added.")
        self.assertEqual(self.contacts["John"], "123")

    def test_no_args(self):
        result = add_contact([], self.contacts)
        self.assertEqual(result, "Enter the argument for the command")

    def test_one_arg(self):
        result = add_contact(["Bob"], self.contacts)
        self.assertEqual(result, "Enter the argument for the command")


class TestChangeContact(unittest.TestCase):
    """Тести для change_contact з input_error."""

    def setUp(self):
        self.contacts = {"John": "123"}

    def test_success(self):
        result = change_contact(["John", "456"], self.contacts)
        self.assertEqual(result, "Contact updated.")
        self.assertEqual(self.contacts["John"], "456")

    def test_contact_not_found(self):
        result = change_contact(["Unknown", "456"], self.contacts)
        self.assertEqual(result, "Contact not found.")

    def test_no_args(self):
        result = change_contact([], self.contacts)
        self.assertEqual(result, "Enter the argument for the command")


class TestShowPhone(unittest.TestCase):
    """Тести для show_phone з input_error."""

    def setUp(self):
        self.contacts = {"John": "123"}

    def test_success(self):
        result = show_phone(["John"], self.contacts)
        self.assertEqual(result, "123")

    def test_contact_not_found(self):
        result = show_phone(["Unknown"], self.contacts)
        self.assertEqual(result, "Contact not found.")

    def test_no_args(self):
        result = show_phone([], self.contacts)
        self.assertEqual(result, "Enter the argument for the command")


class TestShowAll(unittest.TestCase):
    """Тести для show_all."""

    def test_empty(self):
        self.assertEqual(show_all({}), "No contacts saved.")

    def test_with_contacts(self):
        contacts = {"John": "123", "Bob": "456"}
        result = show_all(contacts)
        self.assertIn("John: 123", result)
        self.assertIn("Bob: 456", result)


class TestInputErrorDecorator(unittest.TestCase):
    """Тести для декоратора input_error."""

    def test_value_error(self):
        """ValueError повертає 'Give me name and phone please.'"""

        @input_error
        def raises_value_error():
            raise ValueError

        self.assertEqual(raises_value_error(), "Give me name and phone please.")

    def test_key_error(self):
        """KeyError повертає 'Contact not found.'"""

        @input_error
        def raises_key_error():
            raise KeyError

        self.assertEqual(raises_key_error(), "Contact not found.")

    def test_index_error(self):
        """IndexError повертає 'Enter the argument for the command'."""

        @input_error
        def raises_index_error():
            raise IndexError

        self.assertEqual(raises_index_error(), "Enter the argument for the command")

    def test_success_no_exception(self):
        """При відсутності винятку повертається результат функції."""

        @input_error
        def returns_ok():
            return "OK"

        self.assertEqual(returns_ok(), "OK")

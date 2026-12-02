"""Unit tests for Task 3 — Random Password Generator."""

from __future__ import annotations

import os
import string
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Mohammed_Abdul_Baseer_Task3 import (  # noqa: E402
    build_selected_pools,
    generate_password,
    parse_yes_no,
    run_generator,
    validate_password_length,
)


class TestPasswordGeneration(unittest.TestCase):
    """Test password length, category inclusion, and character set constraints."""

    def test_exact_length_and_all_categories_included(self) -> None:
        for length in (4, 8, 12, 24):
            with self.subTest(length=length):
                pwd = generate_password(length, True, True, True, True)
                self.assertEqual(len(pwd), length)
                self.assertTrue(any(c in string.ascii_uppercase for c in pwd))
                self.assertTrue(any(c in string.ascii_lowercase for c in pwd))
                self.assertTrue(any(c in string.digits for c in pwd))
                self.assertTrue(any(c in string.punctuation for c in pwd))

    def test_subset_of_categories_only_uses_selected_chars(self) -> None:
        pwd = generate_password(16, True, False, True, False)
        self.assertEqual(len(pwd), 16)
        allowed = set(string.ascii_uppercase + string.digits)
        self.assertTrue(set(pwd).issubset(allowed))
        self.assertTrue(any(c in string.ascii_uppercase for c in pwd))
        self.assertTrue(any(c in string.digits for c in pwd))

    def test_single_category_selection(self) -> None:
        pwd = generate_password(10, False, False, False, True)
        self.assertEqual(len(pwd), 10)
        self.assertTrue(set(pwd).issubset(set(string.punctuation)))


class TestValidationAndErrorHandling(unittest.TestCase):
    """Test input validation for length, categories, and yes/no prompts."""

    def test_invalid_length_rejected(self) -> None:
        for raw in ("", "   ", "abc", "12.5", "0", "-5"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    validate_password_length(raw, min_length=1)

    def test_length_smaller_than_selected_categories_rejected(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            validate_password_length("3", min_length=4)
        self.assertIn("at least 4", str(ctx.exception))

        with self.assertRaises(ValueError):
            generate_password(2, True, True, True, False)

    def test_no_categories_selected_rejected(self) -> None:
        with self.assertRaises(ValueError):
            build_selected_pools(False, False, False, False)
        with self.assertRaises(ValueError):
            generate_password(8, False, False, False, False)

    def test_yes_no_validation(self) -> None:
        self.assertTrue(parse_yes_no("y"))
        self.assertTrue(parse_yes_no("YES"))
        self.assertFalse(parse_yes_no("n"))
        self.assertFalse(parse_yes_no("No"))
        with self.assertRaises(ValueError):
            parse_yes_no("maybe")


class TestInteractiveAndRepeatedGeneration(unittest.TestCase):
    """Test error recovery and repeated password generation in a session."""

    def test_repeated_generation_with_error_recovery(self) -> None:
        inputs = iter(
            [
                # First attempt: select all 'n' -> error, then select valid options
                "n", "n", "n", "n",
                "y", "y", "y", "y",
                "",        # empty length error
                "abc",     # non-integer error
                "2",       # too short for 4 categories error
                "12",      # valid length
                "maybe",   # invalid repeat choice error
                "y",       # repeat
                # Second generation: lowercase + numbers, length 8
                "n", "y", "y", "n",
                "8",
                "n",       # exit
            ]
        )
        outputs: list[str] = []
        exit_code = run_generator(
            input_fn=lambda _: next(inputs),
            output_fn=outputs.append,
        )
        self.assertEqual(exit_code, 0)
        joined = "\n".join(outputs)
        self.assertIn("You must select at least one character category", joined)
        self.assertIn("Password length cannot be empty", joined)
        self.assertIn("Length   : 12", joined)
        self.assertIn("Length   : 8", joined)
        self.assertIn("Thank you for using the Random Password Generator. Goodbye!", joined)


if __name__ == "__main__":
    unittest.main(verbosity=2)

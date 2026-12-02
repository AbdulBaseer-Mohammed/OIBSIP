"""Unit tests for Task 2 — BMI Calculator."""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Mohammed_Abdul_Baseer_Task2 import (  # noqa: E402
    calculate_bmi,
    classify_bmi,
    format_bmi_result,
    prompt_positive_float,
    prompt_repeat,
    run_calculator,
    validate_positive_float,
)


class TestBMICalculationAndExamples(unittest.TestCase):
    """Test core BMI formula and required example values (18, 22, 27, 32)."""

    def test_required_examples_classification_and_formula(self) -> None:
        examples = [
            (18.0, 1.0, 18.00, "Underweight"),
            (22.0, 1.0, 22.00, "Normal"),
            (27.0, 1.0, 27.00, "Overweight"),
            (32.0, 1.0, 32.00, "Obese"),
        ]
        for weight, height, expected_bmi, expected_category in examples:
            with self.subTest(expected_bmi=expected_bmi):
                bmi = calculate_bmi(weight, height)
                self.assertAlmostEqual(bmi, expected_bmi, places=2)
                self.assertEqual(classify_bmi(bmi), expected_category)
                formatted = format_bmi_result(weight, height, bmi, expected_category)
                self.assertIn(f"BMI      : {expected_bmi:.2f}", formatted)
                self.assertIn(f"Category : {expected_category}", formatted)

    def test_realistic_weight_height_examples(self) -> None:
        # 67.375 kg at 1.75 m -> 22.00 (Normal)
        bmi_normal = calculate_bmi(67.375, 1.75)
        self.assertAlmostEqual(bmi_normal, 22.0, places=2)
        self.assertEqual(classify_bmi(bmi_normal), "Normal")

        # 55.125 kg at 1.75 m -> 18.00 (Underweight)
        bmi_under = calculate_bmi(55.125, 1.75)
        self.assertAlmostEqual(bmi_under, 18.0, places=2)
        self.assertEqual(classify_bmi(bmi_under), "Underweight")

        # 82.6875 kg at 1.75 m -> 27.00 (Overweight)
        bmi_over = calculate_bmi(82.6875, 1.75)
        self.assertAlmostEqual(bmi_over, 27.0, places=2)
        self.assertEqual(classify_bmi(bmi_over), "Overweight")

        # 98.0 kg at 1.75 m -> 32.00 (Obese)
        bmi_obese = calculate_bmi(98.0, 1.75)
        self.assertAlmostEqual(bmi_obese, 32.0, places=2)
        self.assertEqual(classify_bmi(bmi_obese), "Obese")


class TestBMIBoundaries(unittest.TestCase):
    """Test required category boundary values."""

    def test_boundary_values(self) -> None:
        boundaries = [
            (18.49, "Underweight"),
            (18.5, "Normal"),
            (24.9, "Normal"),
            (25.0, "Overweight"),
            (29.9, "Overweight"),
            (30.0, "Obese"),
        ]
        for bmi_value, expected_category in boundaries:
            with self.subTest(bmi=bmi_value):
                self.assertEqual(classify_bmi(bmi_value), expected_category)


class TestInputValidation(unittest.TestCase):
    """Test validation of empty, non-numeric, negative, zero, and non-finite inputs."""

    def test_empty_and_whitespace_rejected(self) -> None:
        for raw in ("", "   ", "\t\n"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError) as ctx:
                    validate_positive_float(raw, "Weight")
                self.assertIn("cannot be empty", str(ctx.exception))

    def test_non_numeric_rejected(self) -> None:
        for raw in ("abc", "70kg", "1.75m", "--5", "12.3.4"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError) as ctx:
                    validate_positive_float(raw, "Weight")
                self.assertIn("not a valid number", str(ctx.exception))

    def test_negative_rejected(self) -> None:
        for raw in ("-1", "-65.5", "-0.01"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError) as ctx:
                    validate_positive_float(raw, "Height")
                self.assertIn("cannot be negative", str(ctx.exception))

    def test_zero_height_and_zero_weight_rejected(self) -> None:
        with self.assertRaises(ValueError) as ctx_h:
            validate_positive_float("0", "Height")
        self.assertIn("Height cannot be zero", str(ctx_h.exception))

        with self.assertRaises(ValueError) as ctx_w:
            validate_positive_float("0.0", "Weight")
        self.assertIn("greater than zero", str(ctx_w.exception))

    def test_non_finite_rejected(self) -> None:
        for raw in ("nan", "inf", "-inf", "Infinity"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    validate_positive_float(raw, "Weight")

    def test_calculate_and_classify_invalid_direct_calls(self) -> None:
        with self.assertRaises(ValueError):
            calculate_bmi(70.0, 0.0)
        with self.assertRaises(ValueError):
            calculate_bmi(-70.0, 1.75)
        with self.assertRaises(ValueError):
            calculate_bmi(float("nan"), 1.75)
        with self.assertRaises(ValueError):
            classify_bmi(0.0)
        with self.assertRaises(ValueError):
            classify_bmi(-5.0)


class TestInteractiveAndRepeatedCalculations(unittest.TestCase):
    """Test error recovery, repeat prompts, and repeated calculations."""

    def test_prompt_positive_float_recovers_from_invalid_inputs(self) -> None:
        inputs = iter(["", "abc", "-10", "0", "70.5"])
        outputs: list[str] = []
        result = prompt_positive_float(
            "Enter height: ",
            "Height",
            input_fn=lambda _: next(inputs),
            output_fn=outputs.append,
        )
        self.assertAlmostEqual(result, 70.5)
        self.assertEqual(len(outputs), 4)
        self.assertTrue(all(msg.startswith("Error:") for msg in outputs))

    def test_prompt_repeat_handles_invalid_then_yes_or_no(self) -> None:
        inputs = iter(["maybe", "Y"])
        outputs: list[str] = []
        self.assertTrue(
            prompt_repeat(
                input_fn=lambda _: next(inputs),
                output_fn=outputs.append,
            )
        )
        self.assertEqual(len(outputs), 1)
        self.assertIn("Please enter 'y' for yes or 'n' for no.", outputs[0])

    def test_repeated_calculations_in_session(self) -> None:
        # Run 4 consecutive calculations covering all categories plus invalid inputs
        inputs = iter(
            [
                "",          # invalid empty weight
                "55.125",    # valid weight -> BMI 18.00 (Underweight)
                "0",         # invalid zero height
                "1.75",      # valid height
                "y",         # repeat
                "67.375",    # BMI 22.00 (Normal)
                "1.75",
                "yes",       # repeat
                "82.6875",   # BMI 27.00 (Overweight)
                "1.75",
                "y",         # repeat
                "98",        # BMI 32.00 (Obese)
                "1.75",
                "n",         # exit
            ]
        )
        outputs: list[str] = []
        exit_code = run_calculator(
            input_fn=lambda _: next(inputs),
            output_fn=outputs.append,
        )
        self.assertEqual(exit_code, 0)
        joined = "\n".join(outputs)
        self.assertIn("BMI      : 18.00", joined)
        self.assertIn("Category : Underweight", joined)
        self.assertIn("BMI      : 22.00", joined)
        self.assertIn("Category : Normal", joined)
        self.assertIn("BMI      : 27.00", joined)
        self.assertIn("Category : Overweight", joined)
        self.assertIn("BMI      : 32.00", joined)
        self.assertIn("Category : Obese", joined)
        self.assertIn("Educational Disclaimer:", joined)
        self.assertIn("Thank you for using the BMI Calculator. Goodbye!", joined)


if __name__ == "__main__":
    unittest.main(verbosity=2)

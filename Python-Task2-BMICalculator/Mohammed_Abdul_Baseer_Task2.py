"""
Oasis Infobyte — Python Programming Internship
Task 2: BMI Calculator (Beginner)
Author: Mohammed Abdul Baseer
GitHub: https://github.com/AbdulBaseer-Mohammed
LinkedIn: https://www.linkedin.com/in/abdulbaseermohammed7/
"""

from __future__ import annotations

import math
import sys
from typing import Callable

EDUCATIONAL_DISCLAIMER = (
    "Educational Disclaimer: This BMI calculator is intended for educational "
    "purposes only and is not a substitute for professional medical advice, "
    "diagnosis, or treatment."
)

BMI_CATEGORIES_GUIDE = (
    "BMI Categories:\n"
    "  - Underweight : Below 18.5\n"
    "  - Normal      : 18.5 - 24.9\n"
    "  - Overweight  : 25.0 - 29.9\n"
    "  - Obese       : 30.0 or above"
)


def validate_positive_float(raw_value: str, field_name: str) -> float:
    """Parse and validate that raw_value is a finite, strictly positive float."""
    if not isinstance(raw_value, str):
        raise ValueError(f"{field_name} must be provided as text input.")

    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError(
            f"{field_name} cannot be empty. Please enter a positive number."
        )

    try:
        value = float(cleaned)
    except ValueError as exc:
        raise ValueError(
            f"Invalid {field_name.lower()}: '{cleaned}' is not a valid number."
        ) from exc

    if math.isnan(value) or math.isinf(value):
        raise ValueError(f"{field_name} must be a finite number.")

    if value < 0:
        raise ValueError(
            f"{field_name} cannot be negative. Please enter a value greater than 0."
        )

    if value == 0:
        if field_name.lower() == "height":
            raise ValueError(
                "Height cannot be zero (division by zero is undefined). "
                "Please enter a height greater than 0 metres."
            )
        raise ValueError(
            f"{field_name} must be greater than zero. Please enter a positive value."
        )

    return value


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Calculate Body Mass Index using BMI = weight / (height ** 2)."""
    if (
        math.isnan(weight_kg)
        or math.isinf(weight_kg)
        or math.isnan(height_m)
        or math.isinf(height_m)
    ):
        raise ValueError("Weight and height must be finite numbers.")
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
    if height_m <= 0:
        raise ValueError("Height must be greater than zero.")

    return weight_kg / (height_m ** 2)


def classify_bmi(bmi: float) -> str:
    """Classify BMI into Underweight, Normal, Overweight, or Obese."""
    if math.isnan(bmi) or math.isinf(bmi) or bmi <= 0:
        raise ValueError("BMI must be a finite positive number.")

    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Normal"
    if bmi < 30.0:
        return "Overweight"
    return "Obese"


def format_bmi_result(
    weight_kg: float, height_m: float, bmi: float, category: str
) -> str:
    """Format the calculated BMI and classification for display."""
    return (
        "\n--- BMI Result ---\n"
        f"Weight   : {weight_kg:.2f} kg\n"
        f"Height   : {height_m:.2f} m\n"
        f"BMI      : {bmi:.2f}\n"
        f"Category : {category}\n"
        "------------------"
    )


def display_header(output_fn: Callable[[str], None] = print) -> None:
    """Display the application banner, category table, and disclaimer."""
    output_fn("=" * 60)
    output_fn("  Oasis Infobyte | Python Programming - Task 2: BMI Calculator")
    output_fn("  Author: Mohammed Abdul Baseer")
    output_fn("=" * 60)
    output_fn("Formula: BMI = weight (kg) / (height (m) ** 2)")
    output_fn(BMI_CATEGORIES_GUIDE)
    output_fn("-" * 60)
    output_fn(EDUCATIONAL_DISCLAIMER)
    output_fn("=" * 60)


def prompt_positive_float(
    prompt_text: str,
    field_name: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> float:
    """Repeatedly prompt the user until a valid positive float is entered."""
    while True:
        raw_value = input_fn(prompt_text)
        try:
            return validate_positive_float(raw_value, field_name)
        except ValueError as err:
            output_fn(f"Error: {err}")


def prompt_repeat(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> bool:
    """Ask the user whether to perform another BMI calculation."""
    while True:
        choice = input_fn("\nDo you want to calculate another BMI? (y/n): ").strip().lower()
        if choice in {"y", "yes"}:
            return True
        if choice in {"n", "no"}:
            return False
        output_fn("Error: Please enter 'y' for yes or 'n' for no.")


def run_calculator(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Run the interactive BMI calculator loop."""
    display_header(output_fn=output_fn)

    while True:
        output_fn("")
        weight_kg = prompt_positive_float(
            "Enter your weight in kilograms (kg): ",
            "Weight",
            input_fn=input_fn,
            output_fn=output_fn,
        )
        height_m = prompt_positive_float(
            "Enter your height in metres (m): ",
            "Height",
            input_fn=input_fn,
            output_fn=output_fn,
        )

        bmi = calculate_bmi(weight_kg, height_m)
        category = classify_bmi(bmi)
        output_fn(format_bmi_result(weight_kg, height_m, bmi, category))

        if not prompt_repeat(input_fn=input_fn, output_fn=output_fn):
            output_fn("\nThank you for using the BMI Calculator. Goodbye!")
            return 0


def main() -> int:
    """Entry point with graceful interrupt and EOF handling."""
    try:
        return run_calculator()
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended by user. Goodbye!")
        return 0


if __name__ == "__main__":
    sys.exit(main())

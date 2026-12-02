"""
Oasis Infobyte — Python Programming Internship
Task 3: Random Password Generator (Beginner)
Author: Mohammed Abdul Baseer
GitHub: https://github.com/AbdulBaseer-Mohammed
LinkedIn: https://www.linkedin.com/in/abdulbaseermohammed7/

Note on Randomness Security:
Python's standard `random` module uses the Mersenne Twister PRNG, which is
deterministic and NOT cryptographically secure. This implementation uses the
standard-library `secrets` module (CSPRNG) to generate unpredictable passwords,
and never saves, logs, or transmits generated passwords.
"""

from __future__ import annotations

import secrets
import string
import sys
from typing import Callable

CHARACTER_SETS: dict[str, str] = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "special": string.punctuation,
}

SECURITY_NOTE = (
    "Security Note: Passwords are generated in memory using Python's `secrets` "
    "module (CSPRNG) and are never saved, logged, or transmitted."
)


def parse_yes_no(raw_value: str) -> bool:
    """Parse a yes/no response into a boolean."""
    if not isinstance(raw_value, str):
        raise ValueError("Input must be text.")
    cleaned = raw_value.strip().lower()
    if cleaned in {"y", "yes"}:
        return True
    if cleaned in {"n", "no"}:
        return False
    raise ValueError("Please enter 'y' for yes or 'n' for no.")


def validate_password_length(raw_value: str, min_length: int = 1) -> int:
    """Validate that raw_value is an integer >= min_length."""
    if not isinstance(raw_value, str):
        raise ValueError("Password length must be provided as text input.")

    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError(
            "Password length cannot be empty. Please enter a positive whole number."
        )

    try:
        length = int(cleaned)
    except ValueError as exc:
        raise ValueError(
            f"Invalid length: '{cleaned}' is not a valid whole number."
        ) from exc

    if length <= 0:
        raise ValueError(
            "Password length must be greater than zero."
        )

    if length < min_length:
        raise ValueError(
            f"Password length must be at least {min_length} to include one character "
            f"from each of the {min_length} selected categories."
        )

    return length


def build_selected_pools(
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_numbers: bool = True,
    use_special: bool = True,
) -> list[str]:
    """Return the list of enabled character pools, raising ValueError if none selected."""
    flags = {
        "uppercase": use_uppercase,
        "lowercase": use_lowercase,
        "numbers": use_numbers,
        "special": use_special,
    }
    pools = [CHARACTER_SETS[name] for name, enabled in flags.items() if enabled]
    if not pools:
        raise ValueError(
            "At least one character category (uppercase, lowercase, numbers, or special) "
            "must be selected."
        )
    return pools


def generate_password(
    length: int,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_numbers: bool = True,
    use_special: bool = True,
) -> str:
    """Generate a random password of exact `length` containing every selected category."""
    if not isinstance(length, int) or isinstance(length, bool) or length <= 0:
        raise ValueError("Password length must be a positive integer.")

    pools = build_selected_pools(
        use_uppercase=use_uppercase,
        use_lowercase=use_lowercase,
        use_numbers=use_numbers,
        use_special=use_special,
    )

    if length < len(pools):
        raise ValueError(
            f"Password length ({length}) cannot be less than the number of "
            f"selected categories ({len(pools)})."
        )

    # Guarantee at least one character from each selected category.
    chars = [secrets.choice(pool) for pool in pools]
    combined_pool = "".join(pools)

    for _ in range(length - len(pools)):
        chars.append(secrets.choice(combined_pool))

    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def display_header(output_fn: Callable[[str], None] = print) -> None:
    """Display the application banner and security note."""
    output_fn("=" * 64)
    output_fn("  Oasis Infobyte | Python Programming - Task 3: Password Generator")
    output_fn("  Author: Mohammed Abdul Baseer")
    output_fn("=" * 64)
    output_fn(SECURITY_NOTE)
    output_fn("=" * 64)


def prompt_yes_no(
    prompt_text: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> bool:
    """Repeatedly prompt for a yes/no response until valid."""
    while True:
        raw_value = input_fn(prompt_text)
        try:
            return parse_yes_no(raw_value)
        except ValueError as err:
            output_fn(f"Error: {err}")


def prompt_character_options(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> tuple[bool, bool, bool, bool]:
    """Prompt the user to select character categories, ensuring at least one is chosen."""
    while True:
        use_upper = prompt_yes_no(
            "Include uppercase letters (A-Z)? (y/n): ",
            input_fn=input_fn,
            output_fn=output_fn,
        )
        use_lower = prompt_yes_no(
            "Include lowercase letters (a-z)? (y/n): ",
            input_fn=input_fn,
            output_fn=output_fn,
        )
        use_nums = prompt_yes_no(
            "Include numbers (0-9)? (y/n): ",
            input_fn=input_fn,
            output_fn=output_fn,
        )
        use_spec = prompt_yes_no(
            "Include special characters (!@#$...)? (y/n): ",
            input_fn=input_fn,
            output_fn=output_fn,
        )

        if any((use_upper, use_lower, use_nums, use_spec)):
            return use_upper, use_lower, use_nums, use_spec

        output_fn(
            "Error: You must select at least one character category. Please try again.\n"
        )


def prompt_length(
    min_length: int,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Repeatedly prompt for a valid password length >= min_length."""
    while True:
        raw_value = input_fn(f"Enter desired password length (minimum {min_length}): ")
        try:
            return validate_password_length(raw_value, min_length=min_length)
        except ValueError as err:
            output_fn(f"Error: {err}")


def format_password_result(
    password: str,
    use_uppercase: bool,
    use_lowercase: bool,
    use_numbers: bool,
    use_special: bool,
) -> str:
    """Format the generated password and selected options for display."""
    enabled = [
        label
        for label, flag in (
            ("Uppercase", use_uppercase),
            ("Lowercase", use_lowercase),
            ("Numbers", use_numbers),
            ("Special", use_special),
        )
        if flag
    ]
    return (
        "\n--- Generated Password ---\n"
        f"Password : {password}\n"
        f"Length   : {len(password)}\n"
        f"Includes : {', '.join(enabled)}\n"
        "--------------------------"
    )


def run_generator(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Run the interactive random password generator loop."""
    display_header(output_fn=output_fn)

    while True:
        output_fn("")
        use_upper, use_lower, use_nums, use_spec = prompt_character_options(
            input_fn=input_fn,
            output_fn=output_fn,
        )
        selected_count = sum((use_upper, use_lower, use_nums, use_spec))
        length = prompt_length(
            min_length=selected_count,
            input_fn=input_fn,
            output_fn=output_fn,
        )

        password = generate_password(
            length=length,
            use_uppercase=use_upper,
            use_lowercase=use_lower,
            use_numbers=use_nums,
            use_special=use_spec,
        )
        output_fn(
            format_password_result(
                password,
                use_uppercase=use_upper,
                use_lowercase=use_lower,
                use_numbers=use_nums,
                use_special=use_spec,
            )
        )

        if not prompt_yes_no(
            "\nGenerate another password? (y/n): ",
            input_fn=input_fn,
            output_fn=output_fn,
        ):
            output_fn("\nThank you for using the Random Password Generator. Goodbye!")
            return 0


def main() -> int:
    """Entry point with graceful interrupt and EOF handling."""
    try:
        return run_generator()
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended by user. Goodbye!")
        return 0


if __name__ == "__main__":
    sys.exit(main())

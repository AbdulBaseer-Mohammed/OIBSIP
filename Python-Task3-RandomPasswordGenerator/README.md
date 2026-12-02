# Random Password Generator — Oasis Infobyte Python Programming Task 3

**Internship & Organization:** Oasis Infobyte — Python Programming Internship (Beginner Tier)  
**Project Status:** Completed  
**LinkedIn Post:** Published (`[PLACEHOLDER — Add exact Task 3 LinkedIn post URL here]`)  
**Author:** Mohammed Abdul Baseer  
**GitHub Profile:** [https://github.com/AbdulBaseer-Mohammed](https://github.com/AbdulBaseer-Mohammed)  
**GitHub Repository:** [https://github.com/AbdulBaseer-Mohammed/OIBSIP](https://github.com/AbdulBaseer-Mohammed/OIBSIP)  
**LinkedIn Profile:** [https://www.linkedin.com/in/abdulbaseermohammed7/](https://www.linkedin.com/in/abdulbaseermohammed7/)

---

## Project Objective

Build a secure, modular, command-line **Random Password Generator** in Python using only the standard library, allowing users to configure password length and character categories while guaranteeing input validation, category inclusion, and zero password persistence.

---

## Problem Statement

Many weak or beginner password generators rely on Python's predictable `random` module, fail to validate invalid length or category selections, or omit selected character types from the final output. Users need a reliable CLI tool that generates strong, customizable passwords without storing or logging sensitive output.

---

## Proposed Solution

Implement a modular Python CLI application (`Mohammed_Abdul_Baseer_Task3.py`) powered by Python's cryptographically secure `secrets` module (`secrets.choice` and `secrets.SystemRandom().shuffle`). The program:
1. Prompts for four independent character categories (uppercase, lowercase, numbers, special characters) and ensures at least one is enabled.
2. Validates that the requested length is a positive integer greater than or equal to the number of selected categories.
3. Guarantees at least one character from every selected category is included before filling and shuffling the remaining positions.
4. Supports repeated generation in memory without saving, logging, or transmitting passwords.

---

## Features

- User-selectable password length with strict validation (rejects empty, non-integer, zero, negative, and insufficient lengths)
- Independent toggles for uppercase (`A-Z`), lowercase (`a-z`), numbers (`0-9`), and special characters (`string.punctuation`)
- Guaranteed representation of every selected character category
- Cryptographically secure randomness via `secrets` (instead of predictable `random` PRNG)
- Graceful handling of invalid inputs and interrupts (`KeyboardInterrupt`, `EOFError`)
- Repeated password generation in a single session
- Zero persistence: passwords are never written to disk, logged, or transmitted

---

## Technologies Used

- **Language:** Python 3 (verified on Python 3.12.10)
- **Standard Library Modules:** `secrets`, `string`, `sys`, `typing`, `unittest`
- **Third-Party Packages:** None (standard library only)

---

## Python Installation Requirements

- **Python 3.10+** (verified on Python 3.12.10)
- No external libraries required (see [`requirements.txt`](./requirements.txt))

---

## Installation Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/AbdulBaseer-Mohammed/OIBSIP.git
   cd OIBSIP/Python-Task3-RandomPasswordGenerator
   ```
2. Verify Python is installed:
   ```bash
   python --version
   ```
3. *(Optional)* Review [`requirements.txt`](./requirements.txt) — no `pip install` step is needed.

---

## How to Run the Application

```bash
python Mohammed_Abdul_Baseer_Task3.py
```

---

## Example Usage (Safe Sample Output)

```text
================================================================
  Oasis Infobyte | Python Programming - Task 3: Password Generator
  Author: Mohammed Abdul Baseer
================================================================
Security Note: Passwords are generated in memory using Python's `secrets` module (CSPRNG) and are never saved, logged, or transmitted.
================================================================

Include uppercase letters (A-Z)? (y/n): y
Include lowercase letters (a-z)? (y/n): y
Include numbers (0-9)? (y/n): y
Include special characters (!@#$...)? (y/n): y
Enter desired password length (minimum 4): 16

--- Generated Password ---
Password : [REDACTED — 16-character password displayed in memory]
Length   : 16
Includes : Uppercase, Lowercase, Numbers, Special
--------------------------

Generate another password? (y/n): n

Thank you for using the Random Password Generator. Goodbye!
```

---

## Project Folder Structure

```text
Python-Task3-RandomPasswordGenerator/
├── .gitignore
├── DEMO_SCRIPT.md
├── LINKEDIN_POST.md
├── Mohammed_Abdul_Baseer_Task3.py
├── README.md
├── SUBMISSION_CHECKLIST.md
├── TASK_CHECKLIST.md
├── TESTING_REPORT.md
├── requirements.txt
├── screenshots/
│   ├── 01_startup.png
│   ├── 02_all_categories.png
│   ├── 03_custom_categories_repeat.png
│   └── 04_invalid_input_handling.png
└── tests/
    └── test_password_generator.py
```

---

## Testing Details

Run the `unittest` suite from `Python-Task3-RandomPasswordGenerator`:
```bash
python -m unittest discover -s tests -v
```

- **Test File:** [`tests/test_password_generator.py`](./tests/test_password_generator.py)
- **Test Report:** [`TESTING_REPORT.md`](./TESTING_REPORT.md)
- **Observed Result:** `Ran 8 tests in 0.001s — OK` (covers exact lengths, all/subset/single category inclusion, invalid length/category/yes-no validation, error recovery, and repeated generation).

---

## Screenshots

| Startup & Security Note | All Categories (Length 16) |
| :---: | :---: |
| ![Startup](./screenshots/01_startup.png) | ![All Categories](./screenshots/02_all_categories.png) |

| Custom Categories & Repeat | Invalid Input & Recovery |
| :---: | :---: |
| ![Custom Categories](./screenshots/03_custom_categories_repeat.png) | ![Invalid Input](./screenshots/04_invalid_input_handling.png) |

---

## Demo Video

- **Task 3 Demo Video:** [https://drive.google.com/file/d/1N13mWInaSQx-P4aq-vBqY_dT72fC9yUu/view?usp=sharing](https://drive.google.com/file/d/1N13mWInaSQx-P4aq-vBqY_dT72fC9yUu/view?usp=sharing)
- *(Note: Ensure Google Drive sharing is set to **Anyone with the link – Viewer**.)*

---

## Security Note & Limitations

- **`random` vs `secrets`:** Python's `random` module uses the Mersenne Twister PRNG, which is deterministic and not cryptographically secure. This project uses `secrets` (CSPRNG) instead.
- **CLI Only:** Designed for terminal usage without a GUI or clipboard integration.
- **No Storage:** Passwords are never saved, logged, or transmitted.

---

## Conclusion

This project fulfills Oasis Infobyte Python Programming Task 3 with a clean, modular, standard-library-only Random Password Generator backed by `secrets`, comprehensive input validation, genuine screenshots, and passing `unittest` coverage.

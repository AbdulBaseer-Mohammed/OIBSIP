# Oasis Infobyte — Python Programming Task 3: Random Password Generator (Beginner)

**Author:** Mohammed Abdul Baseer  
**Track:** Python Programming Internship (Beginner Tier)  
**Organization:** Oasis Infobyte  
**GitHub:** [https://github.com/AbdulBaseer-Mohammed](https://github.com/AbdulBaseer-Mohammed)  
**LinkedIn:** [https://www.linkedin.com/in/abdulbaseermohammed7/](https://www.linkedin.com/in/abdulbaseermohammed7/)  
**Repository:** [https://github.com/AbdulBaseer-Mohammed/OIBSIP](https://github.com/AbdulBaseer-Mohammed/OIBSIP)

---

## Project Objective

Build a secure, modular, command-line **Random Password Generator** in Python using only the standard library. The application lets users customize password length and character categories (uppercase letters, lowercase letters, numbers, and special characters), guarantees inclusion of every selected category, validates all inputs with helpful error messages, supports repeated password generation, and never saves, logs, or transmits generated passwords.

---

## Features

- **Customizable Length:** Accepts any positive whole-number length `>=` the number of selected character categories.
- **Character Category Selection:** Independent toggles for:
  - Uppercase letters (`A-Z`)
  - Lowercase letters (`a-z`)
  - Numbers (`0-9`)
  - Special characters (`string.punctuation`)
- **Guaranteed Category Inclusion:** Ensures at least one character from every selected category appears in the generated password, then shuffles the characters.
- **Input Validation & Error Handling:** Rejects empty input, non-integers, zero/negative lengths, lengths smaller than the selected category count, invalid yes/no responses, and selecting zero categories.
- **Repeated Generation:** Allows generating multiple passwords in one session with clean exit.
- **Zero Persistence:** Passwords exist only in memory and are never written to disk, logged, or transmitted.

---

## Technologies Used

- **Language:** Python 3 (verified on Python 3.12.10)
- **Standard Library Modules:** `secrets`, `string`, `sys`, `typing`, `unittest`
- **Third-Party Dependencies:** None (standard library only)

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/AbdulBaseer-Mohammed/OIBSIP.git
   cd OIBSIP/Python-Task3-RandomPasswordGenerator
   ```
2. Verify Python 3 is installed:
   ```bash
   python --version
   ```
3. No external packages need to be installed (see [`requirements.txt`](./requirements.txt)).

---

## Execution

Run the interactive Random Password Generator:
```bash
python Mohammed_Abdul_Baseer_Task3.py
```

---

## Testing

Run the `unittest` suite from the `Python-Task3-RandomPasswordGenerator` directory:
```bash
python -m unittest discover -s tests -v
```

The test suite ([`tests/test_password_generator.py`](./tests/test_password_generator.py)) verifies:
- Exact output length across multiple requested lengths (`4`, `8`, `12`, `24`)
- Guaranteed inclusion of every selected category
- Subsets of categories (e.g., uppercase + numbers only, special characters only)
- Invalid length, zero-category, and yes/no validation
- Interactive error recovery and repeated generation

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

- **Task 3 Demo Video:** `[PLACEHOLDER — Add new Task 3 Random Password Generator demo video link here after recording]`

---

## Security Note & Limitations

- **Why `secrets` instead of `random`:** Python's standard `random` module uses the Mersenne Twister pseudo-random number generator (PRNG), which is deterministic and predictable if an attacker observes enough outputs — making `random` unsuitable for passwords or security tokens. This project uses Python's `secrets` module (`secrets.choice` and `secrets.SystemRandom().shuffle`), which draws from the operating system's cryptographically secure random number generator (CSPRNG).
- **CLI Only:** Runs in the terminal without a graphical user interface or clipboard integration.
- **No Password Storage:** By design, passwords are not saved, logged, or transmitted; users must copy the displayed password directly.

---

## Conclusion

This project delivers a clean, modular, standard-library-only Random Password Generator that balances ease of use with strong cryptographic randomness (`secrets`), strict input validation, guaranteed character-category coverage, and automated `unittest` verification.

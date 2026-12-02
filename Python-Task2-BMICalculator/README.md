# Oasis Infobyte — Python Programming Task 2: BMI Calculator (Beginner)

**Author:** Mohammed Abdul Baseer  
**Track:** Python Programming Internship (Beginner Tier)  
**Project Status:** Completed  
**LinkedIn Post:** Published (`[PLACEHOLDER — Add exact Task 2 LinkedIn post URL here]`)  
**Organization:** Oasis Infobyte  
**GitHub:** [https://github.com/AbdulBaseer-Mohammed](https://github.com/AbdulBaseer-Mohammed)  
**LinkedIn:** [https://www.linkedin.com/in/abdulbaseermohammed7/](https://www.linkedin.com/in/abdulbaseermohammed7/)  
**Repository:** [https://github.com/AbdulBaseer-Mohammed/OIBSIP](https://github.com/AbdulBaseer-Mohammed/OIBSIP)

---

## Project Objective

Build a modular, user-friendly command-line **BMI (Body Mass Index) Calculator** in Python using only the standard library. The application prompts the user for weight in kilograms (`kg`) and height in metres (`m`), validates all inputs against empty, non-numeric, negative, zero, and non-finite values, computes the BMI rounded to two decimal places, classifies the result into standard health categories, and supports repeated calculations in a single session.

---

## BMI Formula

$$\text{BMI} = \frac{\text{weight (kg)}}{\text{height (m)}^2}$$

In Python:
```python
bmi = weight_kg / (height_m ** 2)
```

---

## BMI Categories

| BMI Range | Category |
| :--- | :--- |
| Below 18.5 | **Underweight** |
| 18.5 – 24.9 | **Normal** |
| 25.0 – 29.9 | **Overweight** |
| 30.0 or above | **Obese** |

---

## Technologies Used

- **Language:** Python 3 (verified on Python 3.12.10)
- **Standard Library Modules:** `math`, `sys`, `typing`, `unittest`
- **Third-Party Dependencies:** None (standard library only)

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/AbdulBaseer-Mohammed/OIBSIP.git
   cd OIBSIP/Python-Task2-BMICalculator
   ```
2. Verify Python 3 is installed:
   ```bash
   python --version
   ```
3. No external packages need to be installed (see [`requirements.txt`](./requirements.txt)).

---

## Execution

Run the interactive BMI Calculator:
```bash
python Mohammed_Abdul_Baseer_Task2.py
```

---

## Usage Examples

| Weight (kg) | Height (m) | Calculated BMI | Category |
| :--- | :--- | :--- | :--- |
| `55.125` | `1.75` | `18.00` | Underweight |
| `67.375` | `1.75` | `22.00` | Normal |
| `82.6875` | `1.75` | `27.00` | Overweight |
| `98` | `1.75` | `32.00` | Obese |

---

## Running Unit Tests

Run the `unittest` suite from the `Python-Task2-BMICalculator` directory:
```bash
python -m unittest discover -s tests -v
```

The test suite ([`tests/test_bmi.py`](./tests/test_bmi.py)) covers:
- Example BMI values: `18`, `22`, `27`, `32`
- Category boundary values: `18.49`, `18.5`, `24.9`, `25`, `29.9`, `30`
- Invalid inputs: empty, whitespace, non-numeric, negative, zero height/weight, and non-finite (`nan`, `inf`)
- Helpful error recovery and repeated calculations in an interactive session

---

## Screenshots

| Startup & Disclaimer | Underweight (BMI 18.00) |
| :---: | :---: |
| ![Startup](./screenshots/01_startup.png) | ![Underweight](./screenshots/02_underweight.png) |

| Normal (BMI 22.00) | Overweight (BMI 27.00) |
| :---: | :---: |
| ![Normal](./screenshots/03_normal.png) | ![Overweight](./screenshots/04_overweight.png) |

| Obese (BMI 32.00) | Invalid Input & Recovery |
| :---: | :---: |
| ![Obese](./screenshots/05_obese.png) | ![Invalid Input](./screenshots/06_invalid_input.png) |

---

## Demo Video

- **Task 2 Demo Video:** [Watch Task 2 BMI Calculator Demo](https://drive.google.com/file/d/15s1PuYGI1CAT6z9wW9NXIKpD05bJWG8a/view?usp=sharing)

---

## Limitations

- Uses a command-line interface (CLI) rather than a graphical UI.
- Accepts metric units only (kilograms and metres).
- Standard BMI does not account for muscle mass, bone density, age, sex, or body fat distribution.

---

## Conclusion

This project successfully implements a clean, modular, standard-library-only BMI Calculator in Python with robust input validation, accurate two-decimal BMI computation, standard category classification, repeated calculation support, genuine screenshots, and automated `unittest` coverage.

---

## Educational Disclaimer

> **Educational Disclaimer:** This BMI calculator is intended for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment.

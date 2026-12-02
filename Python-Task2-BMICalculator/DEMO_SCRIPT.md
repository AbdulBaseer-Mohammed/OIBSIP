# Demo Video Script — Task 2: BMI Calculator

**Demo Video Link:** https://drive.google.com/file/d/15s1PuYGI1CAT6z9wW9NXIKpD05bJWG8a/view?usp=sharing  
*(Reminder: Ensure Google Drive sharing is set to **Anyone with the link – Viewer**.)*

## Title Card (First 2 Seconds: 0:00 – 0:02)

Display a clean full-screen title card for the first **2 seconds**:

> **Mohammed Abdul Baseer**  
> **Oasis Infobyte**  
> **Python Programming**  
> **Task 2 – BMI Calculator**

---

## Walkthrough Script

### 1. Introduction (0:02 – 0:15)
- **Visual:** Show `Python-Task2-BMICalculator/Mohammed_Abdul_Baseer_Task2.py` in the editor.
- **Narration:**
  > "Hello everyone, I am Mohammed Abdul Baseer, a Python Programming intern at Oasis Infobyte. In this video, I will demonstrate Task 2: the Beginner BMI Calculator built using modular Python functions and the standard library only."

### 2. Code Overview (0:15 – 0:35)
- **Visual:** Briefly scroll through `validate_positive_float`, `calculate_bmi`, `classify_bmi`, and `run_calculator`.
- **Narration:**
  > "The program separates input validation, BMI calculation using weight divided by height squared, category classification, and repeated calculation handling into clean, single-purpose functions, along with an educational disclaimer."

### 3. Live Execution — Startup & Valid Categories (0:35 – 1:15)
- **Visual:** Run `python Mohammed_Abdul_Baseer_Task2.py` in the terminal.
  1. Show the startup banner, category table, and educational disclaimer.
  2. Enter `55.125` kg and `1.75` m -> shows `BMI : 18.00` (`Underweight`).
  3. Enter `y` to repeat; enter `67.375` kg and `1.75` m -> shows `BMI : 22.00` (`Normal`).
  4. Enter `y` to repeat; enter `82.6875` kg and `1.75` m -> shows `BMI : 27.00` (`Overweight`).
  5. Enter `y` to repeat; enter `98` kg and `1.75` m -> shows `BMI : 32.00` (`Obese`).

### 4. Invalid Input Handling (1:15 – 1:35)
- **Visual:** Enter `y` to repeat, then test:
  - Empty input (`Enter`) -> shows empty input error.
  - Non-numeric (`abc`) -> shows invalid number error.
  - Negative weight (`-65`) -> shows negative value error.
  - Zero height (`0`) -> shows zero-height division error.
  - Recover with valid values and enter `n` to exit cleanly.

### 5. Unit Tests & Closing (1:35 – 1:55)
- **Visual:** Run `python -m unittest discover -s tests -v` showing all 12 tests passing.
- **Narration:**
  > "All 12 unit tests covering examples, boundary values, invalid inputs, and repeated calculations pass. Thank you to Oasis Infobyte for this learning opportunity. The full code is available in my OIBSIP GitHub repository."

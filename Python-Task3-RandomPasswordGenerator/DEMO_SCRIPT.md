# Demo Video Script — Task 3: Random Password Generator

**Demo Video Link:** `[PLACEHOLDER — Add your new Task 3 demo video link here after recording]`  
*(Reminder: Set Google Drive sharing to **Anyone with the link – Viewer** and do not reuse Task 1 or Task 2 demo links.)*

---

## Title Card (First 2 Seconds: 0:00 – 0:02)

Display a clean full-screen title card for the first **2 seconds**:

> **Mohammed Abdul Baseer**  
> **Oasis Infobyte**  
> **Python Programming**  
> **Task 3 – Random Password Generator**

---

## Walkthrough Script

### 1. Introduction (0:02 – 0:15)
- **Visual:** Show `Python-Task3-RandomPasswordGenerator/Mohammed_Abdul_Baseer_Task3.py` in VS Code.
- **Narration:**
  > "Hello everyone, I am Mohammed Abdul Baseer, a Python Programming intern at Oasis Infobyte. In this video, I will demonstrate Task 3: the Random Password Generator built with modular Python functions and the standard library `secrets` module."

### 2. Code & Security Overview (0:15 – 0:35)
- **Visual:** Highlight `generate_password`, `validate_password_length`, and `build_selected_pools`.
- **Narration:**
  > "Instead of Python's `random` module, which uses a predictable Mersenne Twister PRNG, this generator uses `secrets` for cryptographically secure randomness, guarantees at least one character from each selected category, and never saves, logs, or transmits passwords."

### 3. Live Execution — Full & Custom Categories (0:35 – 1:10)
- **Visual:** Run `python Mohammed_Abdul_Baseer_Task3.py` in the terminal.
  1. Select `y` for uppercase, lowercase, numbers, and special characters; enter length `16`. Show the 16-character result.
  2. Enter `y` to generate another password; select uppercase + numbers only (`y`, `n`, `y`, `n`), length `10`. Show the 10-character result.

### 4. Invalid Input Handling & Recovery (1:10 – 1:35)
- **Visual:** Enter `y` to repeat, then demonstrate:
  - Invalid yes/no (`maybe`) -> helpful error.
  - Selecting `n` for all four categories -> error requiring at least one category.
  - Empty length, non-numeric (`abc`), and length smaller than selected categories (`2` when 4 are selected) -> helpful errors.
  - Recover with length `12`, then enter `n` to exit cleanly.

### 5. Unit Tests & Closing (1:35 – 1:55)
- **Visual:** Run `python -m unittest discover -s tests -v` showing all 8 tests passing.
- **Narration:**
  > "All 8 unit tests covering password length, category inclusion, validation, and repeated generation pass. Thank you to Oasis Infobyte for this opportunity. The code is available in my OIBSIP GitHub repository."

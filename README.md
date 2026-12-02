# Oasis Infobyte – Python Programming Internship

**Intern:** Mohammed Abdul Baseer  
**Organization:** Oasis Infobyte  
**Internship Track:** Python Programming (Beginner Tier)  
**GitHub Profile:** [https://github.com/AbdulBaseer-Mohammed](https://github.com/AbdulBaseer-Mohammed)  
**GitHub Repository:** [https://github.com/AbdulBaseer-Mohammed/OIBSIP](https://github.com/AbdulBaseer-Mohammed/OIBSIP)  
**LinkedIn Profile:** [https://www.linkedin.com/in/abdulbaseermohammed7/](https://www.linkedin.com/in/abdulbaseermohammed7/)

---

## Introduction

Welcome to my **Oasis Infobyte Python Programming Internship (`OIBSIP`)** repository. This repository contains all three completed Beginner-tier Python projects, including modular source code, automated test suites, genuine execution screenshots, and complete project documentation.

---

## Internship Objectives

- Apply Python programming fundamentals to build practical, modular, real-world CLI applications.
- Practice defensive input validation, error handling, and clean code organization.
- Write automated unit and integration tests using `pytest` and `unittest`.
- Maintain clear technical documentation, demonstration videos, and version-controlled GitHub submissions.

---

## Completion Status Overview

| Task | Project | Status | LinkedIn Post | Folder & README | Demo Video |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Task 1** | **Voice Assistant** | Completed | Published | [`Python-Task1-VoiceAssistant/`](./Python-Task1-VoiceAssistant/README.md) | [Watch Task 1 Demo](https://drive.google.com/file/d/1WkiZjPV3wPTKWPVbAlDRxU-du1RpVFw4/view?usp=sharing) |
| **Task 2** | **BMI Calculator** | Completed | Published | [`Python-Task2-BMICalculator/`](./Python-Task2-BMICalculator/README.md) | [Watch Task 2 Demo](https://drive.google.com/file/d/15s1PuYGI1CAT6z9wW9NXIKpD05bJWG8a/view?usp=sharing) |
| **Task 3** | **Random Password Generator** | Completed | Published | [`Python-Task3-RandomPasswordGenerator/`](./Python-Task3-RandomPasswordGenerator/README.md) | [Watch Task 3 Demo](https://drive.google.com/file/d/1N13mWInaSQx-P4aq-vBqY_dT72fC9yUu/view?usp=sharing) |

> **Internship Note:** The Python Programming track requires completing at least **3 of 5** tasks (Beginner or Advanced tier). All three tasks above are completed and hosted in this single public `OIBSIP` repository as required by Oasis Infobyte.

---

## Completed Projects

### Task 1 – Voice Assistant (`Nova`)
- **Folder:** [`Python-Task1-VoiceAssistant/`](./Python-Task1-VoiceAssistant) ([README](./Python-Task1-VoiceAssistant/README.md))
- **Main File:** [`Mohammed_Abdul_Baseer_Task1.py`](./Python-Task1-VoiceAssistant/Mohammed_Abdul_Baseer_Task1.py)
- **Status:** Completed | **LinkedIn Post:** Published
- **Demo Video:** [https://drive.google.com/file/d/1WkiZjPV3wPTKWPVbAlDRxU-du1RpVFw4/view?usp=sharing](https://drive.google.com/file/d/1WkiZjPV3wPTKWPVbAlDRxU-du1RpVFw4/view?usp=sharing)
- **Description:** A modular Python Voice Assistant supporting spoken voice commands and automatic keyboard fallback (`--mode text`).
- **Key Features:**
  - Speech-to-Text (`SpeechRecognition`, `PyAudio`) and offline Text-to-Speech (`pyttsx3`)
  - Predefined greetings, local time/date queries, and Google web search automation
  - Defensive error handling for missing microphones, denied permissions, and network/API errors
- **Technologies:** Python 3.12, `SpeechRecognition`, `pyttsx3`, `PyAudio`, `python-dotenv`, `pytest`

---

### Task 2 – BMI Calculator
- **Folder:** [`Python-Task2-BMICalculator/`](./Python-Task2-BMICalculator) ([README](./Python-Task2-BMICalculator/README.md))
- **Main File:** [`Mohammed_Abdul_Baseer_Task2.py`](./Python-Task2-BMICalculator/Mohammed_Abdul_Baseer_Task2.py)
- **Status:** Completed | **LinkedIn Post:** Published
- **Demo Video:** [https://drive.google.com/file/d/15s1PuYGI1CAT6z9wW9NXIKpD05bJWG8a/view?usp=sharing](https://drive.google.com/file/d/15s1PuYGI1CAT6z9wW9NXIKpD05bJWG8a/view?usp=sharing)
- **Description:** A standard-library-only CLI Body Mass Index (BMI) calculator with strict input validation and category classification.
- **Key Features:**
  - Computes `BMI = weight (kg) / (height (m) ** 2)` displayed to two decimal places
  - Classifies results into Underweight (`< 18.5`), Normal (`18.5–24.9`), Overweight (`25.0–29.9`), and Obese (`>= 30.0`)
  - Rejects empty, non-numeric, negative, zero-height, and non-finite inputs; supports repeated calculations and includes an educational disclaimer
- **Technologies:** Python 3.12 (Standard Library: `math`, `sys`, `typing`, `unittest`)

---

### Task 3 – Random Password Generator
- **Folder:** [`Python-Task3-RandomPasswordGenerator/`](./Python-Task3-RandomPasswordGenerator) ([README](./Python-Task3-RandomPasswordGenerator/README.md))
- **Main File:** [`Mohammed_Abdul_Baseer_Task3.py`](./Python-Task3-RandomPasswordGenerator/Mohammed_Abdul_Baseer_Task3.py)
- **Status:** Completed | **LinkedIn Post:** Published
- **Demo Video:** [https://drive.google.com/file/d/1N13mWInaSQx-P4aq-vBqY_dT72fC9yUu/view?usp=sharing](https://drive.google.com/file/d/1N13mWInaSQx-P4aq-vBqY_dT72fC9yUu/view?usp=sharing)
- **Description:** A secure, standard-library-only CLI password generator built with Python's cryptographically secure `secrets` module.
- **Key Features:**
  - Customizable length and independent toggles for uppercase, lowercase, numbers, and special characters
  - Guarantees at least one character from every selected category is included in the output
  - Validates invalid inputs, supports repeated generation, and never saves, logs, or transmits generated passwords
- **Technologies:** Python 3.12 (Standard Library: `secrets`, `string`, `sys`, `typing`, `unittest`)

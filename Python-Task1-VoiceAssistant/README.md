# Task 1 — Python Voice Assistant

**Author:** Mohammed Abdul Baseer  
**Organization:** Oasis Infobyte  
**Internship Track:** Python Programming (Beginner Tier)  
**Project Status:** Completed  
**LinkedIn Post:** Published (`[PLACEHOLDER — Add exact Task 1 LinkedIn post URL here]`)  
**GitHub Profile:** [https://github.com/AbdulBaseer-Mohammed](https://github.com/AbdulBaseer-Mohammed)  
**LinkedIn Profile:** [https://www.linkedin.com/in/abdulbaseermohammed7/](https://www.linkedin.com/in/abdulbaseermohammed7/)  
**GitHub Repository:** [https://github.com/AbdulBaseer-Mohammed/OIBSIP](https://github.com/AbdulBaseer-Mohammed/OIBSIP)  
**Project Demonstration Video:** [Watch Task 1 Demo Video](https://drive.google.com/file/d/1WkiZjPV3wPTKWPVbAlDRxU-du1RpVFw4/view?usp=sharing)  
*(Note: The linked demonstration video was supplied by the author and has not been independently reviewed by automated tooling.)*

---

## 1. Project Introduction
**Nova** is a modular Python Voice Assistant built for **Task 1** of the **Oasis Infobyte Python Programming Internship**. It captures spoken user commands via a microphone, interprets intent for greetings, date/time queries, and Google web searches, and speaks all responses aloud using offline Text-to-Speech (TTS), while providing an automatic keyboard fallback when a microphone is unavailable.

## 2. Problem Statement
Beginner-level voice assistants often crash when a microphone is disconnected, permissions are denied, background noise causes unclear audio, or network connectivity drops during speech recognition. Users need a clean, dependable assistant that handles everyday voice tasks while failing gracefully and offering a seamless fallback.

## 3. Project Objective
- Capture spoken voice commands using `speech_recognition` and `PyAudio`.
- Respond to `"hello"` with a predefined greeting.
- Provide accurate local time and date responses on request.
- Perform Google web searches by opening the user's default browser.
- Speak every assistant response aloud with `pyttsx3`.
- Implement defensive validation, error handling, and keyboard fallback (`--mode text`).

## 4. Technologies Used
- **Python 3.12**
- **SpeechRecognition (`3.18.0`)** — Speech-to-Text (Google Web Speech API)
- **pyttsx3 (`2.99`)** — Offline Text-to-Speech synthesis (SAPI5 on Windows)
- **PyAudio (`0.2.14`)** — Microphone audio input backend
- **python-dotenv (`1.2.4`)** — Environment configuration loading
- **datetime & webbrowser** — Python standard library modules for date/time and browser automation
- **pytest (`9.2.0`)** — Automated unit and integration testing

## 5. Key Features
- **Voice Input & Ambient Noise Calibration:** Listens through the system microphone with configurable timeout and phrase limits.
- **Predefined Greetings:** Responds warmly to `"hello"`, `"hi"`, `"hey"`, and time-of-day greetings.
- **Date & Time Queries:** Reports current local time, formatted date, or both together.
- **Google Web Search:** Supports inline topics (`"search Python tutorials"`) or follow-up prompting when `"search"` is spoken alone.
- **Spoken & Console Output:** Speaks responses via `pyttsx3` and prints formatted `[Assistant]:` output.
- **Continuous Loop & Clean Exit:** Accepts repeated commands without restarting and exits cleanly on `"exit"`, `"quit"`, `"stop"`, `"bye"`, `"goodbye"`, or `Ctrl+C`.
- **Keyboard Fallback Mode:** Automatically switches to text input if microphone hardware or permissions are unavailable.

## 6. Project Folder Structure
```text
OIBSIP/
├── README.md
└── Python-Task1-VoiceAssistant/
    ├── Mohammed_Abdul_Baseer_Task1.py   # Main Voice Assistant application
    ├── test_voice_assistant.py          # Automated unit & integration tests
    ├── requirements.txt                 # Actual project dependencies
    ├── TASK_CHECKLIST.md                # Mandatory feature verification checklist
    ├── LINKEDIN_POST.md                 # Copy-ready LinkedIn announcement draft
    ├── SUBMISSION_CHECKLIST.md          # Peer review & official form checklist
    ├── .env.example                     # Sample environment variables
    ├── .gitignore                       # Git ignore rules (.env, venv, __pycache__)
    ├── README.md                        # Project documentation
    └── screenshots/                     # Genuine application screenshots
        ├── application_running.png
        ├── greeting_output.png
        ├── date_time_output.png
        ├── search_output.png
        └── error_handling_output.png
```

## 7. Installation Instructions (Windows)
1. **Clone the repository:**
   ```powershell
   git clone https://github.com/AbdulBaseer-Mohammed/OIBSIP.git
   cd OIBSIP/Python-Task1-VoiceAssistant
   ```
2. **Create and activate a virtual environment (recommended):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. **Install required dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
4. **Enable Windows Microphone Permissions:**
   Go to **Settings → Privacy & security → Microphone** and ensure **Let desktop apps access your microphone** is turned **On**.
5. **Optional `.env` configuration:**
   ```powershell
   Copy-Item .env.example .env
   ```
   Never commit `.env` or any personal credentials.

## 8. Required Dependencies
Listed in [`requirements.txt`](./requirements.txt):
- `SpeechRecognition==3.18.0`
- `pyttsx3==2.99`
- `PyAudio==0.2.14`
- `python-dotenv==1.2.4`
- `pytest==9.2.0`

## 9. How to Run the Application
- **Default auto mode (microphone if available, keyboard fallback otherwise):**
  ```powershell
  python Mohammed_Abdul_Baseer_Task1.py
  ```
- **Force voice mode:**
  ```powershell
  python Mohammed_Abdul_Baseer_Task1.py --mode voice
  ```
- **Force keyboard fallback mode:**
  ```powershell
  python Mohammed_Abdul_Baseer_Task1.py --mode text
  ```
- **Console-only mode (disable TTS audio):**
  ```powershell
  python Mohammed_Abdul_Baseer_Task1.py --mode text --silent
  ```

## 10. Voice Command Examples
| Command Spoken / Typed | Assistant Action |
| :--- | :--- |
| `"hello"` / `"good morning"` | Speaks and prints a predefined greeting |
| `"what is the time"` | Speaks and prints the current local time |
| `"what is today's date"` | Speaks and prints the current day and date |
| `"search Python tutorials"` | Opens Google Search for `Python tutorials` in default browser |
| `"search"` | Prompts `"What would you like me to search for?"` then searches |
| `"help"` | Lists supported commands |
| `"exit"` / `"quit"` / `"bye"` | Speaks farewell message and exits cleanly |

## 11. Error Handling Explanation
- **`sr.UnknownValueError`:** Politely asks the user to repeat when speech cannot be transcribed.
- **`sr.WaitTimeoutError`:** Informs the user nothing was heard and continues the loop.
- **`sr.RequestError`:** Reports network/API errors clearly without crashing.
- **`PermissionError` / `OSError` / `AttributeError`:** Detects missing microphones, PyAudio issues, or denied permissions and switches cleanly to keyboard fallback mode.
- **`webbrowser.Error` & Empty Queries:** Validates search topics before URL encoding and catches browser launch failures.
- **TTS Engine Errors:** Catches `pyttsx3` initialization or runtime errors and falls back to console output.

## 12. Screenshots
Genuine screenshots from running the application should be saved in `screenshots/`:
- `screenshots/application_running.png` — Application startup and active mode status
- `screenshots/greeting_output.png` — `"hello"` greeting response
- `screenshots/date_time_output.png` — Date and time query outputs
- `screenshots/search_output.png` — Google Search command and browser launch
- `screenshots/error_handling_output.png` — Polite handling of unclear/unknown commands

## 13. Testing Results
Executed `python -m pytest -v`:
- **20/20 tests passed** in `test_voice_assistant.py`:
  - Greeting (`hello`, `hi`, `hey there`, `good morning`)
  - Time, date, and combined date+time formatting
  - Google search URL encoding, follow-up prompt, empty query rejection, and browser error handling
  - Empty and unrecognized command handling
  - Exit commands (`exit`, `quit`, `bye`, `goodbye`, `stop`)
  - Mocked `UnknownValueError`, `RequestError`, `WaitTimeoutError`, `PermissionError`, `OSError`, and missing microphone device detection
  - TTS runtime error fallback and `.env` bounds validation
  - End-to-end interactive CLI session (`--mode text --silent`)
- **Environment Probe:** `check_microphone_available()` detected `Microsoft Sound Mapper - Input`. In the headless/sandboxed test environment, SAPI5 TTS initialization raised COM error `-2147200967` and cleanly fell back to console output.

## 14. Known Limitations
- **Internet Required for Voice Recognition:** `recognize_google()` requires an active internet connection; `--mode text` works offline.
- **Rule-Based Command Parsing:** Uses deterministic keyword matching suited to a Beginner-tier assistant rather than an LLM.
- **Live Audio Hardware Testing:** Automated CI tests mock `speech_recognition.Microphone`; live spoken-audio transcription requires running on a desktop session with an active microphone and speakers.

## 15. Privacy Considerations
When running in voice mode, `Recognizer.recognize_google()` transmits recorded audio snippets over HTTPS to Google's Web Speech API for transcription. **Do not speak passwords, API keys, or confidential personal data** while voice mode is active. In keyboard fallback mode (`--mode text`), no audio is recorded or transmitted.

## 16. Conclusion
This project delivers a clean, modular, well-tested Python Voice Assistant for **Oasis Infobyte Task 1**, fulfilling all Beginner-tier functional requirements alongside robust error handling, honest privacy documentation, and an accessible keyboard fallback.

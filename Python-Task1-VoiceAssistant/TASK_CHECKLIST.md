# Task 1 Checklist — Python Voice Assistant (Beginner Tier)

**Intern:** Mohammed Abdul Baseer  
**Organization:** Oasis Infobyte  
**Track:** Python Programming  
**Repository:** `https://github.com/AbdulBaseer-Mohammed/OIBSIP`  
**Folder:** `Python-Task1-VoiceAssistant`  
**Main Script:** `Mohammed_Abdul_Baseer_Task1.py`

## Mandatory Beginner-Tier Features
- [x] **Voice Input:** Capture spoken commands using `speech_recognition` and `PyAudio` (`listen_voice`). Verified via `check_microphone_available()` (`Microsoft Sound Mapper - Input` detected) and mocked `Microphone` unit tests.
- [x] **Predefined Greeting:** Responds to `"hello"` (and `"hi"`, `"hey"`, `"good morning"`) with a predefined greeting. Verified in `pytest` and CLI run.
- [x] **Current Time:** Recognises time requests and returns accurate local time. Verified in `pytest` and CLI run.
- [x] **Current Date:** Recognises date requests and returns accurate formatted date. Verified in `pytest` and CLI run.
- [x] **Web Search:** Extracts search topic (inline or via follow-up prompt) and opens Google Search in default browser via `webbrowser`. Verified in `pytest`.
- [x] **Error Handling:** Handles `UnknownValueError` (asks user to repeat), `WaitTimeoutError`, `RequestError`, `PermissionError`, `OSError`, `webbrowser.Error`, empty inputs, and TTS failures. Verified in `pytest`.
- [x] **Text-to-Speech (TTS):** Speaks responses using `pyttsx3` (`create_tts_engine`, `speak`), with safe console fallback if audio device is unavailable. Verified in `pytest`.

## Additional Quality & Submission Checks
- [x] Clear startup banner, repeated command loop, and clean exit (`exit`, `quit`, `stop`, `bye`, `goodbye`).
- [x] Keyboard fallback mode (`--mode text`) for environments without a microphone.
- [x] Cloud STT privacy considerations documented in `README.md` and code docstring.
- [x] `requirements.txt`, `.gitignore`, `.env.example`, `README.md`, `LINKEDIN_POST.md`, and `SUBMISSION_CHECKLIST.md` created.
- [ ] **Genuine Screenshots:** Capture and save `application_running.png`, `greeting_output.png`, `date_time_output.png`, `search_output.png`, and `error_handling_output.png` in `screenshots/` from an interactive Windows terminal + browser session.
- [ ] **GitHub Push:** Push `Python-Task1-VoiceAssistant/` and root `README.md` to `https://github.com/AbdulBaseer-Mohammed/OIBSIP`.

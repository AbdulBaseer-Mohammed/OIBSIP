# LinkedIn Post Draft — Task 1 (Python Voice Assistant)

> **Status:** Draft ready for your review. Do not publish until you have reviewed and approved it.

---

Excited to share **Task 1** of my **Python Programming Internship** at **@Oasis Infobyte**! 🎉

For my first project, I built **Nova**, a modular **Python Voice Assistant** designed to handle everyday desktop voice commands reliably and gracefully.

🎯 **Objective:**
Create an interactive, beginner-friendly voice assistant in Python that captures spoken commands, responds aloud using Text-to-Speech, automates Google web searches, and handles hardware or recognition errors without crashing.

✨ **Key Features:**
• **Voice Input & Calibration:** Captures speech through the microphone with ambient noise adjustment (`SpeechRecognition` + `PyAudio`)
• **Predefined Greetings:** Responds warmly to `"hello"` and other greetings
• **Date & Time Queries:** Provides accurate local time and date responses
• **Google Web Search:** Opens Google Search for spoken topics in the default browser (`webbrowser`)
• **Spoken Responses:** Speaks all assistant replies using offline Text-to-Speech (`pyttsx3`)
• **Defensive Error Handling & Keyboard Fallback:** Politely asks to repeat unclear speech and automatically falls back to keyboard input (`--mode text`) if a microphone is unavailable

🛠️ **Technologies Used:**
Python, SpeechRecognition, pyttsx3, datetime, and webbrowser

💡 **What I Learned:**
Building this project taught me how to structure a modular Python CLI application, handle real-world audio/network exceptions (`UnknownValueError`, `RequestError`, `PermissionError`), write automated unit tests with `pytest` using mocks, and document cloud speech-recognition privacy considerations clearly.

🔗 **GitHub Repository:** https://github.com/AbdulBaseer-Mohammed/OIBSIP/tree/main/Python-Task1-VoiceAssistant
🎥 **Project Demo Video:** https://drive.google.com/file/d/1WkiZjPV3wPTKWPVbAlDRxU-du1RpVFw4/view?usp=sharing

Thank you **@Oasis Infobyte** for this hands-on learning opportunity! Looking forward to building the next tasks in the Python Programming track.

#oasisinfobyte #Python #PythonProgramming #VoiceAssistant #PythonDeveloper #Internship

"""
Oasis Infobyte Python Programming Internship — Task 1: Voice Assistant
Author: Mohammed Abdul Baseer
File: Mohammed_Abdul_Baseer_Task1.py

A modular Python Voice Assistant supporting:
- Speech-to-Text (STT) via `speech_recognition` (Google Web Speech API)
- Text-to-Speech (TTS) via `pyttsx3`
- Keyboard input fallback when a microphone is unavailable
- Predefined greetings, current date/time queries, Google web search, and graceful exit
- Comprehensive validation and exception handling

Privacy Note:
    Voice recognition uses `Recognizer.recognize_google()`, which transmits recorded
    audio snippets to Google's Web Speech API over HTTPS for transcription.
    In keyboard fallback mode, no audio is recorded or transmitted.
"""

from __future__ import annotations

import argparse
import datetime
import os
import sys
import urllib.parse
import webbrowser
from dataclasses import dataclass
from typing import Callable, Optional

from dotenv import load_dotenv

try:
    import speech_recognition as sr
except ImportError:  # pragma: no cover - handled gracefully if missing
    sr = None  # type: ignore[assignment]

try:
    import pyttsx3
except ImportError:  # pragma: no cover - handled gracefully if missing
    pyttsx3 = None  # type: ignore[assignment]


@dataclass
class AssistantConfig:
    """Configuration settings for the Voice Assistant."""

    assistant_name: str = "Nova"
    speech_rate: int = 175
    speech_volume: float = 1.0
    language: str = "en-US"
    listen_timeout: int = 5
    phrase_time_limit: int = 8
    default_mode: str = "auto"  # "auto", "voice", or "text"


def load_config() -> AssistantConfig:
    """Load configuration from environment variables (.env) with safe defaults."""
    load_dotenv()

    def _safe_int(env_key: str, default: int, min_val: int, max_val: int) -> int:
        raw = os.getenv(env_key, "").strip()
        if not raw:
            return default
        try:
            value = int(raw)
            if min_val <= value <= max_val:
                return value
        except ValueError:
            pass
        return default

    def _safe_float(env_key: str, default: float, min_val: float, max_val: float) -> float:
        raw = os.getenv(env_key, "").strip()
        if not raw:
            return default
        try:
            value = float(raw)
            if min_val <= value <= max_val:
                return value
        except ValueError:
            pass
        return default

    mode = os.getenv("INPUT_MODE", "auto").strip().lower()
    if mode not in {"auto", "voice", "text"}:
        mode = "auto"

    return AssistantConfig(
        assistant_name=os.getenv("ASSISTANT_NAME", "Nova").strip() or "Nova",
        speech_rate=_safe_int("SPEECH_RATE", 175, 80, 350),
        speech_volume=_safe_float("SPEECH_VOLUME", 1.0, 0.0, 1.0),
        language=os.getenv("VOICE_LANGUAGE", "en-US").strip() or "en-US",
        listen_timeout=_safe_int("LISTEN_TIMEOUT", 5, 1, 30),
        phrase_time_limit=_safe_int("PHRASE_TIME_LIMIT", 8, 2, 30),
        default_mode=mode,
    )


def create_tts_engine(config: AssistantConfig) -> Optional[object]:
    """Initialize and configure the pyttsx3 TTS engine safely."""
    if pyttsx3 is None:
        return None
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", config.speech_rate)
        engine.setProperty("volume", config.speech_volume)
        return engine
    except Exception as exc:
        print(f"[Warning] Text-to-speech engine unavailable: {exc}")
        return None


def speak(text: str, engine: Optional[object] = None, silent: bool = False) -> None:
    """
    Output assistant response to the console and speak it via pyttsx3.

    Args:
        text: The message to display and speak.
        engine: An initialized pyttsx3 engine instance (optional).
        silent: If True, skips audio playback (useful for automated tests).
    """
    cleaned = (text or "").strip()
    if not cleaned:
        return

    print(f"[Assistant]: {cleaned}")
    if silent or engine is None:
        return

    try:
        engine.say(cleaned)
        engine.runAndWait()
    except Exception as exc:
        print(f"[Warning] Speech output failed: {exc}")


def check_microphone_available() -> tuple[bool, str]:
    """
    Verify whether speech_recognition and a working microphone backend exist.

    Returns:
        (is_available, diagnostic_message)
    """
    if sr is None:
        return False, "SpeechRecognition library is not installed."

    try:
        mic_names = sr.Microphone.list_microphone_names()
        if not mic_names:
            return False, "No microphone devices were detected on this system."
        # Attempt to instantiate default Microphone to verify PyAudio & permissions
        with sr.Microphone() as _:
            pass
        return True, f"Microphone ready ({mic_names[0]})."
    except AttributeError:
        return False, "PyAudio is not installed or failed to load."
    except PermissionError:
        return False, "Microphone permission denied by the operating system."
    except OSError as exc:
        return False, f"Microphone hardware/audio error: {exc}"
    except Exception as exc:
        return False, f"Unexpected microphone error: {exc}"


def listen_voice(
    recognizer: object,
    config: AssistantConfig,
    tts_engine: Optional[object] = None,
    silent_tts: bool = False,
) -> Optional[str]:
    """
    Capture a single voice command from the microphone and transcribe it.

    Returns:
        Lowercased command string, empty string on unclear/timeout,
        or None if a fatal microphone/network error occurred.
    """
    if sr is None:
        return None

    try:
        with sr.Microphone() as source:
            print("\n[Listening...] Speak your command now.")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source,
                timeout=config.listen_timeout,
                phrase_time_limit=config.phrase_time_limit,
            )
    except sr.WaitTimeoutError:
        speak(
            "I didn't hear anything. Please try speaking again.",
            tts_engine,
            silent=silent_tts,
        )
        return ""
    except PermissionError:
        speak(
            "Microphone access was denied. Please check your privacy settings.",
            tts_engine,
            silent=silent_tts,
        )
        return None
    except (OSError, AttributeError) as exc:
        speak(
            f"Microphone error encountered: {exc}",
            tts_engine,
            silent=silent_tts,
        )
        return None

    try:
        print("[Recognizing...]")
        transcript = recognizer.recognize_google(audio, language=config.language)
        cleaned = transcript.strip()
        print(f"[You]: {cleaned}")
        return cleaned.lower()
    except sr.UnknownValueError:
        speak(
            "Sorry, I could not understand that. Could you please repeat?",
            tts_engine,
            silent=silent_tts,
        )
        return ""
    except sr.RequestError as exc:
        speak(
            f"Speech recognition service error (check your internet connection): {exc}",
            tts_engine,
            silent=silent_tts,
        )
        return ""
    except Exception as exc:
        speak(
            f"An unexpected error occurred during speech recognition: {exc}",
            tts_engine,
            silent=silent_tts,
        )
        return ""


def listen_keyboard(prompt: str = "\n[You (type command)]: ") -> Optional[str]:
    """
    Keyboard fallback input for testing or when a microphone is unavailable.

    Returns:
        Lowercased command string, or None on EOF/KeyboardInterrupt.
    """
    try:
        raw = input(prompt)
        return raw.strip().lower()
    except (EOFError, KeyboardInterrupt):
        return "exit"


def get_current_time_response(now: Optional[datetime.datetime] = None) -> str:
    """Return a human-friendly current time string."""
    current = now or datetime.datetime.now()
    formatted_time = current.strftime("%I:%M %p").lstrip("0")
    return f"The current time is {formatted_time}."


def get_current_date_response(now: Optional[datetime.datetime] = None) -> str:
    """Return a human-friendly current date string."""
    current = now or datetime.datetime.now()
    formatted_date = current.strftime("%A, %B %d, %Y")
    return f"Today's date is {formatted_date}."


def extract_search_query(command: str) -> str:
    """Extract the search topic from a web search command."""
    normalized = command.strip().lower()
    prefixes = (
        "search google for ",
        "google search for ",
        "search the web for ",
        "search for ",
        "google ",
        "search ",
        "look up ",
        "find ",
    )
    for prefix in prefixes:
        if normalized.startswith(prefix):
            return normalized[len(prefix) :].strip()
    if normalized in {"search", "google", "web search", "search web", "search google"}:
        return ""
    return ""


def perform_web_search(
    query: str,
    browser_open: Callable[[str], bool] = webbrowser.open,
) -> tuple[bool, str]:
    """
    Validate a search query and open Google Search in the default browser.

    Returns:
        (success, response_message)
    """
    cleaned_query = (query or "").strip()
    if not cleaned_query:
        return False, "Search query cannot be empty. Please tell me what you want to search for."

    encoded_query = urllib.parse.quote_plus(cleaned_query)
    url = f"https://www.google.com/search?q={encoded_query}"

    try:
        opened = browser_open(url)
        if opened is False:
            return False, f"I could not open your web browser for '{cleaned_query}'."
        return True, f"Searching Google for {cleaned_query}."
    except webbrowser.Error as exc:
        return False, f"Failed to open browser: {exc}"
    except Exception as exc:
        return False, f"Unexpected error while opening web search: {exc}"


def is_exit_command(command: str) -> bool:
    """Return True if the command requests exiting the assistant."""
    exit_keywords = {"exit", "quit", "stop", "bye", "goodbye", "close", "shutdown"}
    tokens = set(command.strip().lower().split())
    return bool(tokens & exit_keywords) or command.strip().lower() in exit_keywords


def is_greeting_command(command: str) -> bool:
    """Return True if the command is a greeting."""
    normalized = command.strip().lower()
    greeting_phrases = (
        "hello",
        "hi",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
        "greetings",
    )
    return any(
        normalized == phrase or normalized.startswith(f"{phrase} ")
        for phrase in greeting_phrases
    )


def process_command(
    command: str,
    config: AssistantConfig,
    follow_up_input: Optional[Callable[[], Optional[str]]] = None,
    browser_open: Callable[[str], bool] = webbrowser.open,
    now_provider: Optional[Callable[[], datetime.datetime]] = None,
) -> tuple[str, bool]:
    """
    Process a normalized user command and return (response_text, should_continue).

    Args:
        command: User command text.
        config: Assistant configuration.
        follow_up_input: Optional callable to request a search topic if omitted.
        browser_open: Callable to open URLs (injectable for testing).
        now_provider: Optional datetime provider (injectable for testing).

    Returns:
        (response_message, should_continue)
    """
    cleaned = (command or "").strip().lower()
    if not cleaned:
        return "I didn't catch a command. Please say or type something like 'hello', 'time', 'date', 'search python', or 'exit'.", True

    if is_exit_command(cleaned):
        return f"Goodbye! {config.assistant_name} signing off. Have a great day!", False

    if is_greeting_command(cleaned):
        return (
            f"Hello! I am {config.assistant_name}, your Python Voice Assistant. "
            "How can I help you today? You can ask for the time, date, or a web search."
        ), True

    has_time = "time" in cleaned
    has_date = "date" in cleaned or "day" in cleaned or "today" in cleaned
    now = now_provider() if now_provider else datetime.datetime.now()

    if has_time and has_date:
        return f"{get_current_date_response(now)} {get_current_time_response(now)}", True
    if has_time:
        return get_current_time_response(now), True
    if has_date:
        return get_current_date_response(now), True

    if any(word in cleaned for word in ("search", "google", "look up", "find")):
        query = extract_search_query(cleaned)
        if not query and follow_up_input is not None:
            query_candidate = follow_up_input()
            query = (query_candidate or "").strip()
        _, message = perform_web_search(query, browser_open=browser_open)
        return message, True

    if "help" in cleaned or "commands" in cleaned:
        return (
            "Here is what I can do: say 'hello' for a greeting, ask for the 'time' or 'date', "
            "say 'search <topic>' to search Google, or say 'exit' to quit."
        ), True

    return (
        "Sorry, I didn't understand that command. "
        "Try saying 'hello', 'what is the time', 'what is the date', 'search Python', or 'exit'."
    ), True


def print_banner(config: AssistantConfig, mode: str) -> None:
    """Display a clean startup banner in the terminal."""
    print("=" * 64)
    print(f"  {config.assistant_name} — Python Voice Assistant (Oasis Infobyte Task 1)")
    print(f"  Active Input Mode: {mode.upper()}")
    print("  Commands: 'hello' | 'time' | 'date' | 'search <topic>' | 'help' | 'exit'")
    print("=" * 64)


def resolve_input_mode(requested_mode: str) -> tuple[str, str]:
    """Determine whether to run in 'voice' or 'text' mode based on hardware availability."""
    if requested_mode == "text":
        return "text", "Keyboard fallback mode selected."

    mic_ok, mic_msg = check_microphone_available()
    if requested_mode == "voice":
        if mic_ok:
            return "voice", mic_msg
        print(f"[Warning] {mic_msg}")
        print("[Info] Switching to keyboard fallback mode so you can continue.")
        return "text", mic_msg

    # "auto" mode
    if mic_ok:
        return "voice", mic_msg
    print(f"[Info] {mic_msg} Using keyboard fallback mode.")
    return "text", mic_msg


def run_assistant(mode: Optional[str] = None, silent_tts: bool = False) -> int:
    """Main interactive loop for the Voice Assistant."""
    config = load_config()
    active_mode, status_msg = resolve_input_mode(mode or config.default_mode)
    tts_engine = None if silent_tts else create_tts_engine(config)
    recognizer = sr.Recognizer() if (sr is not None and active_mode == "voice") else None

    print_banner(config, active_mode)
    print(f"[Status]: {status_msg}")

    speak(
        f"Hello! {config.assistant_name} is ready. How can I assist you?",
        tts_engine,
        silent=silent_tts,
    )

    def _follow_up_search() -> Optional[str]:
        speak("What would you like me to search for?", tts_engine, silent=silent_tts)
        if active_mode == "voice" and recognizer is not None:
            return listen_voice(recognizer, config, tts_engine, silent_tts=silent_tts)
        return listen_keyboard("[Search Topic]: ")

    should_continue = True
    while should_continue:
        if active_mode == "voice" and recognizer is not None:
            command = listen_voice(recognizer, config, tts_engine, silent_tts=silent_tts)
            if command is None:
                speak(
                    "Switching to keyboard fallback mode due to microphone unavailability.",
                    tts_engine,
                    silent=silent_tts,
                )
                active_mode = "text"
                continue
        else:
            command = listen_keyboard()
            if command is None:
                command = "exit"

        if command == "":
            # Unclear/timed-out voice input already prompted the user politely.
            if active_mode == "text":
                speak(
                    "Input cannot be empty. Try 'hello', 'time', 'date', 'search python', or 'exit'.",
                    tts_engine,
                    silent=silent_tts,
                )
            continue

        response, should_continue = process_command(
            command,
            config,
            follow_up_input=_follow_up_search,
        )
        speak(response, tts_engine, silent=silent_tts)

    return 0


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Oasis Infobyte Task 1 — Python Voice Assistant"
    )
    parser.add_argument(
        "--mode",
        choices=("auto", "voice", "text"),
        default=None,
        help="Input mode: 'voice' (microphone), 'text' (keyboard fallback), or 'auto'.",
    )
    parser.add_argument(
        "--silent",
        action="store_true",
        help="Disable spoken audio output (console output only).",
    )
    return parser.parse_args(argv)


if __name__ == "__main__":
    try:
        args = parse_args()
        sys.exit(run_assistant(mode=args.mode, silent_tts=args.silent))
    except KeyboardInterrupt:
        print("\n[Assistant]: Interrupted by user. Goodbye!")
        sys.exit(0)

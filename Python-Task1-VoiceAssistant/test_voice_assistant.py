"""
Unit and integration tests for Mohammed_Abdul_Baseer_Task1.py.
Covers greeting, date, time, web search, unclear speech, microphone/network errors,
TTS fallback, configuration loading, and application exit.
"""

from __future__ import annotations

import datetime
from unittest.mock import MagicMock, patch

import pytest
import speech_recognition as sr

import Mohammed_Abdul_Baseer_Task1 as va


@pytest.fixture
def default_config() -> va.AssistantConfig:
    return va.AssistantConfig(assistant_name="Nova")


def test_greeting_hello(default_config: va.AssistantConfig) -> None:
    response, should_continue = va.process_command("hello", default_config)
    assert should_continue is True
    assert "hello" in response.lower()
    assert "nova" in response.lower()


def test_greeting_variants(default_config: va.AssistantConfig) -> None:
    for phrase in ("hi", "hey there", "good morning"):
        response, should_continue = va.process_command(phrase, default_config)
        assert should_continue is True
        assert "hello" in response.lower()


def test_current_time_response(default_config: va.AssistantConfig) -> None:
    fixed_now = datetime.datetime(2026, 12, 2, 14, 5, 0)
    response, should_continue = va.process_command(
        "what is the time",
        default_config,
        now_provider=lambda: fixed_now,
    )
    assert should_continue is True
    assert "2:05 PM" in response


def test_current_date_response(default_config: va.AssistantConfig) -> None:
    fixed_now = datetime.datetime(2026, 12, 2, 14, 5, 0)
    response, should_continue = va.process_command(
        "what is today's date",
        default_config,
        now_provider=lambda: fixed_now,
    )
    assert should_continue is True
    assert "Wednesday, December 02, 2026" in response


def test_combined_date_and_time(default_config: va.AssistantConfig) -> None:
    fixed_now = datetime.datetime(2026, 12, 2, 9, 30, 0)
    response, should_continue = va.process_command(
        "tell me the date and time",
        default_config,
        now_provider=lambda: fixed_now,
    )
    assert should_continue is True
    assert "December 02, 2026" in response
    assert "9:30 AM" in response


def test_web_search_direct_topic(default_config: va.AssistantConfig) -> None:
    opened_urls: list[str] = []

    def fake_browser(url: str) -> bool:
        opened_urls.append(url)
        return True

    response, should_continue = va.process_command(
        "search Python voice assistant",
        default_config,
        browser_open=fake_browser,
    )
    assert should_continue is True
    assert "Searching Google for python voice assistant" in response
    assert opened_urls == ["https://www.google.com/search?q=python+voice+assistant"]


def test_web_search_with_follow_up(default_config: va.AssistantConfig) -> None:
    opened_urls: list[str] = []

    def fake_browser(url: str) -> bool:
        opened_urls.append(url)
        return True

    response, should_continue = va.process_command(
        "search",
        default_config,
        follow_up_input=lambda: "Oasis Infobyte",
        browser_open=fake_browser,
    )
    assert should_continue is True
    assert "Searching Google for Oasis Infobyte" in response
    assert opened_urls == ["https://www.google.com/search?q=Oasis+Infobyte"]


def test_web_search_empty_topic(default_config: va.AssistantConfig) -> None:
    response, should_continue = va.process_command(
        "search",
        default_config,
        follow_up_input=lambda: "   ",
        browser_open=lambda _: True,
    )
    assert should_continue is True
    assert "cannot be empty" in response.lower()


def test_web_search_browser_error(default_config: va.AssistantConfig) -> None:
    def failing_browser(_url: str) -> bool:
        raise va.webbrowser.Error("No runnable browser")

    response, should_continue = va.process_command(
        "search python",
        default_config,
        browser_open=failing_browser,
    )
    assert should_continue is True
    assert "failed to open browser" in response.lower()


def test_unclear_and_empty_commands(default_config: va.AssistantConfig) -> None:
    empty_resp, cont1 = va.process_command("   ", default_config)
    unknown_resp, cont2 = va.process_command("play quantum jazz", default_config)
    assert cont1 is True
    assert cont2 is True
    assert "didn't catch" in empty_resp.lower()
    assert "didn't understand" in unknown_resp.lower()


def test_exit_commands(default_config: va.AssistantConfig) -> None:
    for cmd in ("exit", "quit", "bye", "goodbye", "stop"):
        response, should_continue = va.process_command(cmd, default_config)
        assert should_continue is False
        assert "goodbye" in response.lower()


def test_listen_voice_unknown_value_error(
    default_config: va.AssistantConfig, capsys: pytest.CaptureFixture[str]
) -> None:
    recognizer = MagicMock()
    recognizer.listen.return_value = MagicMock()
    recognizer.recognize_google.side_effect = sr.UnknownValueError()

    with patch.object(va.sr, "Microphone") as mock_mic:
        mock_mic.return_value.__enter__.return_value = MagicMock()
        result = va.listen_voice(recognizer, default_config, silent_tts=True)

    assert result == ""
    captured = capsys.readouterr().out
    assert "could not understand" in captured.lower()


def test_listen_voice_request_error(
    default_config: va.AssistantConfig, capsys: pytest.CaptureFixture[str]
) -> None:
    recognizer = MagicMock()
    recognizer.listen.return_value = MagicMock()
    recognizer.recognize_google.side_effect = sr.RequestError("Network unreachable")

    with patch.object(va.sr, "Microphone") as mock_mic:
        mock_mic.return_value.__enter__.return_value = MagicMock()
        result = va.listen_voice(recognizer, default_config, silent_tts=True)

    assert result == ""
    captured = capsys.readouterr().out
    assert "service error" in captured.lower()


def test_listen_voice_timeout_error(
    default_config: va.AssistantConfig, capsys: pytest.CaptureFixture[str]
) -> None:
    recognizer = MagicMock()
    recognizer.listen.side_effect = sr.WaitTimeoutError("Timed out")

    with patch.object(va.sr, "Microphone") as mock_mic:
        mock_mic.return_value.__enter__.return_value = MagicMock()
        result = va.listen_voice(recognizer, default_config, silent_tts=True)

    assert result == ""
    captured = capsys.readouterr().out
    assert "didn't hear anything" in captured.lower()


def test_listen_voice_microphone_permission_error(
    default_config: va.AssistantConfig, capsys: pytest.CaptureFixture[str]
) -> None:
    recognizer = MagicMock()

    with patch.object(va.sr, "Microphone", side_effect=PermissionError("Denied")):
        result = va.listen_voice(recognizer, default_config, silent_tts=True)

    assert result is None
    captured = capsys.readouterr().out
    assert "denied" in captured.lower()


def test_listen_voice_microphone_unavailable(
    default_config: va.AssistantConfig, capsys: pytest.CaptureFixture[str]
) -> None:
    recognizer = MagicMock()

    with patch.object(va.sr, "Microphone", side_effect=OSError("No default input device")):
        result = va.listen_voice(recognizer, default_config, silent_tts=True)

    assert result is None
    captured = capsys.readouterr().out
    assert "microphone error" in captured.lower()


def test_check_microphone_available_handles_missing_devices() -> None:
    with patch.object(va.sr.Microphone, "list_microphone_names", return_value=[]):
        ok, msg = va.check_microphone_available()
    assert ok is False
    assert "no microphone" in msg.lower()


def test_speak_handles_tts_runtime_error(capsys: pytest.CaptureFixture[str]) -> None:
    broken_engine = MagicMock()
    broken_engine.say.side_effect = RuntimeError("Audio device error")
    va.speak("Testing fallback", engine=broken_engine, silent=False)
    captured = capsys.readouterr().out
    assert "[Assistant]: Testing fallback" in captured
    assert "Speech output failed" in captured


def test_load_config_validates_bounds(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ASSISTANT_NAME", "OasisBot")
    monkeypatch.setenv("SPEECH_RATE", "9999")  # out of bounds -> default 175
    monkeypatch.setenv("INPUT_MODE", "invalid")  # invalid -> default auto
    cfg = va.load_config()
    assert cfg.assistant_name == "OasisBot"
    assert cfg.speech_rate == 175
    assert cfg.default_mode == "auto"


def test_end_to_end_text_session(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    commands = iter(["hello", "time", "date", "unknown xyz", "exit"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(commands))

    exit_code = va.run_assistant(mode="text", silent_tts=True)
    assert exit_code == 0

    output = capsys.readouterr().out
    assert "Nova — Python Voice Assistant" in output
    assert "The current time is" in output
    assert "Today's date is" in output
    assert "Sorry, I didn't understand that command" in output
    assert "signing off" in output.lower()

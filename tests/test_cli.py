"""CLI エントリポイントのテスト."""

from __future__ import annotations

import subprocess
import sys


def test_main_help() -> None:
    """python -m video_automation_app --help が正常に動作すること."""
    result = subprocess.run(
        [sys.executable, "-m", "video_automation_app", "--help"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 0
    assert "edit" in result.stdout
    assert "transcribe" in result.stdout
    assert "synthesize" in result.stdout


def test_main_no_command() -> None:
    """サブコマンドなしで実行するとヘルプが表示される."""
    result = subprocess.run(
        [sys.executable, "-m", "video_automation_app"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 1


def test_edit_subcommand() -> None:
    """edit サブコマンドが正常に動作すること."""
    result = subprocess.run(
        [sys.executable, "-m", "video_automation_app", "edit", "--help"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 0


def test_transcribe_subcommand() -> None:
    """transcribe サブコマンドが正常に動作すること."""
    result = subprocess.run(
        [sys.executable, "-m", "video_automation_app", "transcribe", "--help"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 0


def test_synthesize_subcommand() -> None:
    """synthesize サブコマンドが正常に動作すること."""
    result = subprocess.run(
        [sys.executable, "-m", "video_automation_app", "synthesize", "--help"],
        capture_output=True,
        text=True,
        cwd=".",
    )
    assert result.returncode == 0

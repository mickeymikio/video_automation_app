"""設定ファイルのテスト."""

from __future__ import annotations

import json
from pathlib import Path


def test_video_config_json_exists() -> None:
    """video_config.json が存在すること."""
    config_path = Path("video_config.json")
    assert config_path.exists(), "video_config.json が見つかりません"


def test_video_config_valid_json() -> None:
    """video_config.json が有効な JSON であること."""
    config_path = Path("video_config.json")
    with open(config_path, encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict), "設定ファイルは辞書形式である必要があります"


def test_video_config_has_clips() -> None:
    """video_config.json に clips キーが含まれていること."""
    config_path = Path("video_config.json")
    with open(config_path, encoding="utf-8") as f:
        data = json.load(f)
    assert "clips" in data, "設定ファイルに 'clips' キーが必要です"


def test_video_config_has_transitions() -> None:
    """video_config.json に transitions キーが含まれていること."""
    config_path = Path("video_config.json")
    with open(config_path, encoding="utf-8") as f:
        data = json.load(f)
    assert "transitions" in data, "設定ファイルに 'transitions' キーが必要です"

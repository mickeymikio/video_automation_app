"""設定ファイルのサポート — JSON/YAML 形式の設定を読み込む."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_config(config_path: str | Path) -> dict[str, Any]:
    """設定ファイルを読み込む.

    ファイル拡張子に応じて JSON または YAML を自動判別して読み込む.

    Args:
        config_path: 設定ファイルのパス.

    Returns:
        設定データを辞書として返す.

    Raises:
        FileNotFoundError: 設定ファイルが見つからない場合.
        ValueError: サポートされていない形式の場合.
    """
    path = Path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"設定ファイルが見つかりません: {path}")

    ext = path.suffix.lower()

    if ext in (".json",):
        return _load_json(path)
    elif ext in (".yaml", ".yml"):
        return _load_yaml(path)
    else:
        # 拡張子がない場合は JSON と YAML の両方を試す
        try:
            return _load_json(path)
        except ValueError:
            return _load_yaml(path)


def _load_json(config_path: Path) -> dict[str, Any]:
    """JSON ファイルを読み込む.

    Args:
        config_path: JSON ファイルのパス.

    Returns:
        設定データを辞書として返す.
    """
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


def _load_yaml(config_path: Path) -> dict[str, Any]:
    """YAML ファイルを読み込む.

    Args:
        config_path: YAML ファイルのパス.

    Returns:
        設定データを辞書として返す.

    Raises:
        ValueError: PyYAML がインストールされていない場合.
    """
    try:
        import yaml
        with open(config_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except ImportError:
        raise ValueError("PyYAML をインストールしてください (pip install pyyaml)")


def merge_configs(base_config: dict[str, Any], override_config: dict[str, Any]) -> dict[str, Any]:
    """2 つの設定ファイルをマージする.

    Args:
        base_config: ベースとなる設定.
        override_config: 上書きする設定.

    Returns:
        マージされた設定辞書.
    """
    merged = base_config.copy()
    for key, value in override_config.items():
        if isinstance(value, dict) and key in merged and isinstance(merged[key], dict):
            merged[key] = merge_configs(merged[key], value)
        else:
            merged[key] = value
    return merged


def save_config(config: dict[str, Any], output_path: str | Path) -> None:
    """設定ファイルを保存する.

    Args:
        config: 保存する設定データ.
        output_path: 出力先のファイルパス.
    """
    path = Path(output_path)
    ext = path.suffix.lower()

    if ext in (".json",):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
    elif ext in (".yaml", ".yml"):
        try:
            import yaml
            with open(path, "w", encoding="utf-8") as f:
                yaml.dump(config, f, allow_unicode=True)
        except ImportError:
            # PyYAML がない場合は JSON として保存
            with open(path.with_suffix(".json"), "w", encoding="utf-8") as f:
                json.dump(config, f, ensure_ascii=False, indent=2)


def get_default_config() -> dict[str, Any]:
    """デフォルトの設定を生成する.

    Returns:
        デフォルト設定の辞書.
    """
    return {
        "clips": [],
        "transitions": ["fade", "crossFade"],
        "output_format": "mp4",
        "codec": "libx264",
        "audio_codec": "aac",
        "tts_voice": "ja-JP-NanamiNeural",
    }

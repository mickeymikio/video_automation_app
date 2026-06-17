"""TTS (音声合成) の基底クラスとデータ構造."""

from __future__ import annotations

import abc
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class VoiceProfile:
    """音声プロファイル (キャラクターごとの TTS 設定)."""
    name: str
    voice_name: str  # edge-tts の音声名 (例: ja-JP-NanamiNeural)
    rate: float = 0.0  # 速度調整 (-100% ~ +100%)
    volume: float = 0.0  # ボリューム調整 (-100% ~ +100%)
    pitch: float = 0.0  # ピッチ調整
    metadata: dict[str, str] = field(default_factory=dict)


class BaseTTSProvider(abc.ABC):
    """音声合成プロバイダの基底クラス."""

    @abc.abstractmethod
    def synthesize(self, text: str, output_path: str | Path, voice_profile: VoiceProfile | None = None) -> Path:
        """テキストを音声に合成する.

        Args:
            text: 合成対象のテキスト.
            output_path: 出力先の音声ファイルパス.
            voice_profile: 音声プロファイル (None の場合はデフォルト).

        Returns:
            生成された音声ファイルの Path.
        """
        pass


def synthesize_voice(
    text: str,
    output_path: str | Path,
    voice_name: str = "ja-JP-NanamiNeural",
) -> Path:
    """テキストを音声に合成するヘルパー関数.

    Args:
        text: 合成対象のテキスト.
        output_path: 出力先の音声ファイルパス.
        voice_name: 使用する音声名 (edge-tts の音声名).

    Returns:
        生成された音声ファイルの Path.
    """
    from tts.edge_tts_provider import EdgeTTSProvider

    provider = EdgeTTSProvider()
    profile = VoiceProfile(name=voice_name, voice_name=voice_name)
    return provider.synthesize(text, output_path, profile)

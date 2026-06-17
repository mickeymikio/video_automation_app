"""Edge TTS (Microsoft Azure) による音声合成プロバイダ."""

from __future__ import annotations

import asyncio
from pathlib import Path

from tts.base import BaseTTSProvider, VoiceProfile


class EdgeTTSProvider(BaseTTSProvider):
    """edge-tts を使った音声合成プロバイダ.

    Microsoft の Edge TTS サービスを使って、高品質な日本語・英語の音声を生成する.
    """

    def __init__(self, rate: str = "0%", volume: str = "+0%"):
        self.rate = rate
        self.volume = volume

    def synthesize(
        self,
        text: str,
        output_path: str | Path,
        voice_profile: VoiceProfile | None = None,
    ) -> Path:
        """テキストを音声に合成する.

        Args:
            text: 合成対象のテキスト.
            output_path: 出力先の音声ファイルパス.
            voice_profile: 音声プロファイル (None の場合はデフォルト).

        Returns:
            生成された音声ファイルの Path.
        """
        import edge_tts

        profile = voice_profile or VoiceProfile(name="default", voice_name="ja-JP-NanamiNeural")
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        # 速度・音量を調整
        rate_str = self.rate
        if profile.rate != 0.0:
            rate_str = f"+{int(profile.rate)}%"

        communicate = edge_tts.Communicate(
            text=text,
            voice=profile.voice_name,
            rate=rate_str,
            volume=self.volume,
        )

        asyncio.run(communicate.save(str(output)))
        return output


def synthesize_edge_tts(
    text: str,
    output_path: str | Path,
    voice_name: str = "ja-JP-NanamiNeural",
) -> Path:
    """edge-tts で音声合成するヘルパー関数.

    Args:
        text: 合成対象のテキスト.
        output_path: 出力先の音声ファイルパス.
        voice_name: 使用する音声名.

    Returns:
        生成された音声ファイルの Path.
    """
    provider = EdgeTTSProvider()
    profile = VoiceProfile(name=voice_name, voice_name=voice_name)
    return provider.synthesize(text, output_path, profile)

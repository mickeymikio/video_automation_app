"""動画自動編集アプリ — 音声合成 (TTS) エンジン."""

from tts.base import TTSProvider, VoiceProfile
from tts.edge_tts_provider import EdgeTTSProvider

__all__ = [
    "TTSProvider",
    "VoiceProfile",
    "EdgeTTSProvider",
]

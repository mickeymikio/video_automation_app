"""TTS (音声合成) エンジンのテスト."""

from __future__ import annotations

from unittest.mock import patch, MagicMock


def test_voice_profile_defaults() -> None:
    """VoiceProfile のデフォルト値が正しいこと."""
    from tts.base import VoiceProfile

    profile = VoiceProfile(name="test", voice_name="ja-JP-NanamiNeural")
    assert profile.name == "test"
    assert profile.voice_name == "ja-JP-NanamiNeural"
    assert profile.rate == 0.0
    assert profile.volume == 0.0


def test_edge_tts_provider_synthesize() -> None:
    """EdgeTTSProvider.synthesize が正常に動作すること."""
    from tts.edge_tts_provider import EdgeTTSProvider

    provider = EdgeTTSProvider()
    with patch("tts.edge_tts_provider.asyncio.run") as mock_run, \
         patch("tts.edge_tts_provider.edge_tts.Communicate") as mock_comm:
        result = provider.synthesize(
            "Hello",
            "output/tts.mp3",
            VoiceProfile(name="test", voice_name="ja-JP-NanamiNeural"),
        )
        assert result is not None


def test_synthesize_edge_tts() -> None:
    """synthesize_edge_tts が正常に動作すること."""
    from tts.edge_tts_provider import synthesize_edge_tts

    with patch("tts.edge_tts_provider.EdgeTTSProvider") as mock_provider, \
         patch("tts.edge_tts_provider.VoiceProfile") as mock_profile:
        result = synthesize_edge_tts(
            "Hello",
            "output/tts.mp3",
            voice_name="ja-JP-NanamiNeural",
        )
        assert result is not None


def test_add_tts_to_video_replace() -> None:
    """add_tts_to_video (replace モード) が正常に動作すること."""
    from tts.engine import add_tts_to_video

    with patch("tts.engine.subprocess.run") as mock_run:
        result = add_tts_to_video(
            "input.mp4",
            "output/tts.mp3",
            "output/video_with_tts.mp4",
            mix_mode="replace",
        )
        assert result is not None


def test_add_tts_to_video_mix() -> None:
    """add_tts_to_video (mix モード) が正常に動作すること."""
    from tts.engine import add_tts_to_video

    with patch("tts.engine.subprocess.run") as mock_run:
        result = add_tts_to_video(
            "input.mp4",
            "output/tts.mp3",
            "output/video_with_tts.mp4",
            mix_mode="mix",
        )
        assert result is not None


def test_synthesize_voice() -> None:
    """synthesize_voice が正常に動作すること."""
    from tts.engine import synthesize_voice

    with patch("tts.engine.add_tts_to_video") as mock_add, \
         patch("tts.engine.EdgeTTSProvider") as mock_provider, \
         patch("tts.engine.VoiceProfile") as mock_profile:
        mock_add.return_value = "output/video_with_tts.mp4"
        result = synthesize_voice(
            "input.mp4",
            voice_name="ja-JP-NanamiNeural",
        )
        assert result is not None


def test_tts_provider_interface() -> None:
    """TTSProvider のインターフェースが定義されていること."""
    from tts.base import BaseTTSProvider

    class TestProvider(BaseTTSProvider):
        def synthesize(self, text, output_path, voice_profile=None):
            return "output/test.mp3"

    provider = TestProvider()
    result = provider.synthesize("Hello", "output/test.mp3")
    assert result == "output/test.mp3"


def test_voice_profile_metadata() -> None:
    """VoiceProfile の metadata が正しく設定されること."""
    from tts.base import VoiceProfile

    profile = VoiceProfile(
        name="test",
        voice_name="ja-JP-NanamiNeural",
        rate=10.0,
        volume=-5.0,
        pitch=200.0,
        metadata={"key": "value"},
    )
    assert profile.rate == 10.0
    assert profile.volume == -5.0
    assert profile.pitch == 200.0
    assert profile.metadata["key"] == "value"

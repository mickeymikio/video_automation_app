"""字幕生成エンジンのテスト."""

from __future__ import annotations

from unittest.mock import patch, MagicMock


def test_subtitle_entry_to_srt_line() -> None:
    """SubtitleEntry.to_srt_line が正しい SRT 形式を返すこと."""
    from subtitles.base import SubtitleEntry

    entry = SubtitleEntry(index=1, start_time=0.5, end_time=2.3, text="Hello")
    srt_line = entry.to_srt_line()
    assert "00:00:00,500" in srt_line
    assert "00:00:02,300" in srt_line
    assert "Hello" in srt_line


def test_subtitle_data_to_srt() -> None:
    """SubtitleData.to_srt が正しい SRT 形式を返すこと."""
    from subtitles.base import SubtitleEntry, SubtitleData

    entries = [
        SubtitleEntry(index=1, start_time=0.0, end_time=2.0, text="Hello"),
        SubtitleEntry(index=2, start_time=3.0, end_time=5.0, text="World"),
    ]
    data = SubtitleData(entries=entries)
    srt = data.to_srt()
    assert "1" in srt
    assert "Hello" in srt
    assert "2" in srt
    assert "World" in srt


def test_format_timecode() -> None:
    """_format_timecode が正しいタイムコードを返すこと."""
    from subtitles.base import _format_timecode

    assert _format_timecode(0.0) == "00:00:00,000"
    assert _format_timecode(3661.5) == "01:01:01,500"


def test_srt_writer_write() -> None:
    """SRTWriter.write がファイルを作成すること."""
    from subtitles.base import SubtitleEntry, SubtitleData
    from subtitles.srt_writer import SRTWriter

    entries = [SubtitleEntry(index=1, start_time=0.0, end_time=2.0, text="Test")]
    data = SubtitleData(entries=entries)

    writer = SRTWriter()
    output_path = "output/test_subtitles.srt"
    result = writer.write(data, output_path)
    assert result is not None


def test_write_srt_helper() -> None:
    """write_srt ヘルパー関数が正常に動作すること."""
    from subtitles.base import SubtitleEntry, SubtitleData
    from subtitles.srt_writer import write_srt

    entries = [SubtitleEntry(index=1, start_time=0.0, end_time=2.0, text="Test")]
    data = SubtitleData(entries=entries)

    output_path = "output/test_subtitles.srt"
    result = write_srt(data, output_path)
    assert result is not None


def test_whisper_stt_generate() -> None:
    """WhisperSTT.generate が正常に動作すること."""
    from subtitles.whisper_stt import WhisperSTT

    stt = WhisperSTT(model_size="base", language="ja")
    with patch.object(stt, "_fallback_stt") as mock_fallback:
        result = stt.generate("test.mp4")
        assert isinstance(result, SubtitleData)


def test_burn_subtitles() -> None:
    """burn_subtitles が正常に動作すること."""
    from subtitles.engine import burn_subtitles

    with patch("subtitles.engine.subprocess.run") as mock_run:
        result = burn_subtitles(
            "input.mp4",
            "subtitles.srt",
            "output/burned.mp4",
            font_name="NotoSansJP-Regular",
            font_size=24,
        )
        assert result is not None


def test_overlay_subtitles_with_moviepy() -> None:
    """overlay_subtitles_with_moviepy が正常に動作すること."""
    from subtitles.engine import overlay_subtitles_with_moviepy
    from subtitles.base import SubtitleEntry, SubtitleData

    entries = [SubtitleEntry(index=1, start_time=0.0, end_time=2.0, text="Test")]
    data = SubtitleData(entries=entries)

    with patch("subtitles.engine.VideoFileClip") as mock_clip:
        result = overlay_subtitles_with_moviepy(
            "input.mp4",
            data,
            "output/overlayed.mp4",
        )
        assert result is not None


def test_transcribe_video() -> None:
    """transcribe_video が正常に動作すること."""
    from subtitles.engine import transcribe_video

    with patch("subtitles.engine.WhisperSTT") as mock_stt:
        mock_instance = MagicMock()
        mock_instance.generate.return_value = SubtitleData(
            entries=[SubtitleEntry(index=1, start_time=0.0, end_time=2.0, text="Test")]
        )
        mock_stt.return_value = mock_instance

        result = transcribe_video("input.mp4", "output/subtitles.srt")
        assert result is not None


def test_subtitle_data_empty() -> None:
    """空の SubtitleData が正常に動作すること."""
    from subtitles.base import SubtitleData

    data = SubtitleData(entries=[])
    srt = data.to_srt()
    assert isinstance(srt, str)

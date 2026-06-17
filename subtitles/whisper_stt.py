"""Whisper による音声認識 (STT) モジュール."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from subtitles.base import BaseSubtitleGenerator, SubtitleData


class WhisperSTT(BaseSubtitleGenerator):
    """Whisper を使った音声認識エンジン.

    whisper のラッパーとして、音声ファイルからテキストとタイムコードを抽出する.
    """

    def __init__(self, model_size: str = "base", language: str = "ja"):
        self.model_size = model_size
        self.language = language

    def generate(self, audio_path: str | Path) -> SubtitleData:
        """音声ファイルから字幕を生成する.

        Args:
            audio_path: 対象の音声ファイルパス.

        Returns:
            生成された字幕データ.
        """
        try:
            import whisper

            model = whisper.load_model(self.model_size)
            result = model.transcribe(str(audio_path), language=self.language)

            entries = []
            for i, segment in enumerate(result.get("segments", [])):
                entry = SubtitleEntry(
                    index=i + 1,
                    start_time=segment["start"],
                    end_time=segment["end"],
                    text=segment["text"].strip(),
                )
                entries.append(entry)

            return SubtitleData(entries=entries)

        except ImportError:
            # whisper がインストールされていない場合はフォールバック
            print(f"Warning: whisper not installed. Using fallback STT for {audio_path}")
            return self._fallback_stt(audio_path)

    def _fallback_stt(self, audio_path: str | Path) -> SubtitleData:
        """whisper なしでの簡易字幕生成."""
        # 簡易実装: 音声ファイルの長さを推定してダミーの字幕を生成
        from video_engine.analyzer import get_video_metadata

        metadata = get_video_metadata(audio_path)
        duration = metadata.duration if hasattr(metadata, "duration") else 10.0

        entries = [
            SubtitleEntry(index=1, start_time=0.0, end_time=duration, text="[音声]")
        ]
        return SubtitleData(entries=entries)


def transcribe_video(
    video_path: str | Path,
    output_path: str | Path | None = None,
    model_size: str = "base",
    language: str = "ja",
) -> Path:
    """動画ファイルから字幕を生成して出力する.

    Args:
        video_path: 対象の動画ファイルパス.
        output_path: 出力先の SRT ファイルパス (None の場合は自動生成).
        model_size: Whisper モデルサイズ.
        language: 認識言語.

    Returns:
        出力された字幕ファイルの Path.
    """
    stt = WhisperSTT(model_size=model_size, language=language)
    subtitle_data = stt.generate(video_path)

    if output_path is None:
        video_name = Path(video_path).stem
        output_path = f"{video_name}_subtitles.srt"

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(subtitle_data.to_srt(), encoding="utf-8")

    return output_file

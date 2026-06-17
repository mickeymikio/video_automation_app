"""字幕生成の基底クラスとデータ構造."""

from __future__ import annotations

import abc
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path


@dataclass
class SubtitleEntry:
    """1 つの字幕エントリ (タイムコード付き)."""
    index: int
    start_time: float  # 秒単位
    end_time: float   # 秒単位
    text: str

    def to_srt_line(self) -> str:
        """SRT フォーマットに変換する."""
        return (
            f"{self.index}\n"
            f"{_format_timecode(self.start_time)} --> {_format_timecode(self.end_time)}\n"
            f"{self.text}\n"
        )


def _format_timecode(seconds: float) -> str:
    """秒を HH:MM:SS,mmm のタイムコードに変換."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


class SubtitleType(str, Enum):
    """字幕ファイルの種類."""
    SRT = "srt"
    ASS = "ass"


@dataclass
class SubtitleData:
    """字幕データのコンテナ."""
    entries: list[SubtitleEntry] = field(default_factory=list)

    def to_srt(self) -> str:
        """SRT 形式の文字列に変換する."""
        return "\n".join(entry.to_srt_line() for entry in self.entries) + "\n"


class BaseSubtitleGenerator(abc.ABC):
    """字幕ジェネレータの基底クラス."""

    @abc.abstractmethod
    def generate(self, audio_path: str | Path) -> SubtitleData:
        """音声ファイルから字幕を生成する."""
        pass

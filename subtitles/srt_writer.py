"""SRT ファイルの書き出しモジュール."""

from __future__ import annotations

from pathlib import Path

from subtitles.base import SubtitleData


class SRTWriter:
    """SRT 形式の字幕ファイルを書き出すクラス.

    Attributes:
        encoding: 出力エンコーディング (デフォルト: utf-8).
    """

    def __init__(self, encoding: str = "utf-8"):
        self.encoding = encoding

    def write(self, subtitle_data: SubtitleData, output_path: str | Path) -> Path:
        """字幕データを SRT ファイルとして書き出す.

        Args:
            subtitle_data: 出力する字幕データ.
            output_path: 出力先のファイルパス.

        Returns:
            出力されたファイルの Path.
        """
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(subtitle_data.to_srt(), encoding=self.encoding)
        return output_file


def write_srt(
    subtitle_data: SubtitleData,
    output_path: str | Path,
    encoding: str = "utf-8",
) -> Path:
    """SRT ファイルを書き出すヘルパー関数.

    Args:
        subtitle_data: 出力する字幕データ.
        output_path: 出力先のファイルパス.
        encoding: 出力エンコーディング.

    Returns:
        出力されたファイルの Path.
    """
    writer = SRTWriter(encoding=encoding)
    return writer.write(subtitle_data, output_path)

"""字幕焼き込みエンジン — 動画に字幕をオーバーレイする."""

from __future__ import annotations

import subprocess
from pathlib import Path


def burn_subtitles(
    video_path: str | Path,
    subtitle_path: str | Path,
    output_path: str | Path,
    font_name: str = "NotoSansJP-Regular",
    font_size: int = 24,
) -> Path:
    """動画に字幕を焼き込む.

    FFmpeg の subtitles フィルタを使って、SRT ファイルの字幕を動画に焼き込む.

    Args:
        video_path: 入力動画ファイルパス.
        subtitle_path: SRT 形式の字幕ファイルパス.
        output_path: 出力先の動画ファイルパス.
        font_name: フォント名 (FFmpeg がインストールしているフォント).
        font_size: フォントサイズ.

    Returns:
        焼き込み後の動画ファイルの Path.
    """
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i", str(video_path),
            "-vf", f"subtitles={subtitle_path}:fontsdir=.:force_style='Fontname={font_name},FontSize={font_size}'",
            "-c:a", "aac",
            str(output),
        ],
        check=True,
        timeout=300,
    )

    return output


def overlay_subtitles_with_moviepy(
    video_path: str | Path,
    subtitle_data,  # SubtitleData from subtitles.base
    output_path: str | Path,
    font_name: str = "NotoSansJP-Regular",
    font_size: int = 24,
) -> Path:
    """moviepy を使って動画に字幕をオーバーレイする.

    Args:
        video_path: 入力動画ファイルパス.
        subtitle_data: SubtitleData オブジェクト.
        output_path: 出力先の動画ファイルパス.
        font_name: フォント名.
        font_size: フォントサイズ.

    Returns:
        焼き込み後の動画ファイルの Path.
    """
    from moviepy import VideoFileClip, TextClip, CompositeVideoClip

    clip = VideoFileClip(str(video_path))

    # 各字幕エントリをオーバーレイとして追加
    overlays = []
    for entry in subtitle_data.entries:
        text_clip = TextClip(
            str(entry.text),
            font=font_name,
            fontsize=font_size,
            color="white",
            stroke_color="black",
            stroke_width=1,
        )
        text_clip = (
            text_clip.set_start(entry.start_time)
            .set_end(entry.end_time)
            .set_position(("center", "bottom"))
        )
        overlays.append(text_clip)

    final = CompositeVideoClip([clip] + overlays)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    final.write_videofile(str(output), codec="libx264", audio_codec="aac")

    clip.close()
    return output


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
    from subtitles.whisper_stt import WhisperSTT

    stt = WhisperSTT(model_size=model_size, language=language)
    subtitle_data = stt.generate(video_path)

    if output_path is None:
        video_name = Path(video_path).stem
        output_path = f"{video_name}_subtitles.srt"

    from subtitles.srt_writer import write_srt

    return write_srt(subtitle_data, output_path)

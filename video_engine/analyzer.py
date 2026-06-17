"""動画解析エンジン — 入力動画のメタデータを取得・処理する."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class VideoMetadata:
    """動画ファイルのメタデータ."""
    path: str | Path
    duration: float = 0.0
    width: int = 0
    height: int = 0
    fps: float = 30.0
    codec: str = ""
    audio_codec: str = ""
    bitrate: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)


def get_video_metadata(video_path: str | Path) -> VideoMetadata:
    """動画ファイルのメタデータを取得する.

    ffprobe を使って動画の情報を抽出し、VideoMetadata オブジェクトとして返す.

    Args:
        video_path: 解析対象の動画ファイルパス.

    Returns:
        動画のメタデータを含む VideoMetadata オブジェクト.
    """
    path = Path(video_path)
    if not path.exists():
        raise FileNotFoundError(f"動画ファイルが見つかりません: {path}")

    result = subprocess.run(
        [
            "ffprobe",
            "-v", "quiet",
            "-print_format", "json",
            "-show_format",
            "-show_streams",
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )

    data = result.json() if hasattr(result, "json") else {}
    try:
        import json
        data = json.loads(result.stdout)
    except (AttributeError, ValueError):
        pass

    metadata = VideoMetadata(path=path)

    # フォーマット情報から取得
    fmt_info = data.get("format", {})
    metadata.duration = float(fmt_info.get("duration", 0))
    metadata.bitrate = int(fmt_info.get("bit_rate", 0))

    # ビデオストリームを取得
    video_stream = None
    audio_stream = None
    for stream in data.get("streams", []):
        if stream.get("codec_type") == "video" and not video_stream:
            video_stream = stream
        elif stream.get("codec_type") == "audio" and not audio_stream:
            audio_stream = stream

    # ビデオ情報
    if video_stream:
        metadata.width = int(video_stream.get("width", 0))
        metadata.height = int(video_stream.get("height", 0))
        r_frame_rate = video_stream.get("r_frame_rate", "30/1")
        num, den = map(int, r_frame_rate.split("/"))
        metadata.fps = num / den if den else 30.0
        metadata.codec = video_stream.get("codec_name", "")

    # オーディオ情報
    if audio_stream:
        metadata.audio_codec = audio_stream.get("codec_name", "")

    return metadata


def analyze_video(video_path: str | Path) -> VideoMetadata:
    """動画解析のエイリアス関数."""
    return get_video_metadata(video_path)


def validate_video(video_path: str | Path) -> bool:
    """動画ファイルが有効かどうかを検証する.

    Args:
        video_path: 検証対象の動画ファイルパス.

    Returns:
        動画ファイルが有効な場合は True, それ以外は False.
    """
    try:
        metadata = get_video_metadata(video_path)
        return metadata.duration > 0 and (metadata.width > 0 or metadata.height > 0)
    except Exception:
        return False


def convert_codec(
    input_path: str | Path,
    output_path: str | Path,
    codec: str = "libx264",
    audio_codec: str = "aac",
) -> Path:
    """動画のコーデックを変換する.

    Args:
        input_path: 入力動画ファイルパス.
        output_path: 出力動画ファイルパス.
        codec: ビデオコーデック (デフォルト: libx264).
        audio_codec: オーディオコーデック (デフォルト: aac).

    Returns:
        変換後の動画ファイルの Path.
    """
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i", str(input_path),
            "-c:v", codec,
            "-c:a", audio_codec,
            str(output),
        ],
        check=True,
        timeout=300,
    )

    return output


def get_video_info(video_path: str | Path) -> dict[str, Any]:
    """動画の情報を辞書として取得する.

    Args:
        video_path: 対象の動画ファイルパス.

    Returns:
        メタデータを辞書に変換した結果.
    """
    metadata = get_video_metadata(video_path)
    return {
        "path": str(metadata.path),
        "duration": metadata.duration,
        "width": metadata.width,
        "height": metadata.height,
        "fps": metadata.fps,
        "codec": metadata.codec,
        "audio_codec": metadata.audio_codec,
        "bitrate": metadata.bitrate,
    }

"""TTS 出力の動画への組み込みエンジン."""

from __future__ import annotations

import subprocess
from pathlib import Path


def add_tts_to_video(
    video_path: str | Path,
    tts_audio_path: str | Path,
    output_path: str | Path,
    mix_mode: str = "replace",  # "replace" or "mix"
) -> Path:
    """TTS 音声を動画に組み込む.

    Args:
        video_path: 入力動画ファイルパス.
        tts_audio_path: TTS で生成した音声ファイルパス.
        output_path: 出力先の動画ファイルパス.
        mix_mode: ミキシングモード ("replace" or "mix").

    Returns:
        TTS 音声を組み込んだ動画ファイルの Path.
    """
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    if mix_mode == "replace":
        # 既存音声を削除して TTS 音声に置き換え
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i", str(video_path),
                "-i", str(tts_audio_path),
                "-map", "0:v:0",
                "-map", "1:a:0",
                "-c:v", "copy",
                "-c:a", "aac",
                str(output),
            ],
            check=True,
            timeout=300,
        )
    else:
        # 既存音声と TTS 音声をミキシング
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i", str(video_path),
                "-i", str(tts_audio_path),
                "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=longest",
                "-c:v", "copy",
                "-c:a", "aac",
                str(output),
            ],
            check=True,
            timeout=300,
        )

    return output


def synthesize_voice(
    video_path: str | Path,
    voice_name: str = "ja-JP-NanamiNeural",
) -> Path:
    """動画に TTS 音声を合成する.

    Args:
        video_path: 対象の動画ファイルパス.
        voice_name: 使用する音声名.

    Returns:
        TTS 音声を組み込んだ動画ファイルの Path.
    """
    from tts.edge_tts_provider import EdgeTTSProvider, VoiceProfile

    provider = EdgeTTSProvider()
    profile = VoiceProfile(name=voice_name, voice_name=voice_name)

    # 簡易実装: テキストを指定して音声合成 → 動画に組み込み
    temp_audio = Path("output/tts_temp.mp3")
    tts_output = provider.synthesize("音声合成", temp_audio, profile)

    return add_tts_to_video(video_path, tts_output, "output/video_with_tts.mp4")

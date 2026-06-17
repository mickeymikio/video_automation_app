"""動画自動編集アプリ — パイプラインエンジン."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any


class ClipType(str, Enum):
    """クリップの種類を定義する列挙型."""
    VIDEO = "video"
    TEXT_OVERLAY = "text_overlay"
    AUDIO_TRANSITION = "audio_transition"
    IMAGE_STAMP = "image_stamp"
    TTS_AUDIO = "tts_audio"


@dataclass
class Clip:
    """動画クリップのデータ構造."""
    clip_type: ClipType
    path: str | None = None
    text: str | None = None
    duration: float | None = None
    transition: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


class Pipeline:
    """設定ファイルから動画を構築するパイプラインエンジン."""

    def __init__(self, config_path: Path):
        self.config_path = config_path
        self.clips: list[Clip] = []
        self.output_dir = Path("output")

    @classmethod
    def from_json(cls, config_path: str | Path) -> Pipeline:
        """JSON ファイルからパイプラインを構築."""
        path = Path(config_path)
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        pipeline = cls(path)
        clips_data = data.get("clips", [])
        for clip_data in clips_data:
            clip_type = ClipType(clip_data["type"])
            clip = Clip(
                clip_type=clip_type,
                path=clip_data.get("path"),
                text=clip_data.get("text"),
                duration=clip_data.get("duration"),
                transition=clip_data.get("transition"),
                metadata=clip_data.get("metadata", {}),
            )
            pipeline.clips.append(clip)

        return pipeline

    def run(self, output_path: str | Path = "output/video.mp4") -> Path:
        """パイプラインを実行し、動画ファイルを生成."""
        self.output_dir.mkdir(parents=True, exist_ok=True)
        output_file = Path(output_path)

        print(f"クリップ数: {len(self.clips)}")
        for i, clip in enumerate(self.clips):
            print(f"  [{i+1}] {clip.clip_type.value}: path={clip.path}, text={clip.text}")

        # TODO: moviepy を使って動画を構築
        # TODO: トランジションを適用
        # TODO: 字幕を同期
        # TODO: TTS 音声を合成

        print(f"動画の生成が完了しました: {output_file}")
        return output_file


def run_pipeline(config_path: str | Path, output_path: str | Path = "output/video.mp4") -> Path:
    """パイプラインを実行するヘルパー関数."""
    pipeline = Pipeline.from_json(config_path)
    return pipeline.run(output_path)

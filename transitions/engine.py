"""動画自動編集アプリ — トランジションエンジン."""

from __future__ import annotations

import abc
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any


class TransitionType(str, Enum):
    """トランジションの種類を定義する列挙型."""
    FADE = "fade"
    CROSS_FADE = "crossFade"
    SLIDE_LEFT_RIGHT = "slideLeftRight"
    ZOOM_IN = "zoomIn"
    ZOOM_OUT = "zoomOut"


@dataclass
class TransitionConfig:
    """トランジションの設定."""
    duration: float = 1.0
    opacity_start: float = 0.0
    opacity_end: float = 1.0
    direction: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


class BaseTransition(abc.ABC):
    """トランジションの基底クラス."""

    def __init__(self, config: TransitionConfig | None = None):
        self.config = config or TransitionConfig()

    @property
    @abc.abstractmethod
    def transition_type(self) -> TransitionType:
        pass

    @abc.abstractmethod
    def apply(
        self,
        clip1_path: str | Path,
        clip2_path: str | Path,
        output_path: str | Path,
    ) -> Path:
        """2つのクリップ間にトランジションを適用."""
        pass


class FadeTransition(BaseTransition):
    """フェードイン/アウトのトランジション."""

    @property
    def transition_type(self) -> TransitionType:
        return TransitionType.FADE

    def apply(
        self,
        clip1_path: str | Path,
        clip2_path: str | Path,
        output_path: str | Path,
    ) -> Path:
        """moviepy を使ってフェードトランジションを適用."""
        from moviepy import CompositeVideoClip, concatenate_videoclips

        # TODO: moviepy で実装
        print(f"Fade transition: {clip1_path} → {clip2_path}")
        return Path(output_path)


class CrossFadeTransition(BaseTransition):
    """クロスフェードのトランジション."""

    @property
    def transition_type(self) -> TransitionType:
        return TransitionType.CROSS_FADE

    def apply(
        self,
        clip1_path: str | Path,
        clip2_path: str | Path,
        output_path: str | Path,
    ) -> Path:
        """moviepy を使ってクロスフェードを適用."""
        from moviepy import CompositeVideoClip

        # TODO: moviepy で実装
        print(f"CrossFade transition: {clip1_path} → {clip2_path}")
        return Path(output_path)


class SlideTransition(BaseTransition):
    """スライドトランジション（左右）."""

    @property
    def transition_type(self) -> TransitionType:
        return TransitionType.SLIDE_LEFT_RIGHT

    def apply(
        self,
        clip1_path: str | Path,
        clip2_path: str | Path,
        output_path: str | Path,
    ) -> Path:
        """moviepy を使ってスライドトランジションを適用."""
        from moviepy import CompositeVideoClip

        # TODO: moviepy で実装
        print(f"Slide transition ({self.config.direction}): {clip1_path} → {clip2_path}")
        return Path(output_path)


class ZoomTransition(BaseTransition):
    """ズームイン/アウトのトランジション."""

    @property
    def transition_type(self) -> TransitionType:
        if self.config.metadata.get("direction") == "out":
            return TransitionType.ZOOM_OUT
        return TransitionType.ZOOM_IN

    def apply(
        self,
        clip1_path: str | Path,
        clip2_path: str | Path,
        output_path: str | Path,
    ) -> Path:
        """moviepy を使ってズームトランジションを適用."""
        from moviepy import CompositeVideoClip

        # TODO: moviepy で実装
        print(f"Zoom transition ({self.transition_type.value}): {clip1_path} → {clip2_path}")
        return Path(output_path)


def get_transition(transition_type: TransitionType, config: TransitionConfig | None = None) -> BaseTransition:
    """トランジションの種類に応じてインスタンスを生成."""
    transitions = {
        TransitionType.FADE: FadeTransition(config),
        TransitionType.CROSS_FADE: CrossFadeTransition(config),
        TransitionType.SLIDE_LEFT_RIGHT: SlideTransition(config),
        TransitionType.ZOOM_IN: ZoomTransition(config),
        TransitionType.ZOOM_OUT: ZoomTransition({**config, "direction": "out"} if config else None),
    }
    return transitions[transition_type]

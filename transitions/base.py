"""動画自動編集アプリ — トランジションの基底クラス."""

from __future__ import annotations

import abc
from dataclasses import dataclass, field
from enum import Enum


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

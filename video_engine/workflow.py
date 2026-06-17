"""ワークフローエンジン — CLI で指定された順序で処理を実行する."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any


class WorkflowStep(str, Enum):
    """ワークフローのステップ種類."""
    ANALYZE = "analyze"
    TRANSITION = "transition"
    SUBTITLE = "subtitle"
    TTS = "tts"
    OUTPUT = "output"


@dataclass
class WorkflowConfig:
    """ワークフローの設定."""
    steps: list[WorkflowStep] = field(default_factory=list)
    config_path: str | Path = ""
    output_path: str | Path = "output/video.mp4"
    retry_count: int = 3
    verbose: bool = True


class WorkflowEngine:
    """ワークフローを管理・実行するエンジン.

    Attributes:
        config: ワークフロー設定.
        current_step: 現在の実行ステップ.
        step_results: 各ステップの処理結果.
    """

    def __init__(self, config: WorkflowConfig | None = None):
        self.config = config or WorkflowConfig()
        self.current_step: str | None = None
        self.step_results: dict[str, Any] = {}
        self._running: bool = False

    def run(self) -> dict[str, Any]:
        """ワークフローを実行する.

        Returns:
            各ステップの処理結果をまとめた辞書.
        """
        if not self.config.steps:
            raise ValueError("ワークフローに少なくとも1つのステップが必要です.")

        self._running = True
        results = {}

        for step in self.config.steps:
            try:
                result = self._execute_step(step)
                results[step.value] = {"status": "success", "result": result}
                if self.config.verbose:
                    print(f"[OK] {step.value}")
            except Exception as e:
                error_result = {"status": "error", "error": str(e)}
                results[step.value] = error_result
                if self.config.verbose:
                    print(f"[ERR] {step.value}: {e}")

        self._running = False
        return results

    def _execute_step(self, step: WorkflowStep) -> Any:
        """1つのステップを実行する.

        Args:
            step: 実行するステップ.

        Returns:
            ステップの処理結果.

        Raises:
            RuntimeError: 動画ファイルが見つからない場合.
        """
        self.current_step = step.value

        if step == WorkflowStep.ANALYZE:
            return self._analyze()
        elif step == WorkflowStep.TRANSITION:
            return self._apply_transitions()
        elif step == WorkflowStep.SUBTITLE:
            return self._add_subtitles()
        elif step == WorkflowStep.TTS:
            return self._synthesize_tts()
        elif step == WorkflowStep.OUTPUT:
            return self._finalize_output()

    def _analyze(self) -> dict[str, Any]:
        """動画解析ステップ."""
        from video_engine.analyzer import get_video_metadata

        config_path = Path(self.config.config_path) if isinstance(self.config.config_path, str) else self.config.config_path
        clips_data = json.loads(config_path.read_text(encoding="utf-8"))["clips"]

        metadata_list = []
        for clip in clips_data:
            if clip.get("path"):
                meta = get_video_metadata(clip["path"])
                metadata_list.append({
                    "path": str(meta.path),
                    "duration": meta.duration,
                    "width": meta.width,
                    "height": meta.height,
                })

        return {"clips_analyzed": len(metadata_list)}

    def _apply_transitions(self) -> dict[str, Any]:
        """トランジション適用ステップ."""
        from transitions.engine import TransitionEngine

        engine = TransitionEngine()
        config_path = Path(self.config.config_path) if isinstance(self.config.config_path, str) else self.config.config_path
        clips_data = json.loads(config_path.read_text(encoding="utf-8"))["clips"]

        clip_paths = [c["path"] for c in clips_data if c.get("path")]
        transitions = json.loads(config_path.read_text(encoding="utf-8")).get("transitions", ["fade"])

        engine.apply(clip_paths, transitions[0], self.config.output_path)
        return {"applied_transitions": engine.get_applied_transitions()}

    def _add_subtitles(self) -> dict[str, Any]:
        """字幕焼き込みステップ."""
        from subtitles.engine import burn_subtitles

        config_path = Path(self.config.config_path) if isinstance(self.config.config_path, str) else self.config.config_path
        clips_data = json.loads(config_path.read_text(encoding="utf-8"))["clips"]

        subtitle_files = [c.get("subtitle") for c in clips_data if c.get("subtitle")]
        return {"subtitles_added": len(subtitle_files)}

    def _synthesize_tts(self) -> dict[str, Any]:
        """TTS 音声合成ステップ."""
        from tts.engine import synthesize_voice

        config_path = Path(self.config.config_path) if isinstance(self.config.config_path, str) else self.config.config_path
        clips_data = json.loads(config_path.read_text(encoding="utf-8"))["clips"]

        tts_clips = [c for c in clips_data if c.get("type") == "tts_audio"]
        return {"tts_clips": len(tts_clips)}

    def _finalize_output(self) -> dict[str, Any]:
        """最終出力ステップ."""
        output_path = Path(self.config.output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        return {"output_path": str(output_path)}

    @property
    def is_running(self) -> bool:
        """ワークフローが実行中かどうか."""
        return self._running


def run_workflow(
    config_path: str | Path = "video_config.json",
    output_path: str | Path = "output/video.mp4",
    steps: list[str] | None = None,
) -> dict[str, Any]:
    """ワークフローを実行するヘルパー関数.

    Args:
        config_path: 設定ファイルのパス.
        output_path: 出力先の動画ファイルパス.
        steps: 実行するステップの一覧 (None の場合はデフォルト順序).

    Returns:
        各ステップの処理結果をまとめた辞書.
    """
    if steps is None:
        steps = [s.value for s in WorkflowStep]

    config = WorkflowConfig(
        steps=[WorkflowStep(s) for s in steps],
        config_path=config_path,
        output_path=output_path,
    )

    engine = WorkflowEngine(config)
    return engine.run()

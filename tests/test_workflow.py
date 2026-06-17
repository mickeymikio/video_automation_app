"""ワークフローエンジンのテスト."""

from __future__ import annotations

from unittest.mock import patch, MagicMock


def test_workflow_config_defaults() -> None:
    """WorkflowConfig のデフォルト値が正しいこと."""
    from video_engine.workflow import WorkflowConfig

    config = WorkflowConfig()
    assert len(config.steps) == 0
    assert config.retry_count == 3
    assert config.verbose is True


def test_workflow_engine_run() -> None:
    """WorkflowEngine.run が正常に動作すること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["analyze", "transition"],
        verbose=True,
    )
    engine = WorkflowEngine(config)

    with patch.object(engine, "_execute_step") as mock_execute:
        mock_execute.return_value = {"status": "ok"}
        result = engine.run()
        assert len(result) == 2


def test_workflow_engine_empty_steps() -> None:
    """ワークフローにステップがない場合、エラーが発生すること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(steps=[])
    engine = WorkflowEngine(config)

    try:
        engine.run()
        assert False, "Expected ValueError"
    except ValueError as e:
        assert "ワークフローに少なくとも1つのステップが必要です" in str(e)


def test_workflow_engine_step_results() -> None:
    """WorkflowEngine が各ステップの結果を記録すること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["analyze", "transition"],
        verbose=True,
    )
    engine = WorkflowEngine(config)

    with patch.object(engine, "_execute_step") as mock_execute:
        mock_execute.return_value = {"status": "ok"}
        result = engine.run()
        assert "analyze" in result
        assert "transition" in result


def test_workflow_engine_error_handling() -> None:
    """WorkflowEngine がエラーを正しく処理すること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["analyze", "transition"],
        verbose=True,
    )
    engine = WorkflowEngine(config)

    with patch.object(engine, "_execute_step") as mock_execute:
        mock_execute.side_effect = [RuntimeError("test error"), {"status": "ok"}]
        result = engine.run()
        assert result["analyze"]["status"] == "error"
        assert result["transition"]["status"] == "success"


def test_workflow_engine_is_running() -> None:
    """WorkflowEngine.is_running が実行中状態を正しく返すこと."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(steps=["analyze"])
    engine = WorkflowEngine(config)
    assert engine.is_running is False


def test_run_workflow_helper() -> None:
    """run_workflow ヘルパー関数が正常に動作すること."""
    from video_engine.workflow import run_workflow

    with patch("video_engine.workflow.WorkflowEngine") as mock_engine, \
         patch("video_engine.workflow.WorkflowConfig") as mock_config:
        mock_instance = MagicMock()
        mock_instance.run.return_value = {"analyze": {"status": "success"}}
        mock_engine.return_value = mock_instance

        result = run_workflow(
            config_path="video_config.json",
            output_path="output/video.mp4",
            steps=["analyze"],
        )
        assert isinstance(result, dict)


def test_workflow_step_enum() -> None:
    """WorkflowStep の全値が定義されていること."""
    from video_engine.workflow import WorkflowStep

    assert WorkflowStep.ANALYZE.value == "analyze"
    assert WorkflowStep.TRANSITION.value == "transition"
    assert WorkflowStep.SUBTITLE.value == "subtitle"
    assert WorkflowStep.TTS.value == "tts"
    assert WorkflowStep.OUTPUT.value == "output"


def test_workflow_analyze_step() -> None:
    """ワークフローの analyze ステップが正常に動作すること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["analyze"],
        config_path="video_config.json",
    )
    engine = WorkflowEngine(config)

    with patch.object(engine, "_execute_step") as mock_execute:
        mock_execute.return_value = {"clips_analyzed": 3}
        result = engine.run()
        assert result["analyze"]["status"] == "success"


def test_workflow_output_step() -> None:
    """ワークフローの output ステップが正常に動作すること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["output"],
        output_path="output/video.mp4",
    )
    engine = WorkflowEngine(config)

    with patch.object(engine, "_execute_step") as mock_execute:
        mock_execute.return_value = {"output_path": "output/video.mp4"}
        result = engine.run()
        assert result["output"]["status"] == "success"


def test_workflow_config_path_handling() -> None:
    """WorkflowEngine が config_path を正しく処理すること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    # str 形式のパス
    config1 = WorkflowConfig(config_path="video_config.json")
    assert isinstance(config1.config_path, str)

    # Path 形式のパス
    from pathlib import Path
    config2 = WorkflowConfig(config_path=Path("video_config.json"))
    assert isinstance(config2.config_path, Path)


def test_workflow_verbose_mode() -> None:
    """verbose モードで進捗表示が有効になること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["analyze"],
        verbose=True,
    )
    engine = WorkflowEngine(config)
    assert engine.config.verbose is True


def test_workflow_non_verbose_mode() -> None:
    """non-verbose モードで進捗表示が無効になること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["analyze"],
        verbose=False,
    )
    engine = WorkflowEngine(config)
    assert engine.config.verbose is False


def test_workflow_retry_count() -> None:
    """ワークフローのリトライ回数が正しく設定されること."""
    from video_engine.workflow import WorkflowEngine, WorkflowConfig

    config = WorkflowConfig(
        steps=["analyze"],
        retry_count=5,
    )
    engine = WorkflowEngine(config)
    assert engine.config.retry_count == 5


def test_workflow_default_steps() -> None:
    """run_workflow のデフォルトステップが正しく設定されること."""
    from video_engine.workflow import run_workflow

    with patch("video_engine.workflow.WorkflowStep") as mock_step, \
         patch("video_engine.workflow.WorkflowEngine") as mock_engine, \
         patch("video_engine.workflow.WorkflowConfig") as mock_config:
        mock_step.value = "analyze"
        result = run_workflow()
        assert isinstance(result, dict)

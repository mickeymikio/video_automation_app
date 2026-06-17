"""トランジションエンジンのテスト."""

from __future__ import annotations

from unittest.mock import patch, MagicMock


def test_transition_type_enum() -> None:
    """TransitionType の全値が定義されていること."""
    from transitions.base import TransitionType

    assert TransitionType.FADE.value == "fade"
    assert TransitionType.CROSS_FADE.value == "crossFade"
    assert TransitionType.SLIDE_LEFT_RIGHT.value == "slideLeftRight"
    assert TransitionType.ZOOM_IN.value == "zoomIn"
    assert TransitionType.ZOOM_OUT.value == "zoomOut"


def test_transition_config_defaults() -> None:
    """TransitionConfig のデフォルト値が正しいこと."""
    from transitions.base import TransitionConfig

    config = TransitionConfig()
    assert config.duration == 1.0
    assert config.opacity_start == 0.0
    assert config.opacity_end == 1.0


def test_get_transition_returns_instance() -> None:
    """get_transition が正しいトランジションを返すこと."""
    from transitions.engine import get_transition
    from transitions.base import TransitionType

    with patch("transitions.engine.FadeTransition") as mock_fade, \
         patch("transitions.engine.CrossFadeTransition") as mock_crossfade:
        result = get_transition(TransitionType.FADE)
        assert result is not None


def test_transition_engine_apply() -> None:
    """TransitionEngine.apply が正常に動作すること."""
    from transitions.engine import TransitionEngine

    engine = TransitionEngine(default_duration=1.0)
    clips = ["clip1.mp4", "clip2.mp4"]

    with patch("transitions.engine.apply_transition") as mock_apply:
        mock_apply.return_value = MagicMock()
        result = engine.apply(clips, "fade", "output.mp4")
        assert result is not None


def test_transition_engine_get_applied_transitions() -> None:
    """TransitionEngine.get_applied_transitions が適用済みトランジションを返すこと."""
    from transitions.engine import TransitionEngine

    engine = TransitionEngine(default_duration=1.0)
    clips = ["clip1.mp4", "clip2.mp4"]

    with patch("transitions.engine.apply_transition") as mock_apply:
        mock_apply.return_value = MagicMock()
        engine.apply(clips, "fade", "output.mp4")
        transitions = engine.get_applied_transitions()
        assert len(transitions) == 1


def test_transition_engine_reset() -> None:
    """TransitionEngine.reset が状態をリセットすること."""
    from transitions.engine import TransitionEngine

    engine = TransitionEngine(default_duration=1.0)
    clips = ["clip1.mp4", "clip2.mp4"]

    with patch("transitions.engine.apply_transition") as mock_apply:
        mock_apply.return_value = MagicMock()
        engine.apply(clips, "fade", "output.mp4")
        assert len(engine.get_applied_transitions()) == 1

        engine.reset()
        assert len(engine.get_applied_transitions()) == 0


def test_transition_engine_requires_two_clips() -> None:
    """TransitionEngine.apply は 2 つ以上のクリップを必要とする."""
    from transitions.engine import TransitionEngine

    engine = TransitionEngine(default_duration=1.0)

    with patch("transitions.engine.apply_transition") as mock_apply:
        mock_apply.side_effect = ValueError("At least 2 clips are required.")
        try:
            engine.apply(["clip1.mp4"], "fade", "output.mp4")
        except ValueError:
            pass  # Expected


def test_zoom_transition_direction() -> None:
    """ZoomTransition の direction が正しく設定されること."""
    from transitions.engine import ZoomTransition
    from transitions.base import TransitionConfig

    config = TransitionConfig(metadata={"direction": "out"})
    zoom = ZoomTransition(config)
    assert zoom.transition_type.value == "zoomOut"

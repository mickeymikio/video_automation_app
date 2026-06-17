"""ログ出力の設定 — 構造化されたログを出力する."""

from __future__ import annotations

import logging
import sys


def setup_logging(
    level: int = logging.INFO,
    verbose: bool = False,
) -> None:
    """ログ設定を初期化する.

    Args:
        level: ログレベル (デフォルト: INFO).
        verbose: 詳細出力を有効にするかどうか.
    """
    if verbose:
        level = logging.DEBUG

    # ルートロガーの設定
    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    # コンソールハンドラ
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)

    # フォーマット
    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    console_handler.setFormatter(formatter)

    root_logger.addHandler(console_handler)


def get_logger(name: str) -> logging.Logger:
    """指定された名前のロガーを取得する.

    Args:
        name: ロガーの名前 (モジュールパス).

    Returns:
        設定済みの Logger オブジェクト.
    """
    return logging.getLogger(f"video_automation_app.{name}")


def log_video_analysis(
    video_path: str,
    duration: float,
    width: int,
    height: int,
    fps: float,
) -> None:
    """動画解析の結果をログに出力する.

    Args:
        video_path: 動画ファイルパス.
        duration: 動画の長さ (秒).
        width: 横幅.
        height: 高さ.
        fps: フレームレート.
    """
    logger = get_logger("analyzer")
    logger.info(
        "動画解析完了: path=%s, duration=%.2fs, resolution=%dx%d, fps=%.1f",
        video_path, duration, width, height, fps,
    )


def log_transition_applied(
    transition_type: str,
    clip_count: int,
) -> None:
    """トランジション適用の結果をログに出力する.

    Args:
        transition_type: 適用したトランジションの種類.
        clip_count: クリップの数.
    """
    logger = get_logger("transitions")
    logger.info(
        "トランジション適用完了: type=%s, clips=%d",
        transition_type, clip_count,
    )


def log_subtitle_generated(
    subtitle_path: str,
    entry_count: int,
) -> None:
    """字幕生成の結果をログに出力する.

    Args:
        subtitle_path: 生成された字幕ファイルパス.
        entry_count: エントリ数.
    """
    logger = get_logger("subtitles")
    logger.info(
        "字幕生成完了: path=%s, entries=%d",
        subtitle_path, entry_count,
    )


def log_tts_synthesized(
    tts_path: str,
    text_length: int,
) -> None:
    """TTS 音声合成の結果をログに出力する.

    Args:
        tts_path: 生成された音声ファイルパス.
        text_length: テキストの長さ.
    """
    logger = get_logger("tts")
    logger.info(
        "TTS 音声合成完了: path=%s, text_length=%d",
        tts_path, text_length,
    )


def log_workflow_complete(
    steps_completed: int,
    total_steps: int,
) -> None:
    """ワークフロー完了の結果をログに出力する.

    Args:
        steps_completed: 完了したステップ数.
        total_steps: 総ステップ数.
    """
    logger = get_logger("workflow")
    logger.info(
        "ワークフロー完了: completed=%d/%d",
        steps_completed, total_steps,
    )

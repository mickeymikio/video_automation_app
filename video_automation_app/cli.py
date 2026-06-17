"""CLI パラメータの改善 — 柔軟なオプションとバリデーション."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def create_parser() -> argparse.ArgumentParser:
    """CLI のパーサーを作成する.

    Returns:
        設定された ArgumentParser.
    """
    parser = argparse.ArgumentParser(
        prog="video",
        description="動画自動編集アプリ — テキスト指示でトランジション・字幕・音声合成を自動化する CLI ツール",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""サブコマンド:
  analyze     動画のメタデータを解析
  transition  トランジションを適用
  subtitle    字幕を生成・焼き込み
  tts         TTS 音声を合成
  workflow    ワークフローを実行

例:
  video analyze input.mp4 --verbose
  video transition clip1.mp4 clip2.mp4 --type fade
  video subtitle input.mp4 --burn
  video tts "こんにちは" --voice ja-JP-NanamiNeural
  video workflow --config video_config.json""",
    )

    parser.add_argument(
        "-v", "--verbose", action="store_true", dest="verbose",
        help="詳細出力を有効にする",
    )
    parser.add_argument(
        "-q", "--quiet", action="store_true", dest="quiet",
        help="エラーのみを表示する",
    )

    subparsers = parser.add_subparsers(dest="command")

    # analyze サブコマンド
    analyze_parser = subparsers.add_parser("analyze", help="動画のメタデータを解析")
    analyze_parser.add_argument("video_path", help="対象の動画ファイルパス")
    analyze_parser.add_argument("-v", "--verbose", action="store_true", help="詳細出力")

    # transition サブコマンド
    transition_parser = subparsers.add_parser("transition", help="トランジションを適用")
    transition_parser.add_argument("video_path", nargs="+", help="対象の動画ファイルパス (複数可)")
    transition_parser.add_argument("-t", "--type", dest="type", default="fade", choices=["fade", "crossFade"], help="トランジションの種類")
    transition_parser.add_argument("-d", "--duration", type=float, default=1.0, help="トランジションの長さ (秒)")

    # subtitle サブコマンド
    subtitle_parser = subparsers.add_parser("subtitle", help="字幕を生成・焼き込み")
    subtitle_parser.add_argument("video_path", help="対象の動画ファイルパス")
    subtitle_parser.add_argument("-o", "--output", default=None, help="出力先の SRT ファイルパス")
    subtitle_parser.add_argument("--burn", action="store_true", help="字幕を動画に焼き込む")

    # tts サブコマンド
    tts_parser = subparsers.add_parser("tts", help="TTS 音声を合成")
    tts_parser.add_argument("text", help="合成対象のテキスト")
    tts_parser.add_argument("-o", "--output", default=None, help="出力先の音声ファイルパス")
    tts_parser.add_argument("--voice", default="ja-JP-NanamiNeural", help="使用する音声名")

    # workflow サブコマンド
    workflow_parser = subparsers.add_parser("workflow", help="ワークフローを実行")
    workflow_parser.add_argument("-c", "--config", default="video_config.json", help="設定ファイルのパス")
    workflow_parser.add_argument("-o", "--output", default="output/video.mp4", help="出力先の動画ファイルパス")

    return parser


def validate_video_path(path: str) -> Path:
    """動画ファイルパスを検証する.

    Args:
        path: 検証対象のパス.

    Returns:
        検証済みの Path オブジェクト.

    Raises:
        FileNotFoundError: ファイルが存在しない場合.
    """
    video_path = Path(path)
    if not video_path.exists():
        raise FileNotFoundError(f"動画ファイルが見つかりません: {path}")
    return video_path


def validate_output_dir(output_path: str | Path) -> Path:
    """出力ディレクトリを検証し、存在しない場合は作成する.

    Args:
        output_path: 出力先のパス.

    Returns:
        検証済みの Path オブジェクト.
    """
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def parse_transition_type(type_str: str) -> str:
    """トランジションの種類をパースする.

    Args:
        type_str: トランジションの文字列 (例: "fade", "crossFade").

    Returns:
        正規化されたトランジション名.
    """
    mapping = {
        "fade": "fade",
        "crossfade": "crossFade",
        "cross_fade": "crossFade",
        "slide": "slideLeftRight",
        "zoom_in": "zoomIn",
        "zoom_out": "zoomOut",
    }
    return mapping.get(type_str.lower(), type_str)


def parse_voice_name(voice: str) -> str:
    """音声名を正規化する.

    Args:
        voice: 入力された音声名.

    Returns:
        正規化された音声名.
    """
    # 日本語音声のデフォルト値
    if voice == "nanami":
        return "ja-JP-NanamiNeural"
    elif voice == "aoi":
        return "ja-JP-AoiNeural"
    elif voice == "guy":
        return "en-US-GuyNeural"
    return voice


def run(argv: list[str] | None = None) -> int:
    """CLI を実行する.

    Args:
        argv: コマンドライン引数 (None の場合は sys.argv[1:] を使用).

    Returns:
        終了コード (0=成功, 1=エラー).
    """
    parser = create_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    try:
        if args.command == "analyze":
            from video_engine.analyzer import get_video_metadata
            validate_video_path(args.video_path)
            metadata = get_video_metadata(args.video_path)
            print(f"Path: {metadata.path}")
            print(f"Duration: {metadata.duration:.2f}s")
            print(f"Resolution: {metadata.width}x{metadata.height}")
            print(f"FPS: {metadata.fps}")
            return 0

        elif args.command == "transition":
            from transitions.engine import TransitionEngine
            engine = TransitionEngine(default_duration=args.duration)
            engine.apply(args.video_path, parse_transition_type(args.type), "output/transitioned.mp4")
            print(f"トランジション ({args.type}) を適用しました。")
            return 0

        elif args.command == "subtitle":
            from subtitles.engine import transcribe_video, burn_subtitles
            validate_video_path(args.video_path)
            output = transcribe_video(args.video_path, args.output)
            if args.burn:
                burn_subtitles(args.video_path, str(output), "output/burned.mp4")
                print("字幕を焼き込みました。")
            else:
                print(f"SRT ファイルを出力しました: {output}")
            return 0

        elif args.command == "tts":
            from tts.engine import synthesize_voice
            voice = parse_voice_name(args.voice)
            output = synthesize_voice(args.text, voice_name=voice)
            print(f"音声を合成しました: {output}")
            return 0

        elif args.command == "workflow":
            from video_engine.workflow import run_workflow
            validate_output_dir(args.output)
            result = run_workflow(config_path=args.config, output_path=args.output)
            for step, status in result.items():
                print(f"{step}: {status['status']}")
            return 0

        else:
            parser.print_help()
            return 1

    except FileNotFoundError as e:
        if args.verbose:
            print(f"エラー: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        if args.verbose:
            import traceback
            traceback.print_exc()
        print(f"エラー: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(run())

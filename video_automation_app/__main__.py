"""動画自動編集アプリの CLI エントリポイント."""

from __future__ import annotations

import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    """CLI のメインエントリポイント.

    Args:
        argv: コマンドライン引数 (None の場合は sys.argv[1:] を使用).

    Returns:
        終了コード (0=成功, 1=エラー).
    """
    parser = argparse.ArgumentParser(
        prog="video",
        description="動画自動編集アプリ — テキスト指示でトランジション・字幕・音声合成を自動化する CLI ツール",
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

    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    # サブコマンドの実行
    if args.command == "analyze":
        from video_engine.analyzer import get_video_metadata
        metadata = get_video_metadata(args.video_path)
        print(f"Path: {metadata.path}")
        print(f"Duration: {metadata.duration:.2f}s")
        print(f"Resolution: {metadata.width}x{metadata.height}")
        print(f"FPS: {metadata.fps}")
        return 0

    elif args.command == "transition":
        from transitions.engine import TransitionEngine
        engine = TransitionEngine(default_duration=args.duration)
        engine.apply(args.video_path, args.type, "output/transitioned.mp4")
        print(f"トランジション ({args.type}) を適用しました。")
        return 0

    elif args.command == "subtitle":
        from subtitles.engine import transcribe_video, burn_subtitles
        output = transcribe_video(args.video_path, args.output)
        if args.burn:
            burn_subtitles(args.video_path, str(output), "output/burned.mp4")
            print("字幕を焼き込みました。")
        else:
            print(f"SRT ファイルを出力しました: {output}")
        return 0

    elif args.command == "tts":
        from tts.engine import synthesize_voice
        output = synthesize_voice(args.text, voice_name=args.voice)
        print(f"音声を合成しました: {output}")
        return 0

    elif args.command == "workflow":
        from video_engine.workflow import run_workflow
        result = run_workflow(config_path=args.config, output_path=args.output)
        for step, status in result.items():
            print(f"{step}: {status['status']}")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())

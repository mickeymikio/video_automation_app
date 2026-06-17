"""動画自動編集アプリ — CLI エントリポイント."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="動画自動編集アプリ")
    parser.add_argument("--config", type=str, default=None, help="設定ファイルのパス (JSON/YAML)")
    args = parser.parse_args()

    if not args.config:
        print("設定ファイルを指定してください。例: video-automation-app --config video_config.json")
        return

    config_path = Path(args.config)
    if not config_path.exists():
        print(f"設定ファイルが見つかりません: {config_path}")
        return

    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    # TODO: video_engine.pipeline.run(config) を呼び出す
    print("動画の処理を開始します...")
    print(f"設定ファイル: {config_path}")


if __name__ == "__main__":
    main()

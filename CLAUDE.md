# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Video Automation App — a Python CLI tool that automatically analyzes and processes videos, applying transitions, subtitles, and voice synthesis based on text-based instructions. The core logic is a pipeline engine that parses JSON/YAML configuration files and constructs videos sequentially.

## Architecture

### Core Modules
- **Pipeline Engine** (`video_engine/`) — Parses config (JSON/YAML), orchestrates the processing pipeline
- **Transition Engine** (`transitions/`) — Handles fade, crossFade, slideLeftRight, zoomIn/Out effects between clips
- **Subtitle Engine** (`subtitles/`) — Whisper-based STT for audio transcription, ass-timecode for SRT/ASS generation
- **TTS Module** (`tts/`) — edge-tts integration for high-quality Japanese/English voice synthesis with character voice profiles
- **Image Processing** (`image_processing/`) — Pillow and OpenCV utilities for overlays and effects

### Data Layer
- `video_config.json` — Main configuration file storing clip definitions, transitions, and settings
- Voice profile files in `tts/profiles/` — Character-specific TTS configurations

### Output Formats
- MP4 (H.264/H.265)
- MOV (QuickTime compatible)
- WebM (web-oriented)

## CLI Commands

```bash
# Edit video from config
video edit <input> --transitions fade,crossFade --font Arial

# Transcribe audio to subtitles
video transcribe <input> --output subtitles.srt

# Synthesize voice for video
video synthesize <input> --voice ja-JP-NanamiNeural
```

## Development Commands

### Setup Dependencies
```bash
pip install -r requirements.txt
```

### Run Tests
```bash
pytest tests/
```

### Lint Code
```bash
flake8 .
mypy video_engine/ transitions/ subtitles/ tts/ image_processing/
```

### Build Video Output
```bash
python main.py --config video_config.json --output output.mp4
```

## Key Design Decisions

1. **Text-driven construction** — Videos are built from JSON/YAML instructions rather than GUI interactions, enabling programmatic control and automation
2. **Pipeline architecture** — Each processing stage (transitions, subtitles, TTS) is independent and composable
3. **FFmpeg as backend** — Heavy lifting delegated to FFmpeg for codec conversion and filtering; moviepy handles high-level operations
4. **JSON config as source of truth** — `video_config.json` defines all clips, transitions, and effects

## File Structure (Planned)
```
video_automation_app/
├── video_engine/     # Core pipeline engine
├── transitions/      # Transition effects
├── subtitles/        # Subtitle generation
├── tts/              # Text-to-speech module
├── image_processing/# Image utilities
├── tests/            # Test suite
└── main.py           # CLI entry point
```

## Development Workflow (from TODO.md)

The project is organized in 6 phases:
1. **Project Structure** — Dependencies, config, directory layout
2. **Core Video Engine** — Pipeline engine, clip processing
3. **CLI & Transitions** — Command interface, transition effects
4. **Workflow Automation** — Subtitle generation, TTS integration
5. **Testing & Documentation** — Test suite, docs
6. **OSS Release** — Packaging and publishing

## Notes for Future Development

- The project is currently in early planning stages (see `SPEC.md` and `TODO.md`)
- Memory files are stored in `memory/` directory with frontmatter metadata
- All new modules should follow the existing design: text-driven, pipeline-based, FFmpeg-backed
- Voice profiles support multiple characters with individual TTS configurations

## Custom Rules & MCP Tools

プロジェクト開始時に "./SPEC.md" を読んでください

【開発の絶対ルール】
1. コードを生成・修正してテストが成功したら、次のタスクに移る前に「必ず」./TODO.md の該当タスクを [x] に更新すること。
2. 迷った場合は人間に確認を求めるか、Pythonのベストプラクティス（シンプルな実装）を自律的に選択すること。

【利用可能なローカルカスタムMCPサーバー】
本プロジェクトでは、以下のローカルカスタムMCP（特殊ツール）が利用可能です。必要に応じて自律的に呼び出して使用してください。

1. 通知ツール（notifier）
   - コマンド: python C:/Users/micke/Desktop/my-ai-app/notifier_mcp.py
   - 役割: 人間（micke）のDiscordサーバーへ即座にプッシュ通知を送信する。タスク完了時や重大なエラー発生時に必ず使用すること。

2. データベース書き込みツール（postgres_write）
   - コマンド: python C:/Users/micke/Desktop/my-ai-app/postgres_write_mcp.py
   - 役割: PostgreSQL（template1）へのテーブル作成（CREATE）やデータ追加（INSERT）を直接実行する。

※もしこれらのツールが未登録の場合は、`/mcp add <名前> <コマンド>` で登録してから実行してください。

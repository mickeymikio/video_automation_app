# Video Automation App (動画自動編集アプリ)

テキストベースの指示で動画を自動的に解析・処理し、トランジション・字幕・音声合成を自動化する Python CLI ツール。

## 機能

- **動画解析パイプライン** — JSON/YAML で記述した指示に従ってクリップを構築
- **トランジションエンジン** — fade, crossFade, slide, zoom などのエフェクト
- **自動字幕生成** — whisper による STT → SRT/ASS ファイルの自動出力
- **音声合成 (TTS)** — edge-tts を使った高品質な日本語/英語音声
- **ワークフローエンジン** — CLI で指定された順序で処理を実行

## インストール

```bash
# リポジトリをクローン
git clone https://github.com/mickey/video-automation-app.git
cd video-automation-app

# 依存関係をインストール
pip install -e .

# オプション: whisper を使う場合
pip install torch torchaudio
pip install git+https://github.com/openai/whisper.git
```

## CLI サブコマンド

### analyze — 動画のメタデータを解析

```bash
video analyze input.mp4 --verbose
```

出力例:
```
Path: input.mp4
Duration: 120.50s
Resolution: 1920x1080
FPS: 30.0
```

### transition — トランジションを適用

```bash
video transition clip1.mp4 clip2.mp4 --type fade --duration 1.0
```

対応トランジション: `fade`, `crossFade`, `slideLeftRight`, `zoomIn`, `zoomOut`

### subtitle — 字幕を生成・焼き込み

```bash
# SRT ファイルの生成
video subtitle input.mp4 --output subtitles.srt

# 動画に字幕を焼き込む
video subtitle input.mp4 --burn
```

### tts — TTS 音声を合成

```bash
video tts "こんにちは、世界" --voice ja-JP-NanamiNeural --output output/tts.mp3
```

対応音声: `ja-JP-NanamiNeural`, `ja-JP-AoiNeural`, `en-US-GuyNeural` など

### workflow — ワークフローを実行

```bash
video workflow --config video_config.json --output output/video.mp4
```

設定ファイル (`video_config.json`) の例:
```json
{
  "clips": [
    {"path": "clip1.mp4", "type": "video"},
    {"path": "clip2.mp4", "type": "tts_audio"}
  ],
  "transitions": ["fade", "crossFade"],
  "output_format": "mp4"
}
```

## プロジェクト構造

```
video_automation_app/
├── video_automation_app/   # Python パッケージ
│   ├── __init__.py         # バージョン情報
│   └── __main__.py         # CLI エントリポイント
├── video_engine/           # コア動画エンジン (ワークフロー)
├── transitions/            # トランジション・エフェクト
├── subtitles/              # 字幕生成・同期
├── tts/                    # 音声合成
└── image_processing/       # 画像処理
```

## テスト

```bash
# 全テストを実行
python -m pytest tests/

# 特定のモジュールのテストのみ
python -m pytest tests/test_transitions.py
python -m pytest tests/test_subtitles.py
python -m pytest tests/test_tts.py
python -m pytest tests/test_workflow.py
```

## 技術スタック

- Python 3.10+
- moviepy, FFmpeg, edge-tts, whisper, Pillow, OpenCV

## ライセンス

MIT License

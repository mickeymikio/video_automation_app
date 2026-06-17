---
name: video-automation-app-design
description: 動画自動編集アプリの設計方針（CLI、トランジション、字幕、TTS）
metadata:
  type: project
---

# 動画自動編集アプリ - 設計メモ

## プロジェクト概要
動画を自動的に解析・処理し、テキストベースの指示でトランジションや字幕、音声合成などを実行する Python CLI ツール。

## 技術スタック
- **言語:** Python 3.x
- **動画処理:** moviepy（基本操作）、FFmpeg（コーデック変換）
- **TTS:** edge-tts / pyttsx3
- **字幕生成:** whisper（STT）、ass-timecode（SRT/ASS生成）
- **画像処理:** Pillow、OpenCV
- **データ保存:** JSON ファイル (video_config.json)

## CLI 設計
```bash
# サブコマンド構造
video edit <input> --transitions fade,crossFade --font Arial
video transcribe <input> --output subtitles.srt
video synthesize <input> --voice ja-JP-NanamiNeural
```

## トランジション一覧
- `fade`: フェードイン/アウト（オープニング/エンディング）
- `crossFade`: クロスフェード
- `slideLeftRight`: スライド（カットシーン間）
- `zoomIn/Out`: ズーム（強調ポイント）

## 出力形式
- MP4 (H.264/H.265)
- MOV (QuickTime 互換)
- WebM（Web用途向け）
